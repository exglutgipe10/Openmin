---
type: source
title: "Success Churn Signals & Scripts"
date_created: 2026-04-23
date_updated: 2026-04-23
source_count: 0
tags: [agent, success, churn, retention, crm, scripts, csat, nps]
status: stub
---

## TL;DR

Scripts de check-in, recovery de churn e upsell para o agente Success Clone. Documenta sinais de alerta precoce, templates de comunicação e métricas de retenção.

## Key Claims

1. **Early Warning Signs:** Parou de abrir emails (🔴 alta) → outreach imediato; não acessa produto há 7+ dias (🔴 alta) → call agendada; mencionou cancelamento (🚨 crítica) → discovery call + escalation
2. **Check-In Templates:** Dia 7 pós-venda (confirmar entrega), Dia 30 (review de sucesso), Trimestral (expansion/upsell)
3. **Churn Recovery Script:** "(não respondes há X dias) — Você está aí? Só quero garantir que está conseguindo resultado com {produto}. Se estiver tudo bem, ignore. Mas se tiver algo te travando, quero ajudar. {ação específica que resolve o problema mais comum}"
4. **Upsell Scripts:** Natural (timing baseado em necessidade mencionada) e Expansion (crescimento da empresa como gancho)
5. **NPS/CSAT Questions:** "De 0 a 10, o quanto você recomendaria?" (NPS), "O quanto {produto} te ajudou a alcançar {resultado}?" (CSAT), "O que poderíamos fazer melhor?" (Feedback)
6. **Retention Playbook:** D1-D7 onboarding → D30 early stage → D90 growth → D180+ retention

## Concepts

- [[wiki/concepts/success-clone|Success Clone]] — agente que executa estes scripts
- [[wiki/concepts/churn|Churn]] — taxa de perda de clientes
- [[wiki/concepts/nps|Net Promoter Score]] — métrica de satisfação
- [[wiki/concepts/upsell|Upsell]] — expansão de receita

## Metrics

| Métrica | Target |
|---------|--------|
| Retention rate | >90% |
| NPS score | >8 |
| Churn rate | <5% |
| Expansion revenue | 20% MRR |
| Follow-up response | >80% |

## Notes

- Sinais 🔴 Alta incluem: parou de abrir emails, não acessa 7+ dias, não responde follow-up
- Sinais 🚨 Crítica: mencionou cancelamento → escalação imediata
- Churn Recovery Script é simples: só verificar se está conseguindo resultado, oferece ajuda específica
- Upsell natural acontece quando cliente menciona necessidade — timing é tudo