---

id: dashboard_dataview
tipo: dashboard
titulo: Dashboard Operacional — Spartana
criado: 2026-04-20
atualizado: 2026-04-20
status: active
source_count: 1
tags: [dashboard, dataview, operational, paperclip, agents, budget]
fonte: Spartana Backend
agente_criador: heartbeat_writer + intelligence_service
---

# Dashboard Operacional — Spartana

> **Última atualização:** `= date(today)` às `= dateformat(date(now), "HH:mm")`
> **Backend:** `http://localhost:8000` | **Vault:** `E:\AI\Spartano\Openmind\wiki\`

---

## Status dos Agentes (Heartbeats)

```dataviewjs
// Lê heartbeat files de paperclip/heartbeats/
const hbPath = "E:/AI/Spartano/Agencia-Spartana/paperclip/heartbeats";
const agents = ["orion", "bdr", "sdr", "closer", "atendimento"];
const now = Date.now();
const DEAD_THRESHOLD_MS = 120_000; // 2 min

let table = [];
for (let ag of agents) {
  const file = dv.io.file(`${hbPath}/${ag}.json`);
  let status = "❓ Unknown", lastSeen = "—", age = "—";
  try {
    const content = await dv.io.load(`${hbPath}/${ag}.json`);
    const json = JSON.parse(content);
    const ms = new Date(json.last_seen).getTime();
    const alive = (now - ms) < DEAD_THRESHOLD_MS;
    status = alive ? "🟢 Alive" : "🔴 DEAD";
    lastSeen = json.last_seen ? json.last_seen.slice(0,16).replace("T"," ") : "—";
    age = alive ? "✓" : `+${Math.floor((now-ms)/1000)}s ago`;
  } catch(e) {
    status = "🔴 DEAD";
  }
  table.push([ag, status, lastSeen, age]);
}

dv.table(["Agente", "Status", "Last Seen (UTC)", "Age"], table);
```

---

## Budget do Mês (`= dateformat(date(now), "YYYY-MM")`)

```dataviewjs
const spendPath = "E:/AI/Spartano/Agencia-Spartana/paperclip/budget/spend.json";
const month = new Date().toISOString().slice(0, 7); // YYYY-MM
const LIMIT = 300;

try {
  const content = await dv.io.load(spendPath);
  const json = JSON.parse(content);
  const monthData = json[month] || {};
  const agents = ["orion", "bdr", "sdr", "closer", "atendimento"];
  let table = [["Agente", "Gasto (R$)", "Limite", "% Usado", "Status"]];
  for (let ag of agents) {
    const spent = monthData[ag]?.spent || 0;
    const pct = Math.round((spent/LIMIT)*100);
    const bar = "▓".repeat(Math.floor(pct/10)) + "░".repeat(10-Math.floor(pct/10));
    const status = pct >= 100 ? "🔴 BLOQUEADO" : pct >= 80 ? "🟡 ALERTA" : "🟢 OK";
    table.push([ag, `R$ ${spent.toFixed(2)}`, `R$ ${LIMIT}`, `${pct}% ${bar}`, status]);
  }
  // Total
  const total = Object.values(monthData).reduce((s,a) => s + (a.spent||0), 0);
  const totalPct = Math.round((total/LIMIT/agents.length)*100);
  const totalBar = "▓".repeat(Math.floor(totalPct/10)) + "░".repeat(10-Math.floor(totalPct/10));
  table.push(["**TOTAL**", `R$ ${total.toFixed(2)}`, `R$ ${LIMIT*agents.length}`, `${totalPct}% ${totalBar}`, ""]);
  dv.table(["Agente", "Gasto (R$)", "Limite", "% Usado", "Status"], table);
} catch(e) {
  dv.paragraph("⚠️ `paperclip/budget/spend.json` não encontrado. Budget tracking inativo.");
}
```

---

## Alertas Recentes (últimos 10)

```dataview
TABLE WITHOUT ID
file.ctime as "Hora",
row.Agente as "Agente",
row.Status as "Status",
row.Reason as "Motivo"
FROM "E:/AI/Spartano/Agencia-Spartana/logs"
WHERE file.name = "heartbeat_alerts.md"
SORT file.ctime DESC
LIMIT 10
```

---

## Intelligence — Outputs Recentes

```dataview
TABLE WITHOUT ID
file.link as "Arquivo",
file.ctime as "Criado em"
FROM "E:/AI/Spartano/Agencia-Spartana/outputs/intelligence/staging"
SORT file.ctime DESC
LIMIT 10
```

---

## Relatórios Diários (últimos 7)

```dataview
TABLE WITHOUT ID
file.link as "Relatório",
file.ctime as "Criado em"
FROM "E:/AI/Spartano/Agencia-Spartana/outputs/relatorios/diarios"
SORT file.ctime DESC
LIMIT 7
```

---

## Auditoria — Últimos Eventos

```dataview
TABLE WITHOUT ID
file.ctime as "Hora",
row.agent_id as "Agente",
row.event as "Evento",
row.category as "Categoria"
FROM "E:/AI/Spartano/Agencia-Spartana/logs/audit"
WHERE file.extension = "jsonl"
SORT file.ctime DESC
LIMIT 10
```

---

## API Endpoints Disponíveis

| Endpoint | Método | Descrição |
|----------|--------|-----------|
| `http://localhost:8000/` | GET | Health check |
| `http://localhost:8000/health` | GET | Status detalhado |
| `http://localhost:8000/intelligence/analyze` | POST | Rodar análise de inteligência |
| `http://localhost:8000/intelligence/status` | GET | Status do serviço de inteligência |
| `http://localhost:8000/ingest/trigger` | POST | Webhook N8N |

---

## Repositório de Configs

```
E:\AI\Spartano\Agencia-Spartana\
├── paperclip/
│   ├── heartbeats/      ← status alive/dead dos agentes
│   ├── budget/spend.json ← gasto por agente por mês
│   ├── employees/       ← configs dos agentes
│   └── intelligence/    ← templates de output
├── backend/services/    ← lógica de enforcement
├── outputs/
│   ├── intelligence/    ← insights gerados (staging → approved)
│   └── relatorios/      ← diários e semanais
└── logs/
    ├── heartbeat_alerts.md
    └── audit/
```

---

*Dashboard atualizado a cada refresh do Obsidian (Ctrl+R)*
*Dados de heartbeat: atualizados a cada 30s pelo backend*
