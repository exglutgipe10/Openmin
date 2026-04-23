# Domain Pitfalls: Spartana AI Agent System

**Project:** Spartana — Sistema de IA Operacional para PMEs
**Domain:** AI Agent Orchestration + Knowledge Base Management + WhatsApp Automation
**Researched:** 2026-04-17
**Confidence:** MEDIUM

> Note: Web search unavailable during research session. Findings based on documented patterns from similar systems (LangChain, AutoGPT, CrewAI, conversational AI deployments) and publicly reported failures at companies deploying production AI agents. Confidence lower than ideal — validate critical items before implementation.

---

## Critical Pitfalls

Mistakes that cause system-wide failures, data corruption, or project abandonment.

### Pitfall 1: Agent Loops Without Exit Conditions

**What goes wrong:** Agents enter infinite loops of execution — re-triggering the same skill, re-querying the same data, re-writing the same note.

**Why it happens:** No explicit termination conditions defined for agent tasks. Orchestrator (Hermes) trusts the agent to stop, but agents optimize for task completion, not task boundary awareness.

**Consequences:**
- Budget explosion: each loop costs LLM calls
- Vault pollution: same note rewritten hundreds of times
- System unresponsive: agent grid stuck in recursive execution

**Prevention:**
```
Every Hermes skill MUST define:
- max_iterations: number (default 3)
- completion_criteria: string[] (what "done" looks like)
- exit_on_empty_context: boolean (stop if RAG returns no results)

Every AIOX task MUST have:
- timeout_ms: number
- retry_policy: { max_retries: 2, backoff_ms: 1000 }
- escalation_path: what happens if timed out
```

**Phase mapping:** Phase 3 (Hermes Chat with AIOX Integration) must implement this before any skill goes live.

**Detection:** Monitor `hermes/executions` for tasks exceeding 10 iterations. Alert at iteration 7.

---

### Pitfall 2: Vault Frontmatter Contract Violation

**What goes wrong:** Notes created without required YAML frontmatter fields, breaking the knowledge indexing pipeline.

**Why it happens:** Agent or human creates a note without all required fields (`id`, `tipo`, `titulo`, `criado`, `status`, `tags`, `fonte`, `agente_criador`, `embedding_sync`, `confianca`). System continues operating — notes appear in vault but are invisible to RAG queries and Hermes context fetch.

**Consequences:**
- RAG returns partial results — some knowledge invisible
- Hermes context is incomplete
- Vault stats become inaccurate
- Embedding sync fails silently for affected notes

**Prevention:**
```
Enforce at WRITE time, not READ time:

VAULT_WRITE_HOOK (checks before any .md file is created/modified):
1. Parse frontmatter from file
2. Validate all required fields present
3. Validate field types (status enum, confianca 0.0-1.0, etc.)
4. If invalid: REJECT write + return error with missing fields
5. If valid: proceed + auto-generate id if missing

OBSIDIAN_PLUGINS: Enforce via templater plugin
BACKEND_WEBHOOK: Reject POST to /vault/* that lacks frontmatter
```

**Phase mapping:** Phase 1 Task 1.3 (Templates with frontmatter) must be completed before any ingestion task runs.

**Detection:** Periodic audit task (Vault Keeper already has Stats Updater — add frontmatter validation to it). Flag notes with `embedding_sync: false` after 24h.

---

### Pitfall 3: WhatsApp Message Loops (Customer + System)

**What goes wrong:** Bot sends message → customer replies → bot interprets reply as new intent → sends same response → customer replies again → infinite loop.

**Why it happens:** WhatsApp automation doesn't distinguish between:
- Customer message requiring response
- Customer reply to previous bot message (already handled)
- System notification that shouldn't trigger response

**Consequences:**
- Customer receives duplicate messages
- Customer blocks number → lost opportunity
- WhatsApp Business account flags for spam behavior
- Brand damage: "that annoying bot"

**Prevention:**
```
EVOLUTIONAPI_INTEGRATION rules:
1. Message deduplication: track last 10 message IDs per session, ignore duplicates
2. Intent classification BEFORE response:
   - Is this a REPLY to a bot message? → Mark as handled, no new response needed
   - Is this a NEW customer intent? → Process normally
3. Cooldown between responses: minimum 3s between sends to same number
4. Human handoff threshold: if same lead triggers same response 3x, escalate to human

HERMES_SKILL routing for WhatsApp:
- Incoming message → Hermes classifies: new_intent | reply | system_notification
- Only new_intent triggers skill execution
- reply marks conversation context updated, no response
```

