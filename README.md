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
| BigQuery | Fonte (Base dos Dados), camadas Silver e Gold | Planejado |
| Cloud Storage | Camada Bronze em Parquet | Planejado |
| Pub/Sub | Ingestão streaming | Planejado |

## Como executar

Pré-requisito: projeto no Google Cloud com faturamento ativo e acesso ao Cloud Shell.

```bash
git clone <URL_DO_REPOSITORIO>
cd tech_challenge
pip install -r requirements.txt
cp .env.example .env   # e edite com os valores do seu projeto
```

*Comandos da pipeline: a escrever.*

## Decisões arquiteturais

### Forma de acesso à fonte

*A escrever.*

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
