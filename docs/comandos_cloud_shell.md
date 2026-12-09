# Comandos do Cloud Shell

Guia de bolso: o que rodar no terminal do Google Cloud, em que ordem e para quê.

## Como abrir o terminal

No console do Google Cloud (console.cloud.google.com), canto superior direito, na fileira de ícones
`✦  🎁  [>_]  🔔`, clique no **quadradinho com `>_`** (entre o presente e o sino).
O terminal abre na parte de baixo da tela. Na primeira vez da sessão leva de 10 a 30 segundos.

A última linha do terminal deve terminar com `(tc-alfabetizacao-516823)$`.
Se aparecer outro projeto, rode:

```bash
gcloud config set project tc-alfabetizacao-516823
```

Para colar um comando no terminal: `Ctrl+V` (ou clique com o botão direito → Colar).
Rode **um comando por vez** e espere terminar (a linha com `$` volta a aparecer).

## Primeira vez (só uma vez)

| # | Comando | O que faz |
|---|---|---|
| 1 | `git clone https://github.com/caylakson/Tech-Challenge-2.git` | Baixa o projeto do GitHub |
| 2 | `cd Tech-Challenge-2` | Entra na pasta do projeto |
| 3 | `pip install -r requirements.txt` | Instala as bibliotecas Python |
| 4 | `cp .env.example .env` | Cria o arquivo de configuração |
| 5 | `bash scripts/criar_infra.sh` | Ativa as APIs e cria o bucket da Bronze |

## Toda vez que abrir o terminal de novo

```bash
cd Tech-Challenge-2
git pull
```

`git pull` traz as mudanças novas do GitHub (o código que foi escrito desde a última vez).
Se o `requirements.txt` tiver mudado, rode também `pip install -r requirements.txt`.

## Pipeline

| Etapa | Comando | Semana |
|---|---|---|
| Bronze (batch) | `python -m src.bronze.ingest_batch` | 1 |

*As próximas etapas entram aqui conforme forem implementadas.*
