# PLAN.md — Phase 2: Enviar Mensagens

**Phase:** 2 | **Wave:** 1 | **Plans:** 1
**Requirements addressed:** ENV-01, ENV-02, ENV-03, ENV-04

---

## Plan 01 — Enviar mensagens via EvolutionAPI

**Objective:** Enviar mensagens personalizadas para 10 leads qualificados (score ≥7) via EvolutionAPI

### Tasks

#### Task 2.1 — Selecionar top 10 leads

<read_first>
- `E:\AI\Spartano\leads.csv`
</read_first>

<action>
Filtrar leads.csv para top 10 por score_calor DESC. Selecionar apenas:
- score_calor ≥ 7 (prioridade alta)
- Telefone válido (não vazio, não XXXX)
- Cidade: BH ou Uberlândia

Output: `E:\AI\Spartano\leads_envio.csv` com colunas: nome_otica, telefone, cidade, argumento
</action>

<acceptance_criteria>
- [ ] leads_envio.csv com 10 leads
- [ ] Todos score ≥ 7
- [ ] Telefones no formato: 55XXXXXXXXXXX (sem +)
</acceptance_criteria>

#### Task 2.2 — Testar envio para 1 lead

<read_first>
- `E:\AI\Antigravity\Vault\Recursos\Caixa-Rapido\envios.py`
</read_first>

<action>
Testar EvolutionAPI com 1 lead (o mais quente):
- POST http://localhost:8080/message/sendText/secretaria-v3
- Body: { number, text }
- Headers: apikey

Se API offline, documentar erro e continuar com verificação de readiness.
</action>

<acceptance_criteria>
- [ ] 1 mensagem enviada com sucesso
- [ ] Response contem message_id
- [ ] Log gravado em envios_log.json
</acceptance_criteria>

#### Task 2.3 — Executar envio para 10 leads

<read_first>
- `E:\AI\Antigravity\Vault\Recursos\Caixa-Rapido\WORKFLOW-Caixa-Rapido-v2.md` (seção FASE 3)
</read_first>

<action>
Executar python envios.py leads_envio.csv com:
- Delay 30s entre envios
- Log de cada envio (message_id, status)
- Output: envios_log.json

Template: "Oi {nome_dono}! Aqui e o William da Agencia Spartana. 7 de 10 pessoas que procuram 'otica perto de mim' em {cidade} nao encontram a otica local. Te ligo amanha as 10h para explicar."
</action>

<acceptance_criteria>
- [ ] 10 mensagens enviadas
- [ ] Delay 30s entre cada envio
- [ ] Log completo com message_id para cada envio
- [ ] 0 erros de telefone
</acceptance_criteria>

### must_haves
- leads_envio.csv com 10 leads score ≥7
- 10 mensagens enviadas via EvolutionAPI
- envios_log.json com todos os message_ids
- Delay 30s entre envios

---

## Verification

1. Ler envios_log.json
2. Contar entries (deve ter 10)
3. Verificar todos têm message_id (não null)
4. Verificar delay: diff entre timestamps ≥ 30s
