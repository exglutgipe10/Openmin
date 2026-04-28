---
type: concept
title: "Meta Ads"
date_created: 2026-04-28
date_updated: 2026-04-28
source_count: 2
tags: [meta-ads, facebook-ads, instagram-ads, traffico-pago, ROAS, ads-manager]
status: stable
---

# Meta Ads

> Meta Ads é a plataforma de publicidade do ecossistema Meta (Facebook + Instagram) operada através do Meta Business Manager. É o principal canal de tráfego pago usado pela [[agencia-spartana|Agência Spartana]] para gerar leads e conversões.

## Hierarquia da Plataforma

A estrutura do Meta Ads segue uma hierarquia clara, da mais básica à mais granular:

1. **Perfil pessoal** (CPF) → Pessoa → autenticações e posse
2. **Fanpage + Instagram** → vinculadas ao perfil, com tempo viram parte da empresa
3. **Business Manager (BM)** → "Empresa" no nível de CNPJ; gerencia todas as contas e ativos
4. **Conta de Anúncio** → "Escritório" que gerencia campanhas e conjuntos
5. **Pastas** → Agrupamento de campanhas
6. **Campanha** → Abriga conjuntos de anúncios; define objetivo
7. **Conjuntos de Anúncios** → Define público, orçamento, cronograma, posicionamento
8. **Anúncio** → Abriga criativos (imagens, vídeos, textos)
9. **Criativos** → Os ativos reais que o usuário vê

## Configuração e Aquecimento de Conta

### Sequência de Setup (Regra de 24h)

Processo para nova conta não suspensa:
1. **Dia 0:** Criar perfil pessoal (preencher 100% — foto, capa, trabalho, cidade)
2. **+24h:** Criar Fanpage → Autenticação 2 fatores com Google Authenticator + guardar códigos
3. **+24h:** Criar Instagram → transformar em profissional → vincular à Fanpage
4. **+24h:** Criar Business Manager → configurar Pixel via plugin "Pixel Your Site" → verificar domínio → testar com Facebook Pixel Helper
5. **+24h:** Vincular Instagram ao BM → aguardar 24h
6. **7 dias de aquecimento:** Posts orgânicos (conteúdo copiado da internet para mostrar ao Facebook que a página está ativa)
7. **Só então rodar anúncios de venda**

### Aquecimento ("Warm-up")

- 7 dias de posts antes de rodar anúncios
- Botão "Impulsionar perfil" mostra ao Facebook que é anunciante real
- Esperar 24h após criar conta de anúncios antes de criar anúncios de venda
- Construir credibilidade antes de pedir conversão direta

## Ferramentas de Audiência (Squad MIDIA-PAGA)

### Audience Building
- Scraping de seguidores de perfis concorrentes via `instagram-intelligence-suite`
- Input: `Account: ["@concorrente"], dataToScrape: "Followers"`

### Lookalike Discovery
- Scraping de hashtags de nicho
- Input: `Account: ["#nicho"], dataToScrape: "Hashtags"`

### Estratégia de Audiência

| Fonte | Tipo de Interesse | Uso |
|-------|------------------|-----|
| Followers Concorrente | Direto | Retargeting, lookalike 1% |
| Hashtags Nicho | Temático | Campanhas discovery |
| Comments alta intenção | Comportamental | Campanhas conversão |

## Métricas Chave

- **ROAS** — Return on Ad Spend: receita gerada por R$1 investido em anúncios
- **CPA** — Cost per Acquisition: custo para gerar uma conversão
- **CTR** — Click-Through Rate: percentual de cliques por impressão
- **CPC** — Cost per Click: custo por clique
- **CR** — Conversion Rate: percentual de visitantes que convertem

## Fluxos de Conversão (Framework EVD)

**Basic:** Tráfego → Página de destino → Checkout
**Intermediate:** + Pré-venda (quiz/artigo/página de captura)
**Advanced:** + Retenção (pop-ups/redirecionamentos para clientes existentes)

## Tipos de Campanhas por Objetivo

| Objetivo | Funil | Quando usar |
|----------|-------|-------------|
| Awareness | TOFU | Início de funil, brand building |
| Traffic | MOFU | Levar para conteúdo |
| Lead Generation | MOFU/BOFU | Captura de emails/dados |
| Conversions | BOFU | Venda direta |
| Retargeting | BOFU | Recuperar visitantes anteriores |

## Tipos de Perfil Social (para conteúdo)

1. **Empresa** — Marca formal
2. **Motivacional** — Inspira e educa
3. **Persona Transformada** — Mostra transformação do cliente
4. **Você mesmo** — Autenticidade do创始人

## Ferramentas de Análise Comportamental

Usadas em conjunto com Meta Ads para entender o cliente:
- Hotjar — Mapas de calor, gravações de sessão
- Crazy Egg — Testes visuais, heatmaps
- Microsoft Clarity — Gratuitos, análise de comportamento
- Mixpanel — Análise avançada de eventos

## Relacionamento com Growth Marketing

[[wiki/sources/anotacoes/mm-growth-marketing|Growth Marketing]] usa Meta Ads como uma das três ferramentas pilares (Atração, Conversão, Escala). Meta Ads é o canal primário de Atração e parte de Escala quando Campanhas são validadas e escaladas.

## Relacionamento com Squads

O [[squad-midia-paga]] (@morgan, líder) é responsável por:
1. Mapear audiência (scraping de seguidores e hashtags)
2. Criar lookalike audiences
3. Testar campanhas com públicos diferentes
4. Otimizar ROAS e CPA
5. Escalar budgets em públicos performáticos

## Related concepts

- [[squad-midia-paga]] — Squad responsável por Meta Ads
- [[facebook-ads]] — Sub-conceito (anterior ao rebranding para Meta)
- [[business-manager]] — Plataforma de gestão
- [[aquecimento-conta]] — Preparação da conta para rodar ads
- [[funil-de-vendas]] — Meta Ads opera dentro do funil (TOFU/MOFU/BOFU)
- [[lookalike-audience]] — Tipo de audiência criada no Squad

## Related sources

- [[wiki/sources/evd/nivel-3-facebook-ads-setup-escala-contingencia]] — Setup técnico completo de conta
- [[wiki/sources/evd/a-ferramenta-mais-importante-do-jogo]] — Hierarquia do Meta Ads
- [[wiki/sources/squads/squad-midia-paga]] — Squad que opera Meta Ads
- [[wiki/sources/anotacoes/mm-growth-marketing]] — Meta Ads como pilar de growth
