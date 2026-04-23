---
title: Raw Sources Manifest
date_created: 2026-04-22
date_updated: 2026-04-22
---

# Raw Sources Manifest

## Visão Geral

`raw/` é o repositório de fontes primárias imutáveis do vault. Segue o padrão LLM Wiki (Karpathy): o LLM **escreve e mantém** a camada wiki, nunca edita `raw/` diretamente.

## Estrutura

```
raw/
├── MANIFEST.md                    ← Este arquivo
├── Anotações/                    ← BootCamp (~298 arquivos)
│   ├── Marketing 4.0.md
│   ├── Os 5 A's do Marketing.md
│   ├── Gestão de alta Performance.md
│   ├── Método Pomodoro.md
│   ├── Funil de Vendas Inbound vs Tradicional.md
│   ├── O que é o Segundo Cérebro.md
│   ├── Growth Advisor.md
│   └── [... ~290 mais arquivos]
├── Recursos/
│   ├── TextGenerator/oalanicolas/   ← Prompts de texto
│   ├── Prompts/                     ← Templates de prompts
│   ├── Highlights Kindle/           ← 13 livros highlightados
│   ├── Anexos/                    ← Imagens, áudios, vídeos
│   └── Excalidraw/                ← Diagramas
├── 1. Projetos/
│   ├── Marketing e Vendas/EVD/
│   ├── Instituto Gênesis/
│   └── IA/ComfyUI/
├── 2. Áreas/
│   └── Pessoal/
└── Diário/                        ← 15 notas diárias (2024-2025)
```

## Fontes Principais Processadas

| Arquivo | Status Wiki | Conceito Associado |
|---------|-------------|-------------------|
| `Anotações/Marketing 4.0.md` | ✅ wiki/concepts/marketing-4-0 | Marketing 4.0 Kotler |
| `Anotações/Os 5 A's do Marketing.md` | ✅ wiki/concepts/cinco-as-marketing | 5 A's Kotler |
| `Anotações/Gestão de alta Performance.md` | ✅ wiki/concepts/gestao-alta-performance | Gestão Alta Performance Grove |
| `Anotações/Método Pomodoro.md` | ✅ wiki/concepts/metodo-pomodoro | Pomodoro |
| `Anotações/Funil de Vendas Inbound vs Tradicional.md` | ✅ wiki/concepts/funil-inbound-vs-tradicional | Funil Inbound vs Tradicional |
| `Anotações/O que é o Segundo Cérebro.md` | ✅ wiki/concepts/segundo-cerebro | Segundo Cérebro |
| `Anotações/Growth Advisor.md` | ✅ wiki/concepts/growth-advisor | Growth Advisor |
| `Anotações/Obsidian - A Ferramenta Ideal...md` | ⚠️ Parcial | Obsidian |
| `Anotações/Dominando as Tags.md` | ⚠️ Parcial | Tags Obsidian |

## Fontes Não Processadas (Pending)

### Livros Kindle Highlights
- Carnegie — Como Fazer Amigos
- Covey — 7 Habitos
- Kotler — Marketing
- Allen — Getting Things Done
- [... mais 8]

### Outros
- `Anotações/CitizenAI/*` — Checkpoints e aulas
- `Anotações/Sinerg.IA/*` — Aulas de IA
- `Anotações/Bolha do Marketing Digital.md`
- `Anotações/LEI DE PARETO AO CUBO.md`
- `Anotações/Neuromarketing.md`
- `Anotações/Redes Neurais.md`
- `Anotações/Machine Learning.md`
- `Anotações/CLIP.md`, `VAE.md`, `UNet.md`, etc. (ComfyUI)

## Regra

> **raw/ é imutável.** Se uma fonte contém informação incorreta, a correção vai na wiki com backlink para a fonte original. Nunca editar `raw/` diretamente.

## Relacionamento

- `raw/Anotações/` → BootCamp course → processado em wiki/sources/bootcamp/
- `raw/Recursos/Highlights Kindle/` → highlights de livros → processar em wiki/sources/livros/
- `raw/Diário/` → journal pessoal → manter como está

## Source Count (pending population)

O campo `source_count` em cada página wiki deve refletir quantas fontes primárias informam aquela página. Workflow:
1. Nova página wiki criada a partir de 1+ arquivos raw/
2. `source_count` = número de arquivos raw/ que alimentaram a página
3. Backlinks na página wiki apontam para os arquivos raw/ correspondentes
