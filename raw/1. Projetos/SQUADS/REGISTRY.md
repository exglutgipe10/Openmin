# Registry — Squads & Agents Spartano

**Atualizado:** 2026-04-23
**Orquestrador:** Orion / AIOX-GOD-MODE

---

## SQUADS ATIVOS (Openmind)

| Squad | Líder | Especialidade | Status | Instagram Capability |
|-------|-------|---------------|--------|---------------------|
| **SPARTAN-COMMAND** | @orion | Coordenação todos os squads | ✅ | — |
| **INTELIGENCIA** | @atlas | Pesquisa, tendências | ✅ | Followers + Hashtags |
| **VENDAS** | @victor | Prospeccção, CRM | ✅ | Comments (leads) |
| **CONTEUDO** | @uma | Copy, blog, social | ✅ | Hashtags (discovery) |
| **MIDIA PAGA** | @morgan | Ads, traffic | ✅ | Followers (audience) |

---

## AGENTES OPERACIONAIS

### A-MASTER (Supremo)
| Agent | Role | Squad | Status |
|-------|------|-------|--------|
| @orion | Orquestrador Mestre | SPARTAN-COMMAND | ✅ |

### B-EXECUTIVE (Executivo)
| Agent | Role | Squad | Status |
|-------|------|-------|--------|
| @morgan | Product Manager | MIDIA PAGA | ✅ |
| @pax | Product Owner | SPARTAN-COMMAND | 🔜 |
| @gage | DevOps / Infra | INFRA | 🔜 |

### C-OPERATIONAL (Operacional)
| Agent | Role | Squad | Status |
|-------|------|-------|--------|
| @dex | Desenvolvedor Full Stack | DIGITAL | 🔜 |
| @quinn | QA / Arquiteto de Testes | GUARDAO | 🔜 |
| @aria | Arquiteto Técnico | DIGITAL | 🔜 |
| @river | Scrum Master | SPARTAN-COMMAND | 🔜 |

### D-SPECIALIST (Especialista)
| Agent | Role | Squad | Status | Instagram Capability |
|-------|------|-------|--------|---------------------|
| @atlas | Analista de Negócios | INTELIGENCIA | ✅ | Followers + Hashtags |
| @victor | SDR / Prospecção | VENDAS | ✅ | Comments + Classification |
| @uma | UX/UI + Copy | CONTEUDO | ✅ | Hashtags (discovery) |
| @dara | Data Engineer | ANALYTICS | 🔜 | — |
| @rex | Automacoes | AUTOMACOES | 🔜 | — |

---

## INSTAGRAM INTELLIGENCE SUITE — Alocação

```
┌─────────────────────────────────────────────────────────────────┐
│              INSTAGRAM INTELLIGENCE SUITE                        │
│                                                                 │
│  Capability          Owner         Squad         Custo            │
│  ─────────────────────────────────────────────────────────────  │
│  Followers           @atlas       INTELIGENCIA  $0.00085/sc     │
│  Comments            @victor      VENDAS        $0.0026/c       │
│  Hashtags            @atlas/@uma  INTELIGENCIA/ $0.00085/sc    │
│                                   CONTEUDO                       │
│  Classification      @victor      VENDAS        (Claude)         │
│  Audience Building   @morgan      MIDIA PAGA    (Followers)     │
└─────────────────────────────────────────────────────────────────┘
```

### Fluxo de Dados Instagram

```
@atlas (INTELIGENCIA)
  ├─ Followers @concorrente → audiencia base
  └─ Hashtags #nicho → trending discovery
        │
        │ reports para:
        ▼
@victor (VENDAS)          @uma (CONTEUDO)        @morgan (MIDIA PAGA)
  └─ Comments posts        └─ Hashtag analysis      └─ Audience building
        │                        │                        │
        ▼                        ▼                        ▼
  Leads QUENTE/MORNO     Calendário editorial    Lookalike audiences
  para CRM/Outreach       para posts             para Meta Ads
```

---

## PIPELINE HIERARQUIA

```
EVY (Rainha - decisão final)
  └── ORION (General - orquestracao)
        └── SPARTAN-COMMAND
              ├── INTELIGENCIA (@atlas)
              │     └── Instagram: Followers + Hashtags
              ├── VENDAS (@victor)
              │     └── Instagram: Comments + Classification
              ├── CONTEUDO (@uma)
              │     └── Instagram: Hashtag discovery
              ├── MIDIA PAGA (@morgan)
              │     └── Instagram: Audience building
              ├── INFRA (@gage)                [futuro]
              ├── DIGITAL (@dex)                [futuro]
              ├── ANALYTICS (@dara)            [futuro]
              ├── GUARDAO (@quinn)             [futuro]
              ├── CRIACAO (@uma)               [futuro]
              ├── AUTOMACOES (@rex)             [futuro]
              └── SALES (@sales-manager)        [ativo]
                    ├── @bdr (clone: @bdr-clone)
                    ├── @sdr
                    └── @closer (clone: @closer-clone)
```

---

## SKILLS CADASTRADAS (Openmind)

| Skill | Funcao | Squad | Status |
|-------|--------|-------|--------|
| `instagram-intelligence-suite` | Suite completa Instagram | INTELIGENCIA/VENDAS/CONTEUDO/MIDIA-PAGA | ✅ |
| `spartano-auto-evolution` | Auto-evolucao | — | ✅ |
| `spartano-prospeccao-local` | ICP + prospeccao B2B | VENDAS | ✅ |
| `evy-persona` | Persona Evy (Rainha) | — | ✅ |
| `concorrencia-spy` | Analise concorrencial | INTELIGENCIA | ✅ |
| `kelvin-high-ticket` | Vendas high-ticket | SALES | ✅ |

---

## PRÓXIMOS PASSOS

1. ✅ Squads criados com capabilities Instagram
2. 🔜 Integrar Apify MCP ao ambiente
3. 🔜 Testar Instagram Intelligence Suite em produção
4. 🔜 Configurar automacoes de outreach (EvolutionAPI)

---

*Registry mantido via AIOX-GOD-MODE — Openmind workspace*
