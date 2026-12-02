# Imagem de produção do schema-check.
#
# Estágio 1: o MkDocs Material gera o site estático a partir de docs/.
# Estágio 2: o NiceGUI serve esse site estático na home (`/`) e expõe a
# interface web do pesquisador. Quando o formulário do participante estiver
# pronto, será adicionado aqui como rota do NiceGUI.
#
# Uso:
#   docker build -t schema-check .
#   docker run -p 47123:47123 schema-check

FROM python:3.14-alpine AS docs

ENV UV_PROJECT_ENVIRONMENT=/opt/mkdocs
ENV PATH="/opt/mkdocs/bin:$PATH"
COPY --from=ghcr.io/astral-sh/uv:latest /uv /usr/local/bin/uv
COPY pyproject.toml uv.lock /opt/project/
RUN cd /opt/project && uv sync --frozen --only-group docs --no-install-project --no-cache

WORKDIR /docs

COPY mkdocs.yml ./
COPY docs/ ./docs/

RUN mkdocs build --clean --strict --site-dir /docs/site


FROM python:3.14-alpine AS app

ENV UV_PROJECT_ENVIRONMENT=/opt/app
ENV PATH="/opt/app/bin:$PATH"
ENV PYTHONPATH=/app/src
COPY --from=ghcr.io/astral-sh/uv:latest /uv /usr/local/bin/uv
COPY pyproject.toml uv.lock /opt/project/
RUN cd /opt/project && uv sync --frozen --no-dev --no-install-project --no-cache

WORKDIR /app

COPY --from=docs /docs/site ./site/
COPY src/schema_check ./src/schema_check

EXPOSE 47123

CMD ["python", "-m", "schema_check.entrypoints.web.main"]
