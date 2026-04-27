---

tipo: conceito
criado: 2026-04-23
atualizado: 2026-04-23
source_count: 0
tags: [colorimetria, design, cores, rgb, cmyk, hsl, lab, teoria-das-cores]
stack: [design-system, frontend]
fonte: research
links_relacionados: [[wiki/concepts/MOC-Marketing-Digital]], [[projects/spartana-agency/design-system/DESIGN.md]]
---

# Colorimetria — Teoria das Cores para Design Digital

> **Resumo:** Sistema de gestão de cores para comunicação visual. Cobre modelos RGB (luz), CMYK (tinta), HSL/LAB, psicologia das cores e aplicação prática em interfaces digitais.

---

## 1. Modelos de Cor

### RGB (Aditivo — Telas)
**Uso:** Telas, monitores, websites, Three.js

```
Red + Green + Blue = Branco (luz somada)
Cada canal: 0-255 (8 bits)
Hex: #RRGGBB
```

| Cor | Hex | RGB |
|------|-----|-----|
| Spartana Orange | `#E84118` | (232, 65, 24) |
| Spartana Blue | `#1B1464` | (27, 20, 100) |
| Spartana Light | `#F5F5F5` | (245, 245, 245) |
| Gold | `#D4AF37` | (212, 175, 55) |

### CMYK (Subtrativo — Impressão)
**Uso:** Impressoras, materiais gráficos, revistas

```
Cyan + Magenta + Yellow + Key(Black) = pigmentos
Percentual: 0-100% por canal
```

### HSL (Matiz, Saturação, Luminosidade)
**Uso:** Filtros CSS, manipulação de cores em design

| Cor | HSL |
|------|-----|
| Spartana Orange | hsl(9°, 81%, 50%) |
| Spartana Blue | hsl(242°, 67%, 24%) |
| Gold | hsl(43°, 70%, 52%) |

---

## 2. Aplicação Spartana (Marca Real)

```
Logo "SPARTANA":
├── S em Orange (#E84118) — energia, ação, CTA
├── PARTANA em Blue (#1B1464) — confiança, profundidade
└── Background: Void Black (#0a0a0f)

Paleta Funcional:
├── Accent Primary: #E84118 (botões, destaques)
├── Accent Secondary: #1B1464 (backgrounds, logo)
├── Background: #0a0a0f (fundo escuro)
└── Surface: #1a1a24 (cards, containers)
```

---

## 3. Harmonias de Cor

### Complementar (Contraste Máximo)
```
Orange (#E84118) + Blue (#1B1464)
Usar: CTAs opostos, alertas importantes
```

### Análoga (Harmonia Natural)
```
#E84118 com tons de vermelho/laranja
```

### Triádica (Equilíbrio)
```
#E84118 + #1B1464 + neutros
```

---

## 4. Psicologia das Cores

### Cores Quentes (Avançam)
| Cor | Emoção | Uso Spartana |
|-----|--------|--------------|
| Laranja (#E84118) | Entusiasmo, ação | Logo S, CTAs |

### Cores Frias (Recuam)
| Cor | Emoção | Uso Spartana |
|-----|--------|--------------|
| Azul (#1B1464) | Confiança, profissionalismo | Logo PARTANA |

---

## 5. Hierarquia de Cores Spartana

```
1. Accent Primária (#E84118)
   → Botões principais, links, hover states

2. Accent Secundária (#1B1464)
   → Backgrounds de seções, elementos decorativos

3. Backgrounds
   → Void Black (#0a0a0f): fundo principal
   → Surface (#1a1a24): cards, modais

4. Textos
   → Primary (#f0f0f5): títulos, corpo
   → Secondary (#8a8a9a): descrições
```

---

## 6. Regras Anti-Slop

```
❌ PROIBIDO:
- Neon glow além do accent (#00ff88fake)
- Cores genéricas (purple #8B5CF6, cyan #06B6D4)
- Gradientes excesivos em textos
- Mistura de famílias sem propósito
- Saturação > 80% (exceto accent primary)

✅ PERMITIDO:
- Accent Spartana Orange (#E84118) como único punch
- Tonalidades de Blue (#1B1464) para profundidade
- Neutros escuros para backgrounds
- Monocromático com punch de accent
```

---

## 7. Contraste WCAG

| Ratio | Nível | Exemplo |
|-------|-------|---------|
| 21:1 | AAA | #f0f0f5 sobre #0a0a0f |
| 7:1 | AAA | #f0f0f5 sobre #1a1a24 |
| 4.5:1 | AA | #8a8a9a sobre #0a0a0f |

---

## 8. Quick Reference — Cores Spartana

| Nome | Hex | RGB | HSL | Uso |
|------|-----|-----|-----|-----|
| Void Black | #0a0a0f | 10,10,15 | 240°,10%,5% | Background |
| Surface Dark | #12121a | 18,18,26 | 240°,10%,9% | Secondary BG |
| Carbon Layer | #1a1a24 | 26,26,36 | 240°,10%,12% | Cards |
| Border | #2a2a34 | 42,42,52 | 240°,10%,18% | Dividers |
| Text Primary | #f0f0f5 | 240,240,245 | 240°,5%,95% | Main text |
| Text Secondary | #8a8a9a | 138,138,154 | 240°,8%,57% | Descriptions |
| Primary Blue | #4A6CF7 | 74,108,247 | 228°,88%,63% | Primary CTA |
| Spartana Blue | #1B1464 | 27,20,100 | 242°,67%,24% | Secondary |
| Gold | #D4AF37 | 212,175,55 | 43°,70%,52% | Premium |
| Spartana Orange | #E84118 | 232,65,24 | 9°,81%,50% | Urgency |

---

## 9. Referências

- [Color Theory Fundamentals - Sessions.edu](https://www.sessions.edu/notes-on-design/a-guide-to-color-theory/)
- [RGB vs CMYK Systems - Color Psychology](https://www.colorpsychology.org/blog/rgb-cmyk-color-systems/)
- [Teoria das Cores - Chief of Design](https://chiefofdesign.com.br/teoria-das-cores/)
- [WebAIM Contrast Checker](https://webaim.org/resources/contrastchecker/)