**Phase mapping:** MVP delivery (WhatsApp agent) cannot launch without this. This is a launch blocker, not a post-launch fix.

**Detection:** Track response_rate per lead. If >3 responses in 5 minutes to same lead → alert + auto-pause.

---

### Pitfall 4: Cost Cascade from Unbounded Context Windows

**What goes wrong:** Hermes fetches large context from vault → includes in LLM prompt → exceeds context window → costs spike 10x due to API pricing tiers → monthly budget consumed in days.

**Why it happens:** RAG returns top-10 results, each potentially 1000+ tokens. 10 results × 1000 tokens = 10K tokens per query. 100 queries/day = 1M tokens. At Gemini pricing, R$ 300/month evaporates in hours.

**Consequences:**
- Budget exhausted mid-month
- Agents stop working (API rejects due to quota)
- System unavailable for critical operations

**Prevention:**
```
CONTEXT BUDGET ENFORCEMENT:
1. Hard limit per query: max 2048 tokens of RAG context
2. Tiered retrieval:
   - Simple query → top-3 results only
   - Complex query → top-5 results + summary of others
   - Audit query → top-10 + include "what was skipped"
3. Token budget per day:
   - Daily limit: R$ 10/day (enforced via API key quotas)
   - Alert at 70% usage
   - Circuit breaker at 90% usage (reject new queries, serve cached responses)

PAPERCLIP (control plane) responsibilities:
- Track daily LLM costs per agent
- Alert when agent exceeds allocation
- Auto-throttle low-priority tasks when budget > 80%
```

**Phase mapping:** Phase 1 (Foundation) must implement cost tracking alongside the ingestion pipeline. Don't defer billing alerts.

**Detection:** `paperclip/costs` dashboard with per-agent spend. Alerting threshold: 70% of daily budget consumed by noon.

---

### Pitfall 5: Embedding Drift / Stale Vector Index

**What goes wrong:** Vault has 500 notes → 500 embeddings in Pinecone. Notes get updated → embeddings become stale. RAG returns old information as if current. Hermes makes decisions based on outdated context.

**Why it happens:** No systematic re-embedding on note updates. Frontmatter has `embedding_sync: false` but no process forces re-sync. Notes in `02-PERMANENT` are treated as immutable when they evolve.

**Consequences:**
- RAG answers are factually wrong (reflect old state)
- Hermes decisions based on stale context
- Knowledge system loses trustworthiness
- Users learn to ignore "AI suggestions"

**Prevention:**
```
SYNC TRIGGERS (implement in Phase 4 Task 4.6):
1. On note WRITE: trigger embedding update for that note (async, within 5 min)
2. On note MOVE: update embedding metadata (namespace, path)
3. On note DELETE: remove embedding from Pinecone
4. Periodic full re-sync: weekly scan for `embedding_sync: false` notes

CONFIDENCE DECAY:
- Notes with `confianca: 0.9` but unchanged for 90+ days → reduce to 0.6
- Notes with reduced confidence → lower ranking in RAG results
- Force re-read of high-importance notes (MOCs, client briefings) every 30 days

VAULT_KEEPER responsibility (Phase 2 Task 2.1):
- Embedding Sync: Re-index notes with `embedding_sync: false`
- Add to keeper run: check embedding age, flag stale for refresh
```

**Phase mapping:** Phase 2 (Vault Keeper) is when this becomes critical. Phase 4 (Cron Sync Automation) is when it gets automated.

**Detection:** `embeddings/stats` endpoint shows average embedding age. Alert if >25% of index hasn't been refreshed in 30 days.

---

## Moderate Pitfalls

Issues that cause significant problems but can be recovered without rewrite.

### Pitfall 6: Hermes Skill Routing Without Fallback

**What goes wrong:** User query triggers a skill → skill fails → Hermes has no fallback → returns generic error or loops.

**Why it happens:** Skills defined with happy paths only. No graceful degradation when skill execution fails (LLM timeout, API error, missing vault context).

