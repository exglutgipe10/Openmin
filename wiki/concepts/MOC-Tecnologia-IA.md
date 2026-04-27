---

id: "moc-tecnologia-ia-uuid"
tipo: map-of-content
titulo: "MOC - Tecnologia / IA"
criado: 2026-04-13
atualizado: 2026-04-16
status: permanente
source_count: 10
tags: [moc, tecnologia, ia]
fonte: manual
agente_criador: manual
links_relacionados: []
embedding_sync: false
embedding_version: "text-embedding-004"
confianca: 1.0
---

# MOC - Tecnologia / IA

## Stack da Agência

A stack técnica da [[wiki/entities/organizacoes/agencia-spartana]] é formada por:

- **n8n** — Automação de workflows (principal gargalo: conexão WSL ↔ Windows)
- **Supabase** — Banco de dados + autenticação
- **Docker** — Containerização
- **Browserbase** — Scraping via CDP
- **Pinecone** — Vector DB para RAG
- **Obsidian** — Vault de conhecimento (spartano-vault em `/mnt/e/AI/Spartano/`)
- **NotebookLM** — Memória AI de longo alcance (cloud Google)

## Agentes

A operação é suportada pela [[wiki/concepts/squad-spartana]], com:
- **Hermes Agent** — Orquestrador principal (roda a Evy)
- **OpenClaude (MiniMax M2.7)** — Executor de tarefas delegadas
- **Claude Code** — Coding agent (Windows)
- **NotebookLM** — Memória e pesquisa

## LLM Wiki Pattern

O vault segue o [[wiki/concepts/llm-wiki-pattern]] — Karpathy pattern de compiled knowledge, não apenas storage. A [[wiki/entities/organizacoes/evy]] é a interface que opera esse padrão.

## Automation Stack (Caixa-Rapido)

O projeto [[wiki/questions/caixa-rapido]] usa:
- **N8N** — Workflows em `PROJECTS/Caixa-Rapido/WORKFLOWS/`
- **EvolutionAPI** — WhatsApp API (instância `secretaria-v3`)
- **NotebookLM** — Pesquisa e inteligência
- **PostgreSQL** — Follow-up tracking

## Skills e Automação

As skills que alimentam os agentes estão em [[wiki/concepts/skills-spartanas-analise]] — análise de skill-creator, aiox, instagram.

## Limitações Conhecidas

- n8n não acessível do WSL (conexão bloqueada)
- Whisper local não funciona (sem GPU)
- Browser morre após ~18-20 extrações consecutivas

## Próximos Passos
- [ ] Preencher MOC com tecnologias específicas
- [ ] Ligar skills ao MOC de tecnologia
