"""Configuração central do projeto.

Todos os identificadores de ambiente (projeto, bucket, região) são lidos
daqui, a partir de variáveis de ambiente ou do arquivo .env. Nenhum outro
arquivo do projeto deve ter esses valores escritos diretamente.
"""
import os

from dotenv import load_dotenv

load_dotenv()


def _obrigatoria(nome: str) -> str:
    valor = os.getenv(nome)
    if not valor:
        raise RuntimeError(
            f"Variável de ambiente {nome} não definida. "
            "Copie .env.example para .env e preencha."
        )
    return valor


PROJECT_ID = _obrigatoria("GCP_PROJECT_ID")
LOCATION = os.getenv("GCP_LOCATION", "US")
BUCKET = _obrigatoria("GCS_BUCKET")
SOURCE_DATASET = os.getenv(
    "SOURCE_DATASET", "basedosdados.br_inep_avaliacao_alfabetizacao"
)

# As 7 tabelas da fonte: 6 entidades exigidas pelo desafio + o dicionário
TABELAS_FONTE = [
    "uf",
    "municipio",
    "alunos",
    "meta_alfabetizacao_brasil",
    "meta_alfabetizacao_uf",
    "meta_alfabetizacao_municipio",
    "dicionario",
]
