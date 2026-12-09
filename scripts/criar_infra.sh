#!/usr/bin/env bash
# Cria a infraestrutura mínima do projeto no Google Cloud.
# Pode ser executado mais de uma vez: o que já existe é mantido.
#
# Uso (na raiz do repositório):  bash scripts/criar_infra.sh
set -euo pipefail

# Carrega GCP_PROJECT_ID, GCP_LOCATION e GCS_BUCKET do arquivo .env
set -a
source .env
set +a

echo ">> Projeto: $GCP_PROJECT_ID | Região: $GCP_LOCATION | Bucket: $GCS_BUCKET"
gcloud config set project "$GCP_PROJECT_ID"

echo ">> Ativando as APIs do BigQuery e do Cloud Storage"
gcloud services enable bigquery.googleapis.com storage.googleapis.com

# O bucket precisa ficar na mesma região do dataset da Base dos Dados (US):
# o BigQuery só exporta dados para um bucket da mesma região.
if gcloud storage buckets describe "gs://$GCS_BUCKET" >/dev/null 2>&1; then
  echo ">> Bucket gs://$GCS_BUCKET já existe"
else
  echo ">> Criando bucket gs://$GCS_BUCKET"
  gcloud storage buckets create "gs://$GCS_BUCKET" \
    --location="$GCP_LOCATION" \
    --uniform-bucket-level-access
fi

echo ">> Infraestrutura pronta"
