<p align="center"><img src="assets/demo.gif" alt="Demo do ARA 1218" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="Logo do ARA 1218" width="120"></p>

# ARA 1218 — Assistente de Logística

**Etiquetas douradas de automação para suas tarefas repetitivas de logística — só na sua máquina.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara1218/actions/workflows/ci.yml/badge.svg)

## O que faz

O ARA 1218 automatiza o *planejamento* de tarefas repetitivas de logística: para cada tarefa você informa quantos minutos leva uma execução (`minutesPerRun`), quantas vezes roda por semana (`runsPerWeek`), quanto dela é automatizável (`automatablePct`) e sua taxa de erro (`errorRatePct`). Ele calcula horas atuais e economizáveis por semana e por mês, um score de prioridade de automação de 0–100 (até 50 pelo tempo economizável, com teto de 10 h/semana, até 30 pela parcela automatizável, até 20 pela taxa de erro), um ranking de prioridade, erros evitáveis por semana e um checklist sugerido para as maiores prioridades.

- Dashboard escuro premium com etiquetas douradas tracejadas de automação (furo, código de barras), cartões de vidro, pílulas e números grandes
- Clique numa etiqueta para ver o checklist de automação sugerido
- Gráfico de horas economizáveis gerado pelo próprio código
- Interface trilíngue EN (padrão) / PT / ES com preferência salva
- CLI + API JSON local, demo determinística offline

## Interface

![ARA 1218](assets/print.png)

## Gráfico gerado pelo próprio código

![gráfico](assets/grafico.svg)

## Como rodar

Sem dependências externas. Python 3, só biblioteca padrão.

```bash
./bin/ara1218 demo
./bin/ara1218 demo --lang pt   # en | pt | es
./bin/ara1218 plan exemplo/tarefas.json
./bin/ara1218 grafico assets/grafico.svg
./bin/ara1218 serve   # http://127.0.0.1:12180
make check
```

## Demo determinística

Dados fictícios fixos, data de referência 2026-12-17, totalmente offline:

```text
ARA 1218 — Assistente de Logística (demo, 2026-12-17)
#1 Shipping label printing        economizável  10.8 h/semana ·   46.8 h/mês · score 77.8
#2 Freight invoice checking       economizável   6.0 h/semana ·   26.0 h/mês · score 54.5
#3 Delivery status emails         economizável   5.1 h/semana ·   22.1 h/mês · score 52.2
#4 Route spreadsheet updates      economizável  4.38 h/semana ·  18.96 h/mês · score 44.5
#5 Returns sorting log            economizável   3.0 h/semana ·   13.0 h/mês · score 34.0
#6 Inventory count sheets         economizável  2.06 h/semana ·   8.94 h/mês · score 29.2
6 tarefas · economizável 31.34 h/semana · 135.81 h/mês · cobertura 76.4%
Checklist da prioridade máxima: Shipping label printing
  1. Mapear entradas, saídas e responsáveis
  2. Escrever regras de decisão e exceções
  3. Prototipar com exemplos reais
  4. Rodar manual e automatizado lado a lado
  5. Monitorar erros após a produção
  6. Documentar o fluxo e treinar a equipe
```

## Exemplo de entrada

Veja [`exemplo/tarefas.json`](exemplo/tarefas.json):

```json
{"tasks": [{"name": "Shipping label printing", "minutesPerRun": 6,
            "runsPerWeek": 120, "automatablePct": 90, "errorRatePct": 4}]}
```

## API local

| Método | Rota | Descrição |
|---|---|---|
| GET | `/api/health` | `{"ok":true,"agente":"ara1218","porta":12180}` |
| GET | `/api/demo` | plano da demo determinística |
| POST | `/api/plan` | plano a partir de `{"tasks":[...]}` |

## Testes

```bash
make test
make check   # build + testes + diff do gráfico byte a byte + demo + exemplo
```

## Privacidade

Roda só em `127.0.0.1:12180`, offline, sem telemetria, sem CDN e sem nuvem. Seus dados nunca saem da sua máquina. A interface é trilíngue (EN padrão, PT, ES) com a preferência salva em `localStorage`.

## Limites honestos

Isto planeja e estima automação localmente a partir dos números que você fornece. Não executa nenhuma integração, não conecta a transportadora nem sistema de armazém, e **não** substitui análise de processo profissional — valide as estimativas na sua operação real antes de investir.

## Licença

MIT © 2026 allyxzs. Veja [LICENSE](LICENSE).
