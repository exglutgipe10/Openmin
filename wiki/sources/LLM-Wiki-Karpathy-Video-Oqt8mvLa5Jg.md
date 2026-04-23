# LLM Wiki — Karpathy's Pattern (Vídeo)

**Fonte:** https://www.youtube.com/watch?v=Oqt8mvLa5Jg
**Tipo:** Anúncio/Tutorial
**Data:** 2026

## Resumo

Este vídeo é um anúncio: o LLM Wiki Pattern de Karpathy agora é uma **skill built-in do Hermes Agent** (`/llm-wiki`). O vídeo explica o pattern e porque é superior ao RAG tradicional.

---

## O Problema com RAG Tradicional

A maioria das pessoas usa LLMs com documentos assim:
1. Faz upload de ficheiros
2. O LLM recupera chunks relevantes no momento da query
3. Gera uma resposta

Isto chama-se **RAG (Retrieval-Augmented Generation)** — funciona, mas tem um defeito fundamental:

> **O LLM redescoobre conhecimento do zero em cada pergunta.** Não há acumulação. Pede algo subtil que requer sintetizar 5 documentos diferentes? O LLM tem de encontrar e juntar os fragmentos todas as vezes. Nada é construído. Cada sessão começa de zero.

NotebookLM, ChatGPT file uploads, a maioria dos sistemas RAG trabalham assim.

---

## A Solução: LLM Wiki Pattern

O pattern funciona de forma diferente:

> Em vez de apenas recuperar de documentos brutos no momento da query, o LLM **incrementally builds and maintains a persistent Wiki** — uma colecção estruturada e interligada de ficheiros Markdown que fica entre ti e as fontes brutas.

**Fluxo:**
1. Adicionas uma nova fonte
2. O LLM lê-a, extrai a informação-chave
3. **Integra na Wiki existente** — actualiza páginas de entidades, revê sumários de tópicos, nota onde novos dados contradizem claims antigas

O conhecimento é compilado **uma vez** e depois mantido actual — não rederivado em cada query.

---

## As 3 Camadas da Wiki

### Camada 1 — Raw Sources (Fontes Brutas)
- Material fonte imutável
- Artigos web, PDFs, transcripts
- Guardados exactamente como recebidos

### Camada 2 — The Wiki
- **Entity pages**: pessoas, organizações, produtos
- **Concept pages**: tópicos e técnicas
- **Comparison pages**: alternativas comparadas
- **Query result pages**: respostas guardadas que valem a pena manter

### Camada 3 — Schema
- Ficheiro único: `schema.md`
- Define regras de estrutura, convenções, taxonomia de tags
- Mantém tudo consistente à medida que a Wiki cresce

---

## A Regra Crítica

> **You never write the Wiki yourself. The AI writes and maintains all of it.**

Tú és responsável por:
- Sourcing
- Exploração
- Fazer as perguntas certas

O AI faz:
- Resumir
- Cross-referenciar
- Filer (arquivar)
- Bookkeeping

---

## Na Prática (Workflow)

1. Escreve `/llm-wiki` seguido de um tópico de pesquisa
2. O agente lê o schema e index existentes para perceber o que já existe no vault
3. Começa a ingerir fontes da web, código, papers
4. Constrói a Wiki página a página
5. Tú manténs o agente aberto de um lado e o Obsidian do outro

> **"Obsidian is your IDE. The AI is the programmer. The Wiki is the code base."**

O agente cria/edita com base na tua direcção de pesquisa, e tú navegas os resultados em tempo real, segues links, verificas o graph view.

---

## O Que o Agente Cria Automaticamente

- **Entity pages** para cada pessoa e organização notável que encontra
- **Concept pages** para cada técnica e tópico
- **Cross-links** com WikiLinks — conceitos relacionados ficam sempre conectados
- **Flags de contradição** quando nova informação contradiz antiga

---

## Implicações

| Caso | Sem Wiki | Com Wiki |
|------|---------|----------|
| Pesquisador | Redescobrir papers todas as vezes | Síntese já feita após semanas de leitura |
| Developer | Agregar docs de framework do zero | Wiki viva do que aprendeste sobre o codebase |
| Equipa negócio | Manutenção manual que ninguém faz | AI mantém Wiki alimentada por Slack, meetings, docs |

---

## Citação Chave

> **"The key insight is that knowledge compounds. A Wiki that has been built up over 6 months is not just 6 months of notes. It is a structured, cross-referenced, living map of everything you know. And that is fundamentally different from a folder full of documents."**

---

## Conexão com Cérebro Spartano

O **Cérebro Spartano** é precisamente uma implementação do LLM Wiki Pattern:
- `spartano-vault` = A Wiki (Camada 2)
- Fontes brutas (PDFs, YouTube, áudio) = Camada 1
- `schema.md` + templates = Camada 3
- Agentes (Hermes, Orion, Enxame) = o AI que mantém a Wiki

O vídeo confirma que estamos a construir a coisa certa.

---

## Tags
#llm-wiki #karpathy #knowledge-management #hermes-agent #pattern #rag #obsidian
