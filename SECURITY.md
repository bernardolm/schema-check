# SECURITY — Segurança da infraestrutura

Decisões sobre execução, conexão com o banco e proteção dos dados. Vale para o
ambiente de desenvolvimento e para a coleta real. O escopo está em
[`SPECS.md`](SPECS.md) e a arquitetura em [`ARCHITECTURE.md`](ARCHITECTURE.md).

> **Contexto:** a aplicação roda em Docker Compose. O PostgreSQL é externo ao
> compose — já existe e é compartilhado.

---

## 1. Princípios

1. **O dado de saúde não sai do perímetro sem necessidade.** Quanto menos rede,
   menos risco.
2. **Nada de segredo no repositório.** Credencial em `.env` ignorado ou em
   *secrets*.
3. **Criptografia em trânsito sempre que a conexão cruzar uma máquina.**
4. **Privilégio mínimo.** O usuário da aplicação não é superusuário do
   PostgreSQL.
5. **Backup existe, mas é testado.** Backup não testado não é backup.

---

## 2. Topologia

```mermaid
flowchart TD
    subgraph compose["Docker Compose"]
        APP["app<br/>volume itens/ somente leitura"]
    end

    PG[("PostgreSQL externo<br/>fora do compose")]

    APP --> PG
```

O **banco de itens não fica no PostgreSQL**. É um arquivo licenciado, montado
como volume somente-leitura. Isso mantém os itens fora do banco compartilhado,
fora dos backups do banco e fora do controle de versão.

A documentação do projeto é gerada no build da imagem e servida pelo NiceGUI em
`/docs`; ela não contém dado de participante nem item licenciado.

### 2.1 Exposição na rede local

O Compose publica a porta sem IP fixo (`"47123:47123"`), o que atende todas as
interfaces da máquina e permite abrir o site de outro computador. Hoje o que
está exposto é apenas a documentação do estudo.

Quando o formulário do participante existir, a exposição muda de categoria:
respostas de instrumento são dado de saúde. A partir daí, restringir a porta ao
host (`127.0.0.1:47123:47123`) ou colocar à frente um proxy com autenticação e
TLS — nunca deixar a coleta aberta na rede local.

---

## 3. Conexão com o PostgreSQL

Três cenários. Escolher o primeiro que se aplicar.

### 3.1 PostgreSQL em outro contêiner — rede Docker compartilhada

O mais estável: sem IP, sem porta exposta, sem TLS (o tráfego não sai do host).

```yaml
# dev/compose.yml
services:
  web:
    build:
      context: ..
      dockerfile: Dockerfile
    environment:
      DATABASE_URL: ${DATABASE_URL}
    networks:
      - dados

networks:
  dados:
    external: true
    name: postgres_net
```

```bash
docker network create postgres_net   # uma vez
docker network connect postgres_net <container-do-postgres>
```

```
DATABASE_URL=postgres://schemacheck:senha@postgres:5432/schemacheck?sslmode=disable
```

### 3.2 PostgreSQL na mesma máquina, fora do Docker — `host.docker.internal`

Cenário típico no macOS: PostgreSQL instalado no host, aplicação no contêiner.

```
DATABASE_URL=postgres://schemacheck:senha@host.docker.internal:5432/schemacheck?sslmode=disable
```

> **Não use `127.0.0.1`.** Dentro do contêiner, esse endereço aponta para o
> próprio contêiner, não para o host. A conexão falha.

O PostgreSQL do host deve escutar em uma interface alcançável pelo Docker, e o
`pg_hba.conf` precisa permitir a faixa de IP do Docker — restrita a ela, não
`0.0.0.0/0`.

### 3.3 PostgreSQL em outra máquina — IP + TLS

Aqui o tráfego carrega dados de saúde pela rede. TLS deixa de ser recomendação e
passa a ser requisito.

```
DATABASE_URL=postgres://schemacheck:senha@10.0.0.5:5432/schemacheck?sslmode=verify-full&sslrootcert=/certs/ca.pem
```

- `sslmode=verify-full` valida o certificado **e** o nome do host. `require`
  apenas cifra, sem validar — não basta.
- O certificado do servidor deve ter o IP ou o nome usado na conexão no campo
  SAN.
- O certificado da CA é montado como *secret* ou volume somente-leitura, nunca
  copiado para a imagem.
- O PostgreSQL **não** deve estar acessível pela internet. Se estiver, isso é um
  incidente, não uma configuração.

> **Atenção ao driver.** Nem toda biblioteca interpreta `sslmode` da URL. O
> driver precisa ser configurado explicitamente para carregar a CA e rejeitar
> certificado inválido. Testar a conexão com um certificado errado e confirmar
> que ela **falha** é parte da verificação.

---

## 4. Credenciais

