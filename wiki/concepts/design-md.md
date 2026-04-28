---
type: concept
title: "design.md"
date_created: 2026-04-28
date_updated: 2026-04-28
source_count: 0
tags: [design, design-system, designmd, tokens, spartana, google-labs, open-standard]
status: stable
---

# design.md — Open Standard para Design Visual guiado por AI

_Open standard criado pelo Google Labs para descrever identidade visual a agentes AI. Arquivo `design.md` no root do projeto descreve tokens, rationale e aplicacao em YAML + Markdown._

---

## O que e o design.md

O `design.md` e um arquivo padrao que permite que qualquer agente AI (Claude Code, Jules, Stitch, etc.) entenda e implemente o design system de um projeto sem intervencao humana constante.

### Estrutura do design.md

```yaml
# design.md
token:
  brand:
    primary: "#E84118"
    secondary: "#1B1464"
    accent: "#D4AF37"
  neutral:
    background: "#0a0a0f"
    surface: "#1a1a24"
    text-primary: "#f0f0f5"
    text-secondary: "#8a8a9a"

brand:
  name: "Spartana"
  tagline: "Growth Marketing Agency"
  personality: [bold, direct, premium, results-driven]
  logo_usage:
    - S em Orange (energia, CTAs)
    - PARTANA em Blue (confianca, profundidade)
    - Background Void Black

typography:
  heading:
    font: "Inter"
    weights: [700, 600]
  body:
    font: "Inter"
    weights: [400, 500]
  mono:
    font: "JetBrains Mono"

spacing:
  base: "4px"
  scale: [4, 8, 12, 16, 24, 32, 48, 64, 96]

components:
  button:
    primary:
      bg: "brand.primary"
      text: "neutral.text-primary"
      border-radius: "6px"
      padding: "12px 24px"
    secondary:
      bg: "transparent"
      border: "1px solid brand.primary"
      text: "brand.primary"
```

---

## Para que serve

### Problema que resolve

- Agentes AI aplicam styles inconsistentes entre si
- Cada implementacao tem variacao visual (anti-slop violado)
- Designer precisa revisar cada output de codigo

### Solucao

```
Design System em YAML (machine-readable)
+ Markdown Rationale (human-readable)
= Agente AI pode implementar visual consistentemente
```

---

## Onde usar

| Contexto | Aplicacao |
|----------|-----------|
| Novo projeto | `design.md` no root, agentes leem antes de codar |
| Code review | Verificar se output respeita tokens |
| Plugin/Stitch | Stitch busca `design.md` para gerar componentes |
| Claude Code | Hooks leem design tokens antes de implementar |

---

## Aplicacao Spartana

### Tokens Atuais

| Token | Valor | Uso |
|-------|-------|-----|
| `brand.primary` | #E84118 | CTAs, logo S, highlights |
| `brand.secondary` | #1B1464 | Backgrounds, PARTANA |
| `brand.accent` | #D4AF37 | Premium, destaque |
| `neutral.background` | #0a0a0f | Fundo principal |
| `neutral.surface` | #1a1a24 | Cards, modais |
| `neutral.border` | #2a2a34 | Dividers, bordas |
| `text.primary` | #f0f0f5 | Titulos, corpo |
| `text.secondary` | #8a8a9a | Descricoes, labels |

### Rationale

```
Spartana e uma agency de Growth Marketing.
Personalidade: bold, direta, premium, orientada a resultados.
Design deve refletir: energia (orange), confianca (blue), preciso (neutros).
Evitar: cores genericas, gradientes excessivos, neon fora do accent.
```

---

## Implementacao

### Em novo projeto

```bash
# Criar design.md na raiz do projeto
touch design.md

# Agentes leem automaticamente ou via hook
# Ex: .claude/settings.json -> read design.md antes de implementar
```

### Em existing project

```
1. Audit tokens atuais do codebase
2. Documentar em design.md
3. Adicionar ao repo
4. Configurar hooks de automacao
```

---

## Referencias

- [Google Labs design.md spec](https://github.com/google-labs/code) (repo not found — spec known from community references)
- [Claude plugin design-md](https://github.com/eveiljuice/claude-plugin-design-md)
- [design-md-skill by cxbl-ops](https://github.com/cxbl-ops/design-md-skill)

## Relacionado

- [[wiki/concepts/colorimetria]] — sistema de cores Spartana
- [[wiki/sources/skills/ui-ux-pro-max]] — skill de design intelligence
- [[wiki/concepts/spartano-intelligence]] — arquitetura do sistema