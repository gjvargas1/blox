name: CD - Deploy Continuo

on:
  push:
    branches: [main]
  workflow_dispatch:

permissions:
  contents: read

jobs:
  ci:
    uses: ./.github/workflows/ci.yml

  deploy:
    needs: ci
    runs-on: ubuntu-latest
    environment: production
    env:
      DEPLOY_HOOK: ${{ secrets.RENDER_DEPLOY_HOOK }}

    steps:
      - name: Checkout do codigo
        uses: actions/checkout@v4

      - name: Disparar deploy pelo Deploy Hook
        if: env.DEPLOY_HOOK != ''
        run: curl -fsS -X POST "$DEPLOY_HOOK"

      - name: Deploy nao configurado
        if: env.DEPLOY_HOOK == ''
        run: |
          echo "Secret RENDER_DEPLOY_HOOK nao configurado."
          echo "A CI passou; configure o Deploy Hook para ativar o deploy real."
