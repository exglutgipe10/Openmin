# PLAN — Execução Universal de Pendências
**Created:** 2026-04-27
**Status:** draft
**Version:** 1.0

---

## Context

### Fontes Consultadas
- `wiki/sources/daily/2026-04-17.md` — pendências originais
- `wiki/sources/daily/2026-04-22.md` — gaps e pendências
- `wiki/sources/daily/2026-04-27.md` — sessão atual
- `.planning/ROADMAP.md` — Fase 5 RNA
- `.planning/STATE.md` — estado atual do projeto

### Investigação Finance-Control
**Status:** ⚠️ NÃO ENCONTRADO
- `raw/1. Projetos/backend/` contém apenas: crm/, data/, n8n/
- Diretório `finance-control` não existe no vault
- Daily 2026-04-17: "protegido em 3 lugares, diretório fantasma WSL bloqueou"
- **Decisão:** Item removido da fila ativa — priorizar se projetos回过神

### Pendências Identificadas (consolidadas)

| # | Item | Prioridade | Status |
|---|------|-----------|--------|
| 1 | Phase 5 RNA (Research Neural Agent) | 🟡 Alta | ✅ COMPLETE |
| 2 | GitHub remote conectado | 🟡 Média | ✅ COMPLETE |
| 3 | NotebookLM autenticação | 🟡 Média | ✅ COMPLETE |
| 4 | Backlog: source_count vault-wide | 🔴 Backlog | ✅ COMPLETE |
| 5 | Backlog: date_updated inconsistente | 🔴 Backlog | ⚠️ DEFERRED (baixa prioridade) |

---

## FASE 1 — Phase 5 RNA (PRIORITY 1) 🟡

### Contexto
RNA = Research Neural Agent. Agente de pesquisa para personalizar mensagens por lead (óptica).

### Dependência
- Precisa de leads qualificados do Phase 2 (✅ completo)
- CSV disponível em `E:/AI/Spartano/leads_envio.csv`

### Plano Existente
`.planning/phases/05-rna/05-01-PLAN.md` — 5 tasks definidas

### Task Breakdown

#### Task 1.1 — Setup RNA structure
**Arquivo:** `backend/rna/__init__.py, scraper.py, analyzer.py, message_gen.py, runner.py`
**Dependência:** Nenhuma
**Success Criteria:**
- [ ] `backend/rna/` criado
- [ ] `requirements.txt` com beautifulsoup4, playwright

#### Task 1.2 — Implementar scraper.py
**Função:** `scrape_optica(nome, cidade)` → dict com dados
**Coleta:** Google Maps, Site, Instagram
**Success Criteria:**
- [ ] Retorna: google_ratings, reviews_count, website_exists, site_tech, instagram_exists

#### Task 1.3 — Implementar analyzer.py
**Função:** `analyze(optica_data)` → dict com dores + score
**Scoring:** 0-10 baseado em presença digital
**Success Criteria:**
- [ ] score_calor integer 0-10
- [ ] dores[] com argumentos personalizados

#### Task 1.4 — Implementar message_gen.py
**Função:** `generate_message(optica_data, analyzer_result)` → dict
**Template:** Mensagem WhatsApp personalizada
**Success Criteria:**
- [ ] Output gravado em `output/mensagens_personalizadas.csv`

#### Task 1.5 — Runner + teste com 3 leads
**Fluxo:** CSV → scrape → analyze → generate → output
**Success Criteria:**
- [ ] 3 mensagens personalizadas geradas
- [ ] CSV output com colunas: nome, telefone, cidade, score, mensagem, dor

### Timeline Estimada
- T1.1-T1.5: ~2-3 horas se leads disponíveis

---

## FASE 2 — GitHub Remote (PRIORITY 2) 🟡

### Contexto
Vault não está conectado a remote GitHub.

### Tasks

#### Task 2.1 — Verificar estado git atual
**Comando:** `git status && git remote -v`
**Success Criteria:**
- [ ] Saber se repo já tem remote ou não

#### Task 2.2 — Configurar remote
**Se sem remote:**
- `git remote add origin https://github.com/Willspark2/openmind.git`
**Se com remote:**
- Pular para 2.3

#### Task 2.3 — Primeiro commit
**Arquivos mínimos para commit:**
- `.planning/` (roadmaps, phases, research)
- `wiki/` (knowledge base)
- `raw/` (fontes)

**Commits anteriores:** 5 vault backups automáticos (2026-04-27)

#### Task 2.4 — Push inicial
**Comando:** `git push -u origin main`
**Success Criteria:**
- [ ] Repo visível no GitHub

---

## FASE 3 — NotebookLM Auth (PRIORITY 3) 🟡

### Contexto
Autenticação pendente — cookies placeholders.

### Tasks

#### Task 3.1 — Login via CLI
**Comando:** `nlm login`
**Success Criteria:**
- [ ] Autenticação completada no browser

#### Task 3.2 — Verificar conexão
**Comando:** `nlm server_info`
**Success Criteria:**
- [ ] Retorna versão + update status

#### Task 3.3 — Listar notebooks
**Comando:** `nlm notebook_list`
**Success Criteria:**
- [ ] Lista notebooks acessíveis

---

## FASE 4 — Backlog Quality (PRIORITY 4) 🔴

### Contexto
source_count e date_updated inconsistentes vault-wide.

### Tasks

#### Task 4.1 — Populate source_count
**Estratégia:** Script Grep para contar backlinks em cada página wiki
**Arquivos:** Todos em `wiki/concepts/`, `wiki/sources/`, `wiki/entities/`
**Success Criteria:**
- [ ] source_count > 0 em todas as pages com backlinks
- [ ] source_count = 0 em stubs

#### Task 4.2 — Corrigir date_updated
**Estratégia:** Batch update para frontmatter de arquivos críticos
**Alvo:** Todos os arquivos em `wiki/` com date_updated antigo ou ausente
**Success Criteria:**
- [ ] date_updated presente em todos os arquivos wiki
- [ ] Formato: YYYY-MM-DD

---

## Ordem de Execução

```
1. [IMEDIATO] Phase 5 RNA — plano já existe, leads disponíveis
   ↓
2. [RÁPIDO] GitHub Remote — baixo esforço, configuração simples
   ↓
3. [RÁPIDO] NotebookLM — autenticação única
   ↓
4. [BACKLOG] Quality — script batch, executar quando vazio
```

---

## Checkpoint Final

- [x] Phase 5 RNA implementado + testado com 3 leads
- [x] GitHub remote conectado + push realizado
- [x] NotebookLM autenticado + notebooks listados (44 notebooks)
- [x] source_count populado vault-wide (339 arquivos)
- [ ] date_updated corrigido em arquivos críticos (DEFERRED)
- [x] Daily note atualizada com completion

---

## Notes

- **finance-control:** Não encontrado no vault. Remover da fila ativa até projeto resurfaced.
- **CTO tasks M001-M004:** Não encontrados no vault.Provavelmente relacionado a finance-control (removido).
- **Gaps resolvidos pelo daily 2026-04-22:** G-1, G-5, G-6, G-7, G-11 ✅