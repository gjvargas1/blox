name: CI - Integracao Continua

on:
  push:
    branches: [main]
  pull_request:
    branches: [main]
  workflow_call:

permissions:
  contents: read

concurrency:
  group: ${{ github.workflow }}-${{ github.ref }}
  cancel-in-progress: true

jobs:
  testes:
    runs-on: ubuntu-latest

    steps:
      - name: Checkout do codigo
        uses: actions/checkout@v4

      - name: Configurar Python
        uses: actions/setup-python@v5
        with:
          python-version: "3.12"
          cache: pip

      - name: Instalar dependencias
        run: |
          python -m pip install --upgrade pip
          pip install -r requirements-dev.txt

      - name: Verificar estilo com Ruff
        run: |
          ruff check src tests
          ruff format --check src tests

      - name: Instalar navegador do Playwright
        run: playwright install --with-deps chromium

      - name: Rodar testes unitarios e E2E
        run: pytest -v --junitxml=resultado.xml --cov=src --cov-report=term

      - name: Publicar relatorio de testes
        if: always()
        uses: actions/upload-artifact@v4
        with:
          name: relatorio-testes
          path: resultado.xml
