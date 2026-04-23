---
phase: 03-follow-up
plan: 01
type: execute
wave: 1
depends_on: []
files_modified:
  - wiki/Cerebro-Spartano-Status.md
autonomous: false
requirements:
  - FUP-01
  - FUP-02
  - FUP-03

must_haves:
  truths:
    - "N8N workflow is active and processing leads"
    - "Follow-up table exists with test data"
    - "Leads receive follow-up messages on schedule"
    - "Status tracking reflects lead progression"
  artifacts:
    - path: "wiki/sources/projetos/Caixa-Rapido/WORKFLOWS/04-Follow-Up.json"
      provides: "N8N workflow definition"
    - path: "wiki/sources/projetos/Caixa-Rapido/WORKFLOWS/04-Follow-Up.md"
      provides: "Follow-up logic documentation"
    - path: "wiki/Cerebro-Spartano-Status.md"
      provides: "Phase 3 status tracking"
  key_links:
    - from: "N8N workflow"
      to: "PostgreSQL followups table"
      via: "postgres node 'Buscar Pendentes'"
    - from: "N8N workflow"
      to: "EvolutionAPI"
      via: "HTTP Request node 'Enviar Mensagem'"
---

<objective>
Set up the 3/7/14 day follow-up sequence in N8N with a test lead, and update status tracking.
</objective>

<context>
@wiki/sources/projetos/Caixa-Rapido/WORKFLOWS/04-Follow-Up.json
@wiki/sources/projetos/Caixa-Rapido/WORKFLOWS/04-Follow-Up.md

## Critical Gap
The leads.csv is currently EMPTY (header only). No test data exists to validate the follow-up workflow.

## Decision Coverage
- FUP-01: Workflow N8N follow-up (from ROADMAP)
- FUP-02: Scripts Dia 3, 7, 14 (from ROADMAP)
- FUP-03: Rastrear status (from ROADMAP)
</context>

<tasks>

<task type="auto">
  <name>Task 1: Create followups table in PostgreSQL</name>
  <files>wiki/sources/projetos/Caixa-Rapido/WORKFLOWS/04-Follow-Up.md</files>
  <action>
  1. Connect to PostgreSQL database (same instance used in Phase 2)
  2. Create the followups table:

  ```sql
  CREATE TABLE IF NOT EXISTS followups (
    id SERIAL PRIMARY KEY,
    telefone VARCHAR(20),
    nome VARCHAR(200),
    empresa_nome VARCHAR(200),
    cidade VARCHAR(100),
    status VARCHAR(50) DEFAULT 'enviado',
    ultimo_envio TIMESTAMP DEFAULT NOW(),
    proximo_envio TIMESTAMP DEFAULT NOW() + INTERVAL '3 days',
    created_at TIMESTAMP DEFAULT NOW()
  );
  ```

  3. Insert one test lead to enable workflow validation:

  ```sql
  INSERT INTO followups (telefone, nome, empresa_nome, cidade, status, ultimo_envio, proximo_envio)
  VALUES (
    '5535999999999',
    'Teste Optica',
    'Optica Teste BH',
    'Belo Horizonte',
    'enviado',
    NOW() - INTERVAL '4 days',
    NOW()
  );
  ```

  Note: The telefone should be a real number from Phase 2 messages (check logs/message_ids from Phase 2 execution). Replace with actual number if available.
  </action>
  <verify>
    <automated>psql -h localhost -U postgres -d spartano -c "SELECT COUNT(*) FROM followups;"</automated>
  </verify>
  <done>followups table exists with at least 1 test lead (status: enviado, proximo_envio <= NOW())</done>
</task>

<task type="auto">
  <name>Task 2: Import N8N workflow from JSON</name>
  <files>wiki/sources/projetos/Caixa-Rapido/WORKFLOWS/04-Follow-Up.json</files>
  <action>
  1. Start N8N if not running: `n8n start` (or verify service status)
  2. Open N8N UI at http://localhost:5678
  3. Create new workflow from JSON:
     - Click "Workflows" > "Import from JSON"
     - Paste the contents of 04-Follow-Up.json
     - Save workflow as "Spartana - Follow-up Automation"
  4. Configure PostgreSQL credentials in the "Buscar Pendentes" node if not already configured
  5. Verify the HTTP Request node points to correct EvolutionAPI endpoint (http://localhost:8080/message/sendText/secretaria-v3)
  6. Activate the workflow
  </action>
  <verify>
    <automated>N8N workflow "Spartana - Follow-up Automation" shows status: active</automated>
  </verify>
  <done>N8N workflow imported, PostgreSQL credentials configured, workflow active</done>
</task>

<task type="checkpoint:human-verify" gate="blocking">
  <name>Task 3: Verify follow-up execution</name>
  <what-built>N8N workflow running with test lead in followups table</what-built>
  <how-to-verify>
    1. Check in N8N that the workflow has processed the test lead (check "Executions" tab)
    2. Verify the followup record was updated: `SELECT status, ultimo_envio, proximo_envio FROM followups WHERE id=1;`
    3. Confirm status changed to 'followup_2' and proximo_envio is NOW() + 3 days
    4. Check EvolutionAPI message log to confirm message was sent
    5. If message sent successfully: approve and proceed to update Cerebro-Spartano-Status.md
  </how-to-verify>
  <resume-signal>Type "approved" or describe issues</resume-signal>
</task>

</tasks>

<verification>
- followups table created with correct schema
- At least 1 test lead present with status 'enviado' or 'followup_2'
- N8N workflow active and has executed at least once
- Message sent via EvolutionAPI (check message_id in logs)
</verification>

<success_criteria>
1. N8N workflow "Spartana - Follow-up Automation" is active
2. followups table exists with test data
3. Workflow executed and updated lead status from 'enviado' to 'followup_2'
4. Cerebro-Spartano-Status.md updated to reflect Phase 3 progress
</success_criteria>

<output>
After completion, create summary to: .planning/quick/260423-ecv-sdr-agent-phase-3-follow-up-sequence-con/260423-ecv-SUMMARY.md
</output>