**Prevention:**
```
HERMES SKILL FAILURE HANDLING:
skill.execute() must return: { success: boolean, result: any, error: string, fallback_suggested: string }

On failure:
1. Log error with full context (query, skill, squad, timestamp)
2. Return to user: "I couldn't complete that task. Suggestion: [fallback]"
3. Fallback options:
   - knowledge.query fails → offer manual vault search
   - sdr.prospect fails → offer lead research via manual search
   - content.create fails → offer template-based generation
4. NEVER fail silently and return empty result

SKILL REGISTRY with health:
- Each skill has: last_success, last_failure, consecutive_failures, average_duration
- Hermes avoids routing to skills with consecutive_failures > 3 until reviewed
```

---

### Pitfall 7: Session Context Bleed Between Customers

**What goes wrong:** WhatsApp conversation with Lead A → context contains Lead B's data → response references wrong company/contact.

**Why it happens:** Session memory not isolated per conversation thread. Hermes session context is global (last 50 interactions) but WhatsApp conversations are per-lead.

**Prevention:**
```
SESSION ISOLATION:
1. WhatsApp conversations tracked per phone number
2. Hermes session_id = `whatsapp:{phone_number}`
3. Session memory scoped to: conversation with that specific lead
4. Cross-lead context only via explicit RAG query (not from session memory)

CONVERSATION CONTEXT MANAGEMENT:
- Incoming message from +55 31 99999-0001 → Load session whatsapp:+5531999990001
- Session contains: last 10 exchanges with this lead ONLY
- Global context (vault knowledge) only via RAG retrieval
```

---

### Pitfall 8: Karpathy Method Applied Incorrectly (Mixed-Content Notes)

**What goes wrong:** Notes contain multiple unrelated concepts because "it's faster to dump everything in one note." Vault becomes unusable for RAG. System degrades to "random file storage."

**Why it happens:** Pressure to "just save the content" leads to skipping the atomic note principle. Vault Keeper classification helps but cannot fix fundamentally mixed content.

**Prevention:**
```
INGESTION PIPELINE atomicity check (Phase 1 Task 1.2):
When processing PDF/DOCX:
1. Gemini extracts concepts as LIST, not single blob
2. For each concept: create SEPARATE note
3. Index creates: main note + N atomic concept notes + linking

DEMO ENFORCEMENT:
- When user creates manual note without following template → prompt with template
- Dashboard shows "notes without concepts linked" as health metric

VAULT_KEEPER AGGRESSIVE MODE (Phase 4 Task 4.5):
- Automatically extracts concepts from mixed-content notes
- Proposes atomic note split to user
- Creates backlinks between extracted concepts and source note
```

---

### Pitfall 9: Over-Engineered Agent Hierarchy

**What goes wrong:** System has 15 agent types, 40 skills, 8 squads → complexity overwhelms maintenance → agents stop being used → system abandoned.

**Why it happens:** Designing for theoretical maximum capability instead of MVP validation. PRD specifies 12 skills but the real risk is adding more "because it might be useful."

**Prevention:**
```
START WITH MINIMUM VIABLE ORCHESTRATION:
Phase 1-2: 3 agents maximum (Ingestor, Vault Keeper, Hermes Router)
Phase 3: Add SDR agent only after basic routing validated
Phase 4: Add Analytics agent only after core loop validated

SKILL ADDITION RULE:
- New skill only when EXISTING skills have been used successfully 50+ times
- New agent only when EXISTING agents show resource contention
- New squad only when agents show clear team-role specialization need

COMPLEXITY BUDGET:
- Document every agent/skill/squad decision with: why needed, success metric, removal criteria
- If you can't define removal criteria → don't add it
```

---

### Pitfall 10: Compliance Blind Spots (LGPD Audio Storage)

**What goes wrong:** Meeting recordings stored in vault → customer data (voice, names, business info) on local filesystem → no consent mechanism → potential LGPD violation.

**Why it happens:** Transcription pipeline stores raw audio in vault without consent tracking. Brazilian LGPD requires clear consent for data processing, especially biometric (voice).

**Prevention:**
```
DATA COMPLIANCE FOR AUDIO/VIDEO:
1. Consent flag per meeting transcription:
   - `consent_given: true/false`
   - `consent_date: ISO8601`
   - `consent_method: explicit|verbal|implied`
2. Audio files stored in SEPARATE folder from transcripts:
   - `07-COMPLIANCE/audio-raw/` (not in main vault, not indexed)
   - Only transcripts in vault
3. Retention policy:
   - Audio > 90 days → auto-delete
   - Transcript > 2 years → review for archiving vs delete
4. Right to deletion:
   - If lead requests data deletion → delete audio + transcript + embeddings

WHATSAPP MESSAGE RETENTION:
- Messages older than 6 months → archived (not deleted, for audit)
- Customer can request message history deletion
- Paperclip maintains audit log of deletions
```

