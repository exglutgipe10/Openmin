# LLM Wiki Pattern — Karpathy

## Referência

- Gist: <https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f>
- Vídeo: Hermes AI + Karpathy LLM Wiki (Julian Goldie SEO)

## Core Idea (TL;DR)

O LLM não apenas recupera chunks de documentos na hora da query — ele **incrementalmente constrói e mantém um wiki persistente** de arquivos markdown interligados.

Diferença crucial:
- **RAG tradicional:** recupera de raw docs a cada query, não há acumulação
- **LLM Wiki:** o conhecimento é compilado uma vez e mantido atualizado. Cross-references já existem. Contradições já são marcadas. Síntese já reflete tudo.

## Arquitetura (3 camadas)

### Layer 1 — Raw Sources

Documentos, PDFs, vídeos, artigos, podcasts. Fontes primárias, guardadas em `raw/sources/` do vault. Imutáveis — nunca editar diretamente.

### Layer 2 — LLM Wiki (compilation layer)

- O LLM **escreve e mantém** — não o humano
- Uploads não são apenas indexados, são **lidos e integrados**
- Atualiza entity pages, revisa topic summaries, marca contradições
- Ao adicionar nova fonte → o LLM integra no wiki existente

### Layer 3 — Interface (Obsidian + LLM side-by-side)

- LLM do lado, Obsidian do outro
- LLM faz as edições, humano navega e verifica
- Obsidian = IDE, LLM = programmer, wiki = codebase

## Quando Usar

- Apropriado para contextos onde se acumula conhecimento ao longo do tempo
- **Pessoal:** goals, health, psychology, self-improvement
- **Research:** papers, artigos, relatórios — síntese evolving
- **Business/Team:** internal wiki alimentada por Slack, meetings, docs
- **Competitive analysis, due diligence, trip planning, course notes**

## Exemplo Prático — Skills Index

- Origem: 90+ notas individuais no INBOX → uma nota consolidada
- Atualização: links para [[wiki/concepts/skills-spartanas-analise]], [[wiki/entities/organizacoes/evy]], [[wiki/questions/cerebro-spartano-status]]
- Próximo: MOCs preenchidos ligam de volta às skills relevantes

## Implicação para o Cérebro Spartano

### Antes (RAG tradicional)

```text
Fontes → embedding → vector DB → retrieve chunks → LLM responde
Problema: não há acumulação, a cada pergunta rediscover everything
```

### Depois (LLM Wiki pattern)

```text
Fontes → LLM lê e compila → wiki persistentemente atualizado
       → usuário query → LLM já sabe, responde direto
       → nova fonte → LLM integra e atualiza wiki
```

### Nosso setup atual

- **spartano-vault:** já é o wiki layer ([[wiki/concepts/MOC-Agencia-Spartana]] como mapa central)
- **Hermes Agent / Evy:** o LLM que lê fontes e compila no vault ([[wiki/concepts/squad-spartana]])
- **Backend FastAPI:** precisaria existir para ingestão de PDFs e arquivos
- **Karpathy-inspired:** o agente deveria **escrever e manter** as notas, não apenas recover

### O que muda na prática

1. Não usar o vault apenas como storage — usar como **compiled knowledge**
2. Agente (Evy) responsible por integrar novas informações e manter notas atualizadas
3. Cada nota é uma **entity page** ou **topic summary** interligada
4. Contradições entre fontes devem ser marcadas explicitamente

## Status Atual

- ❌ Backend não existe (não tem como ingerir PDFs e processar)
- ✅ Vault existe com estrutura básica ([[wiki/concepts/MOC-Agencia-Spartana]], MOCs complementares)
- ✅ Hermes Agent disponível como LLM ([[wiki/entities/organizacoes/evy]])
- ⚠️ Capivara não configurado ainda

## Próximo Passo

Criar um squad AIOX para construir o backend de ingestão com base nesse pattern.