| Regra | Detalhe |
|---|---|
| Nunca no repositório | `.env` no `.gitignore`; `.env.example` sem valores reais |
| Nunca na imagem | Sem `ENV` com senha no `Dockerfile`; sem `ARG` de segredo |
| Nunca no log | Não imprimir `DATABASE_URL`; mascarar a senha em mensagens de erro |
| Rotação | Senha distinta por ambiente; troca após qualquer suspeita |
| Privilégio mínimo | Usuário da aplicação com `CONNECT`, `USAGE` e `SELECT/INSERT/UPDATE` apenas no schema da aplicação |

Criação do usuário, como referência:

```sql
CREATE ROLE schemacheck LOGIN PASSWORD '...';
CREATE DATABASE schemacheck OWNER schemacheck;
REVOKE ALL ON DATABASE schemacheck FROM PUBLIC;
GRANT CONNECT ON DATABASE schemacheck TO schemacheck;
```

O usuário **não** deve ser superusuário, não deve ter `CREATEDB` nem
`CREATEROLE`, e não deve enxergar outros bancos do servidor compartilhado.

---

## 5. Criptografia em repouso

O PostgreSQL é compartilhado e externo — a criptografia em repouso depende de
onde ele está:

| Situação | Medida |
|---|---|
| PostgreSQL na mesma máquina | Disco criptografado (FileVault no macOS) |
| PostgreSQL em servidor próprio | Criptografia de volume (LUKS ou equivalente) |
| PostgreSQL gerenciado | Criptografia em repouso habilitada no provedor, verificada |

Se nenhuma dessas condições puder ser garantida, a alternativa é cifrar colunas
sensíveis com `pgcrypto`. O custo é real: consultas e exportações passam a exigir
a chave, e agregações ficam mais complexas. **Decidir isso antes do modelo de
dados**, não depois.

---

## 6. Backups

```bash
pg_dump --format=custom --no-owner "$DATABASE_URL" \
  | age -r "$AGE_PUBLIC_KEY" > backup-$(date +%F).dump.age
```

| Requisito | Detalhe |
|---|---|
| Criptografado | O arquivo de backup contém dados de saúde; cifrar sempre |
| Fora do host | Cópia em mídia separada, também cifrada |
| Testado | Restauração verificada antes da primeira coleta e a cada mudança de schema |
| Retenção | Definida no protocolo aprovado pelo CEP |
| Descarte | Destruição documentada ao final da pesquisa |

---

## 7. Logs e telemetria

- **Sem telemetria.** Nenhuma chamada a serviço de terceiros.
- **Sem analytics.** Nenhum script externo na interface.
- **Logs sem dado de saúde.** Registrar evento e identificador de requisição, não
  respostas nem escores.
- **Sem IP em log.** Se o servidor web registrar IP por padrão, desabilitar ou
  truncar.
- **Retenção de log curta.** Log de aplicação não é arquivo de pesquisa.

---

## 8. Acesso e auditoria

| Evento | Registro |
|---|---|
| Criação de coleta | Quem, quando, CAAE, versão do TCLE |
| Consentimento | Código do participante, versão do TCLE, timestamp |
| Submissão de respostas | Código, versão do instrumento, timestamp |
| Cálculo de escore | Versão do algoritmo, timestamp |
| Exportação | Quem, quando, filtro aplicado |
| Exclusão por retirada | Código, quem solicitou, timestamp |

A trilha é **append-only**. Correção é um novo registro, nunca sobrescrita.

---

## 9. Checklist antes da primeira coleta

- [ ] Parecer do CEP favorável e CAAE registrado na configuração
- [ ] TCLE na versão aprovada
- [ ] `DATABASE_URL` fora do repositório e do histórico do Git
- [ ] Usuário do PostgreSQL com privilégio mínimo
- [ ] TLS validado, se o banco estiver em outra máquina
- [ ] Porta do PostgreSQL não exposta publicamente
- [ ] Volume do banco em disco criptografado
- [ ] Backup cifrado gerado **e restaurado** com sucesso
- [ ] Logs sem respostas, escores ou IP
- [ ] Modo demonstração testado (sem persistência)
- [ ] Exclusão por retirada de consentimento testada

---

## 10. Resposta a incidente

```mermaid
flowchart TD
    A["1. Conter<br/>revogar credenciais, derrubar o serviço se necessário"] --> B["2. Registrar<br/>o que aconteceu, quando, qual conjunto de dados"]
    B --> C["3. Avaliar<br/>houve dado identificável? chave de ligação envolvida?"]
    C --> D["4. Comunicar<br/>pesquisador, CEP e, se cabível, ANPD e titulares"]
    D --> E["5. Corrigir<br/>causa raiz, não só o sintoma"]
```