**Phase mapping:** Phase 1 Task 1.3 (Audio Transcription) is the trigger point. Compliance framework must exist before first audio is processed.

---

## Minor Pitfalls

Tolerable issues with straightforward mitigation.

### Pitfall 11: Obsidian Vault Path Hardcoded

**What goes wrong:** Vault path in code breaks when vault moves or machine changes.

**Prevention:** Environment variable `OBSIDIAN_VAULT_PATH` enforced. No default path in code. On startup, validate path exists.

---

### Pitfall 12: SSE Progress Streams Disconnect

**What goes wrong:** Frontend loses SSE connection during long job (PDF processing takes 60s). Progress stops, user thinks system hung.

**Prevention:** SSE reconnect with backoff (1s, 2s, 4s, max 30s). Job status polling as fallback if SSE fails. Show last known progress with "updating..." indicator.

---

### Pitfall 13: Mixed Language Content in PT-BR Vault

**What goes wrong:** Gemini model inserts Chinese/Japanese characters into Portuguese text. Happens when model confuses scripts.

**Prevention:** Post-generation validation: scan for Unicode ranges `[\u4E00-\u9FFF]` (CJK) and `[\u3040-\u30FF]` (Japanese). If detected, regenerate or flag for human review.

---

## Phase-Specific Warnings

| Phase | Topic | Likely Pitfall | Mitigation |
|-------|-------|---------------|------------|
| Phase 1 | Foundation | Vault structure incomplete → all downstream tasks fail | Validate Karpathy folders exist before building ingestion |
| Phase 1 | PDF Ingestion | Large PDF exhausts memory → backend crashes | Chunk processing with streaming, max 50 pages per job |
| Phase 2 | Vault Keeper | Auto-move misclassifies important notes → data loss feeling | Keep history of moves, easy undo, never auto-delete |
| Phase 2 | Hermes Routing | Skill overlap → same query triggers different skills → inconsistent | Define clear intent boundaries, log routing decisions |
| Phase 3 | AIOX Integration | AIOX goes down → Hermes has no executor → system frozen | Local fallback: Hermes queues tasks, executes when AIOX returns |
| Phase 3 | WhatsApp Agent | Message storms during off-hours → cost spike | Business hours mode: queue messages outside 8am-8pm |
| Phase 4 | Feedback Loop | Feedback gaming → agents optimize for thumbs-up not real value | Track actual outcome (lead closed, content published) not just feedback |
| Phase 4 | PWA Offline | Offline queue grows → sync conflicts on reconnect | Timestamped operations, latest-wins, manual conflict resolution UI |

---

## Success Metrics for Pitfall Avoidance

| Pitfall | Metric to Monitor |
|---------|------------------|
| Agent Loops | Max iterations per task < 5 |
| Frontmatter Violation | 100% of vault notes have required fields |
| WhatsApp Loops | Zero duplicate sends to same lead in 24h |
| Cost Cascade | Daily cost variance < 20% from baseline |
| Embedding Drift | Average embedding age < 14 days |
| Session Bleed | Zero cross-lead context contamination |
| Mixed Content | >80% of notes are atomic (single concept) |
| Complexity | Agent/skill/squad count unchanged since Phase 2 |
| LGPD | 100% of audio transcripts have consent flag |

---

## Sources

- **LOW confidence — web search unavailable during session**
- Patterns inferred from: LangChain GitHub issues (agent loops), AutoGPT failure reports, CrewAI production deployments, WhatsApp Business API documentation, Brazilian LGPD text (Lei 13.709/2018)
- Validation recommended for: WhatsApp message deduplication specifics, LGPD audio retention requirements, Gemini context window pricing tiers (2026 data)

---

## Roadmap Implications

**Phase 1 is highest risk:** Vault structure + frontmatter enforcement must be solid before any ingestion or Hermes work begins. If Phase 1 shortcuts, every subsequent phase compounds the debt.

**Phase 2-3 risk:** Over-engineering (Pitfall 9) is tempting given the PRD scope. Resist. Ship minimum viable orchestration first.

**Phase 4 risk:** Feedback loops and self-optimization require a working system to optimize against. Don't start Phase 4 until Phases 1-3 are stable.