# Pipeline Híbrido para Análise da Alfabetização no Brasil

Tech Challenge da Fase 2 da pós-graduação FIAP POSTECH AI Scientist.

> **Status:** em construção. Este README é preenchido à medida que cada parte é implementada.
> O que ainda não existe está marcado como *planejado*.

## Contexto do problema

*A escrever.*

## Arquitetura

*A escrever (diagrama refletindo apenas o que foi implementado).*

## Tecnologias

| Ferramenta | Uso | Status |
|---|---|---|
| Google Cloud (GCP) | Nuvem do projeto | Implementado |
| BigQuery | Fonte (Base dos Dados) e exportação para a Bronze | Implementado |
| BigQuery | Camadas Silver e Gold | Planejado |
| Cloud Storage | Camada Bronze em Parquet | Implementado |
| Pub/Sub | Ingestão streaming | Planejado |

## Como executar

Pré-requisito: projeto no Google Cloud com faturamento ativo e acesso ao Cloud Shell.

```bash
git clone https://github.com/caylakson/Tech-Challenge-2.git
cd Tech-Challenge-2
pip install -r requirements.txt
cp .env.example .env              # edite com os valores do seu projeto
bash scripts/criar_infra.sh       # ativa APIs e cria o bucket (idempotente)
```

### Camada Bronze (batch)

```bash
python -m src.bronze.ingest_batch
```

Exporta as 7 tabelas da fonte para `gs://<GCS_BUCKET>/bronze/<tabela>/data_ingestao=<data>/execucao=<id>/` em Parquet.

Primeira execução (2026-12-09, execução `20261209T010548Z`): 7 tabelas, 6.138.097 linhas, 427,8 MB lidos no BigQuery, 9,9 s no total. Log completo com os IDs dos jobs: [`evidencias/bronze_execucao_20261209T010548Z.log`](evidencias/bronze_execucao_20261209T010548Z.log).

*Demais etapas: a escrever.*

## Decisões arquiteturais

### Forma de acesso à fonte

**Escolha: leitura nativa no BigQuery**, a partir do projeto público `basedosdados`, em vez de baixar arquivos.

- **Por quê:** a fonte já está no BigQuery, na região `US`. Lendo de lá, os dados não saem do Google Cloud e a cópia para a Bronze é feita por `EXPORT DATA`, de servidor para servidor, sem passar pela máquina que executa o script.
- **Custo:** pagamos apenas os bytes escaneados nas consultas. O tamanho total das 7 tabelas, medido na tabela de metadados `__TABLES__` em 2026-12-08, é de cerca de 428 MB (dos quais 423 MB são a tabela `alunos`). Uma ingestão completa lê, portanto, menos de 0,5 GB, dentro da cota gratuita mensal do BigQuery (1 TB). Não há transferência entre nuvens nem egress, porque o bucket da Bronze fica na mesma região (`US`) do dataset de origem.
- **Quando a fonte for atualizada:** a próxima execução lê a versão nova e grava uma nova pasta `execucao=<id>` na Bronze. As versões anteriores continuam guardadas, o que permite comparar o antes e o depois.

### Política de histórico da Bronze

Cada execução grava numa pasta própria, identificada pelo instante da execução em UTC (`execucao=20261208T143000Z`). O `EXPORT DATA` usa `overwrite = false`: se a pasta de destino já tiver arquivos, a exportação falha em vez de sobrescrever. Assim, nenhuma execução apaga a anterior. Toda linha ganha três colunas de controle: `_ingestao_ts`, `_execucao_id` e `_origem` (`oficial` para a Base dos Dados; o streaming usará outro valor).

## Monitoramento e FinOps

### Controle de custos

- Orçamento mensal de R$ 50 na conta de faturamento, com alertas por e-mail em 50%, 90% e 100% do gasto real.
- Os créditos promocionais do teste gratuito **não** são descontados no orçamento, para que o alerta reflita o custo que a arquitetura teria em produção.
- Optou-se por alerta, e não por limite de gastos (que pausa serviços), para não interromper a pipeline no meio de uma execução.

Evidência: `evidencias/01_orcamento_criado.png`.

## Aplicação em IA

*A escrever.*

## Limitações conhecidas

*A escrever.*

## Vídeo executivo

*Link a incluir.*
