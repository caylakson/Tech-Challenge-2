"""Ingestão batch: copia as 7 tabelas da fonte para a camada Bronze.

Para cada tabela da Base dos Dados, o BigQuery exporta os dados direto
para o Cloud Storage em Parquet (EXPORT DATA). Nada passa pela máquina
que roda o script: a cópia é feita de servidor para servidor do Google.

Política de histórico da Bronze
-------------------------------
Cada execução grava numa pasta própria:

    gs://<bucket>/bronze/<tabela>/data_ingestao=AAAA-MM-DD/execucao=<id>/

O id da execução é o instante em UTC, então duas execuções nunca
escrevem no mesmo lugar. Além disso, o EXPORT DATA usa overwrite=false:
se por algum motivo a pasta já tiver arquivos, a exportação falha em vez
de apagar o que existe. Uma execução nunca apaga a anterior.

Uso (na raiz do repositório):  python -m src.bronze.ingest_batch
"""
import time
from datetime import datetime, timezone

from google.cloud import bigquery

from src import config


def montar_select(tabela: str, execucao_id: str) -> str:
    """SELECT da tabela de origem, sem transformação, mais 3 colunas de controle.

    As colunas que começam com "_" não vêm da fonte: registram quando, em
    qual execução e de onde a linha foi ingerida. Elas permitem separar,
    mais adiante, o dado oficial do dado simulado pelo streaming.
    """
    return f"""
SELECT
  *,
  CURRENT_TIMESTAMP() AS _ingestao_ts,
  '{execucao_id}'     AS _execucao_id,
  'oficial'           AS _origem
FROM `{config.SOURCE_DATASET}.{tabela}`"""


def caminho_destino(tabela: str, data: str, execucao_id: str) -> str:
    return (
        f"gs://{config.BUCKET}/bronze/{tabela}/"
        f"data_ingestao={data}/execucao={execucao_id}/*.parquet"
    )


def ingerir_tabela(client: bigquery.Client, tabela: str, data: str, execucao_id: str) -> dict:
    select = montar_select(tabela, execucao_id)
    destino = caminho_destino(tabela, data, execucao_id)

    # 1. Dry run: o BigQuery diz quantos bytes vai ler, sem executar nem cobrar.
    dry = client.query(
        select,
        job_config=bigquery.QueryJobConfig(dry_run=True, use_query_cache=False),
        location=config.LOCATION,
    )

    # 2. Linhas na origem: vem da ficha técnica da tabela, custo zero.
    linhas_origem = client.get_table(f"{config.SOURCE_DATASET}.{tabela}").num_rows

    # 3. Exportação de verdade.
    sql = f"""
EXPORT DATA OPTIONS (
  uri = '{destino}',
  format = 'PARQUET',
  compression = 'SNAPPY',
  overwrite = false
) AS {select}"""
    inicio = time.monotonic()
    job = client.query(sql, location=config.LOCATION)
    job.result()  # espera terminar; se der erro, a exceção interrompe o script
    duracao = time.monotonic() - inicio

    return {
        "tabela": tabela,
        "linhas_origem": linhas_origem,
        "bytes_previstos_dry_run": dry.total_bytes_processed,
        "bytes_faturados": job.total_bytes_billed,
        "duracao_s": round(duracao, 1),
        "job_id": job.job_id,
        "destino": destino,
    }


def main() -> list[dict]:
    agora = datetime.now(timezone.utc)
    data = agora.strftime("%Y-%m-%d")
    execucao_id = agora.strftime("%Y%m%dT%H%M%SZ")
    client = bigquery.Client(project=config.PROJECT_ID)

    print(f"[bronze] execução {execucao_id} -> gs://{config.BUCKET}/bronze/")
    resultados = []
    for tabela in config.TABELAS_FONTE:
        print(f"[bronze] {tabela}: exportando...", flush=True)
        r = ingerir_tabela(client, tabela, data, execucao_id)
        resultados.append(r)
        print(
            f"[bronze] {tabela}: ok | {r['linhas_origem']:,} linhas | "
            f"{r['bytes_previstos_dry_run'] / 1e6:,.1f} MB lidos | "
            f"{r['duracao_s']} s | job {r['job_id']}",
            flush=True,
        )

    total_mb = sum(r["bytes_previstos_dry_run"] for r in resultados) / 1e6
    total_s = sum(r["duracao_s"] for r in resultados)
    print(f"[bronze] concluído: {len(resultados)} tabelas, {total_mb:,.1f} MB lidos, {total_s:.1f} s")
    return resultados


if __name__ == "__main__":
    main()
