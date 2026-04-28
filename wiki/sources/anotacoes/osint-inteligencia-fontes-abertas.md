---
type: source
title: "OSINT - Inteligência de Fontes Abertas"
aliases: []
date_created: 2025-05-10
date_updated: 2025-05-10
source_file: raw/Anotações/OSINT.md
source_url: ""
author: ""
date_published: 2025-05-10
source_count: 0
tags: [osint, ciberseguranca, investigacao]
status: draft
---

## TL;DR

OSINT (Inteligência de Fontes Abertas) é a coleta e análise de informações públicas disponíveis na internet. Criar uma ferramenta própria requer estudar ferramentas existentes (Maltego, SpiderFoot), aprender Python, dominar técnicas (Google Hacking, coleta de metadados), contribuir para open-source e respeitar ética/legal (LGPD).

---

## Key Claims

### 1. O que é OSINT

- Coleta, análise e interpretação de informações públicas disponíveis na internet
- Fontes: redes sociais, sites de empresas, bancos de dados públicos, ferramentas de busca
- Aplicações: cibersegurança, investigações criminais, marketing, jornalismo, análise de riscos

### 2. Ferramentas Principais

| Ferramenta | Descrição | Relevância |
|---|---|---|
| Maltego | Mapeia relações entre pessoas, empresas, IPs, acesso a 58 fontes de dados | Estudo para visualizações de redes |
| SpiderFoot | Mais de 200 módulos, analisa IPs, domínios, e-mails | Integração múltiplas fontes de dados |
| OSINT Framework | Organiza fontes de dados e ferramentas, open-source | Base para diretórios personalizados |
| Shodan | Busca dispositivos IoT, portas abertas, vulnerabilidades | Desenvolvimento de busca avançada |
| Operative Framework | Coleta informações públicas sobre sites e empresas, Python | Exemplo multi-plataforma |

### 3. Passos para Desenvolver Ferramenta Própria

1. **Estudar ferramentas existentes** — entender funcionalidades e identificar lacunas
2. **Aprender Python** — web scraping (BeautifulSoup, Scrapy), APIs (requests), análise de dados (pandas), visualização (Matplotlib, NetworkX)
3. **Dominar técnicas de OSINT** — Google Hacking, coleta de metadados (Metagoofil), análise de redes sociais, Whois e DNS
4. **Contribuir para open-source** — OSINT Framework no GitHub, adicionar fontes, forkar e personalizar
5. **Desenvolver própria ferramenta** — definir objetivo claro, coletar dados, armazenar/processar, apresentar resultados
6. **Testar e refinar** — casos reais, garantir precisão e relevância

### 4. Considerações Éticas e Legais

- Cumprir termos de serviço das plataformas acessadas
- Respeitar leis de privacidade (LGPD no Brasil)
- Evitar práticas ilegais: coleta de dados sem consentimento, softwares de espionagem
- Cibercriminosos também usam OSINT para engenharia social e phishing

### 5. Recursos em Português

- [HackerSec](https://hackersec.com/osint-inteligencia-de-fontes-abertas/) — artigos e tutoriais
- [IBSEC](https://ibsec.com.br/10-ferramentas-osint-para-ciberseguranca/) — 10 ferramentas detalhadas
- [SegInfo](https://seginfo.com.br/2019/03/29/tutorial-como-obter-informacoes-do-alvo-com-a-ferramenta-operative-framework/) — tutoriais práticos

---

## Key Sources

- [HackerSec - OSINT Inteligência de Fontes Abertas](https://hackersec.com/osint-inteligencia-de-fontes-abertas/)
- [IBSEC - 10 Ferramentas OSINT para Cibersegurança](https://ibsec.com.br/10-ferramentas-osint-para-ciberseguranca/)
- [SegInfo - Tutorial Operative Framework](https://seginfo.com.br/2019/03/29/tutorial-como-obter-informacoes-do-alvo-com-a-ferramenta-operative-framework/)
- [Maltego](https://www.maltego.com)
- [SpiderFoot](https://www.spiderfoot.net)
- [OSINT Framework](https://osintframework.com)
- [Shodan](https://www.shodan.io)
- [IBM - O que é OSINT](https://www.ibm.com/br-pt/topics/osint)

---

## Concepts

- [[wiki/concepts/prospeccao-b2b-metodologia]]
- [[wiki/concepts/icp-cliente-ideal]]

---

## Open Questions

- Como usar OSINT para prospecção B2B de forma ética?
- Quais são as ferramentas OSINT mais eficazes para mapeamento de empresas?

---

## Raw Quotes

> "Criar seu próprio OSINT envolve uma combinação de aprendizado técnico, prática com ferramentas existentes e contribuição para projetos open-source."

> "Sempre respeite a legalidade e a ética, e utilize recursos em português para apoio."