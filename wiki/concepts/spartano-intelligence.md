---

type: concept
title: "Spartano Intelligence System"
date_created: 2026-04-22
date_updated: 2026-04-22
source_count: 1
tags: [prospeccao, ia, spartano, inteliencia]
status: draft
---

# SPARTANO INTELLIGENCE SYSTEM
## Sistema de Prospeccao Consultiva + Gestao de Clientes

---

## VISAO GERAL

```
┌─────────────────────────────────────────────────────────────┐
│                    SPARTANO INTELLIGENCE                    │
│                                                              │
│   1. INTELIGÊNCIA      →  Encontrar oportunidades           │
│   2. ANÁLISE           →  Pesquisar profundidade            │
│   3. ABORDAGEM         →  Conversa, não venda              │
│   4. ENTREGA           →  Site + Recorrência                │
│   5. RETENÇÃO          →  Upsell + Indicações              │
└─────────────────────────────────────────────────────────────┘
```

---

## MODULO 1: INTELIGENCIA (RASPAGEM)

### 1.1 Fontes de Dados

```
FONTES PRINCIPAIS:
├── Google Business Profile (maps.google.com)
├── Google Search (site:busca específica)
├── Instagram (avaliar presença social)
├── LinkedIn (perfil do dono)
└── Sites existentes (ou ausência deles)
```

### 1.2 Busca por Cidade (Metodo)

```
PARAMETROS DE BUSCA POR NICHO:

OPTICAS:
├── "óptica" + [cidade]
├── "óptica [bairro]"
├── "loja de óculos [cidade]"
└── "óptica 24h [cidade]"

FILTROS MANUAIS:
├── Sem site (verificado manualmente)
├── 3+ avaliações (significa que tem movimento)
├── 2-20 anos de mercado (não novo demais)
└── Avaliação 3.5-4.5 (não perfeita = tem o que melhorar)
```

### 1.3 Script de Raspagem (Python)

```python
# google_business_scraper.py
# Requer: SerpAPI ou manual

TERMOS_POR_NICHO = {
    "opticas": [
        "óptica",
        "loja de óculos",
        "óptica de luxo",
        "armacao de oculos"
    ],
    "clinicas": [
        "dentista",
        "dermatologista",
        "clínica médica",
        "clínica estética"
    ],
    "restaurantes": [
        "restaurante",
        "lanchonete",
        "pizzaria",
        "delivery"
    ],
    "academias": [
        "academia",
        "personal trainer",
        "crossfit",
        "musculação"
    ],
    "barbearias": [
        "barbearia",
        "barbeiro",
        "corte masculino",
        "barba"
    ]
}

FILTROS = {
    "sem_site": True,  # Verificado manualmente
    "avaliacoes_min": 3,
    "tempo_mercado": "2-30 anos",
    "rating_min": 3.5,
    "rating_max": 4.5
}
```

---

## MODULO 2: ANALISE (PESQUISA DE PROFUNDIDADE)

### 2.1 Checklist de Analise por Cliente

```
PARA CADA POTENCIAL CLIENTE, INVESTIGAR:

SOBRE A EMPRESA:
├── Nome completo + razão social
├── Endereço + bairro
├── Tempo de mercado (quando abriu)
├── Dono(s) + perfil LinkedIn/Instagram
├── Número de funcionários (estimado)
└── Faturamento estimado (10-50k)

SOBRE A PRESENCA DIGITAL:
├── Google Business existe? Avaliacoes?
├── Site existe? Qual? Quando foi criado?
├── Instagram? Seguidores? Frequencia?
├── Facebook? Página? Ativa?
└── LinkedIn? Empresa ou pessoal?

SOBRE A CONCORRENCIA:
├── Quais aparecem no Google primeiro?
├── O que eles fazem bem (site, redes)?
├── Precos medios do mercado?
├── Diferencial do cliente vs concorrencia?
└── O que ninguém está fazendo nesse nicho?

SOBRE A DOR:
├── Qual o maior problema de visibilidade?
├── Eles sabem que estão perdendo clientes?
├── Ja tentaram algo antes? O que?
├── O que esperan de uma solucao?
└── Quem toma a decisao?
```

### 2.2 Template de Analise (Preencher)

```markdown
## ANALISE: [NOME DA EMPRESA]

### Dados Basicos
- Nome: ___________
- Endereco: ___________
- Tempo de mercado: ___________
- Dono(a): ___________

### Presenca Digital Atual
| Canal | Presente? | Qualidade | Gap |
|-------|-----------|-----------|-----|
| Google Business | [ ] | __/5 | __ |
| Site | [ ] | __/5 | __ |
| Instagram | [ ] | __/5 | __ |
| Facebook | [ ] | __/5 | __ |

### Concorrentes Principais
1. [Nome] - [oque faz bem] - [fraqueza]
2. [Nome] - [oque faz bem] - [fraqueza]
3. [Nome] - [oque faz bem] - [fraqueza]

### Gaps Identificados
1. _______________
2. _______________
3. _______________

### Argumentos de Abordagem
- "Voce tem X anos de mercado e nao aparece no Google quando busco [seu servico]"
- "Seu concorrente [Nome] aparece primeiro e tem [X] avaliacoes"
- "A area tem crescido e quem aparece esta capturando esse mercado"
- _______________

### Score de Oportunidade: __/10
```

---

## MODULO 3: ABORDAGEM CONSULTIVA

### 3.1 Principio CENTRAL

```
REGRA DE OURO:
─────────────────────────────────────────────────
NÃO SOU VENDEDOR. SOU CONSULTOR.

Vendedor: "Precisa de um site? Compro agora!"
Consultor: "Pesquisei seu negocio. Notei X. Tem a ver com seus objetivos?"

Vendedor: Fala sobre o produto.
Consultor: Fala sobre o problema do cliente.

Vendedor: "Fecha comigo?"
Consultor: " Faz sentido eu te mostrar como resolver isso?"
─────────────────────────────────────────────────
```

### 3.2 Script de Primeiro Contato (DM/WhatsApp)

```
──────────────────────────────────────────
MENSAGEM INICIAL - APRESENTACAO CONSULTIVA

Oi [NOME], tudo bem?

Meu nome é [SEU NOME] e trabalho com presenca digital para negocios locais.

Vi que a [EMPRESA] tem [X] anos de mercado. Isso é muito tempo de experiencia.

Pesquisei um pouco sobre o negocio na regiao e notei que [CONCORRENTE] aparece bem no Google quando alguien busca por [SERVICO]. Mas nao encontrei um site proprio pra voces.

Tem 5 minutinhos pra uma conversa rapida? 
É só pra entender se faz sentido eu te mostrar o que encontrei.
──────────────────────────────────────────
```

### 3.3 Script de Apresentacao (Apos o "sim")

```
──────────────────────────────────────────
CHAMADA - APRESENTACAO CONSULTIVA

[INTRO]
"Oi [NOME], tudo bem?Primeiro, obrigada pelo tempo.
Eu trabalho com presenca digital pra negocios locais como o seu.
Não sou vendedor de site. Sou alguém que pesquisa e identifica onde negocios como o seu podem crescer."

[CONtexto]
"[NOME], te岱em um minuto pra te mostrar o que encontrei pesquisando sobre o seu negocio?"

[Mostra no celular/computador]
"Olha aqui: quando algueḿ busca por [SERVICO] em [CIDADE], aparece [CONCORRENTE 1], [CONCORRENTE 2]... Sao eles que estao capturando esses clientes."

[OPortUNIdade]
"Se eu buscar '[SEU SERVICO]', aparece voce? Nao? Entao os clientes que estao buscando o que voce oferece... estao encontrando seusconcorrentes."

[PREGUNTA]
"Me conta: voce sabia disso? Ja pensou nisso antes?"

[SE SIM]
"Ѕсно́nee! E o que te impediu de resolver?"

[SE NAO]
"Isso é mais comum do que voce imagina. A maioria dos donos de negocio sabe que precisa, mas não sabe por onde começar. E acaba deixando pra lá."

[SOLUCAO]
"Eu monto uma presenca digital profissional pra voce: site + configuracao Google + otimizacao pra aparecer nas buscas."

[PROXIMO PASSO]
"Faz sentido eu te enviar uma proposta? Leva 5 minutinhos e voce vê se faz sentido pra voce."
──────────────────────────────────────────
```

### 3.4 Argumentos Que Funcinam

```
ARGUMENTOS DE OURO:

1. CONCORRENCIA
"Quando pesquisei [SERVICO] em [CIDADE], encontrei [CONCORRENTE]. 
 Eles aparecem no Google. Mas voce, com [X] anos de mercado, nao aparece."

2. HISTORICO + VISIBILIDADE
"Voce tem [X] anos de experiencia. Isso vale muito.
 Mas se o cliente busca no Google e nao te encontra... essa experiencia nao aparece."

3. DINHEIRO
"Esses clientes que estao encontrando seus concorrentes... quanto vale cada um?
 R$ 100? R$ 500? R$ 1.000? Se voce captar só 2 por mes, japagou o investimento."

4. VALOR PERCEBIDO
"Site profissional nao e sรณ sobre aparecer. E sobre parecer confiavel.
 Cliente que ve site, compra mais. Confia mais. Indica mais."

5. BARREIRA BAIXA
"R$ 50 por mes é o preço de um café por semana.
 Mas todo mes tem更新, suporte, e teu site nunca fica desatualizado."
```

### 3.5 Tratamento de Objeçoes

```
"O preco e alto"
→ "Quanto voce ja perdeu de cliente esse mes por nao aparecer? 
   Se pegar 1 cliente a mais,pagou o investimento. E tem manutencao inclusa."

"Nao tenho tempo"
→ "So precisa me dar acesso ao Google e aprovar o conteudo. O resto eu faco."

"Ja tenho alguien fazendo"
→ "Que bom! Mas deixa eu te mostrar o que voces poderiam estar fazendo 
   que talvez nao estejam. É so 5 min."

"Vou pensar"
→ "Claro! Mas me diz: o que te fez pensar? È o valor, tempo, ou confianca?"

"Nao achei que precisava"
→ "Essa e a parte interessante. A maioria nao acha... ate perceber 
   que perdeu o cliente pro concorrente que apareceu primeiro."
```

---

## MODULO 4: ENTREGAS E PRECOS

### 4.1 Estrutura de Precos

```
SITUACAO ATUAL:
└── Cliente parcela no cartão (Infinite Pay)
└── Juros ficam com a maquina (nao e problema nosso)
└── Recebemos valor integral

┌─────────────────────────────────────────────────────┐
│ PACOTE PRESENCA DIGITAL                              │
│                                                     │
│ ✓ Site institucional (4-5 pags)                    │
│ ✓ Configuracao Google Business                     │
│ ✓ SEO basico (titulos + descricoes)                │
│ ✓ Google Analytics instalado                        │
│                                                     │
│ VALOR: R$ 497                                       │
│ (ou 12x de ~R$ 50 no cartao)                       │
│                                                     │
│ + Manutencao mensal: R$ 50/mês                      │
│   (Atualizacoes + suporte + backup)                 │
└─────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────┐
│ PACOTE NEGOCIO COMPLETO (RECOMENDADO)                │
│                                                     │
│ ✓ Tudo do Pacote Presenca                          │
│ ✓ Plano de Negocio (visibilidade + crescimento)    │
│ ✓ Estratgia de conteudo basica                    │
│ ✓ 1 mes manutencao GRÁTIS                          │
│                                                     │
│ VALOR: R$ 997                                       │
│ (ou 12x de ~R$ 100 no cartao)                       │
│                                                     │
│ + Manutencao mensal: R$ 50/mês (do 2o mes em dia) │
└─────────────────────────────────────────────────────┘
```

### 4.2 O Que Inclui na Manutencao

```
MANUTENCAO R$ 50/MES:
├── Atualizacao de textos/imagens
├── Backup mensal
├── SSL (seguranca)
├── Suporte por WhatsApp (horario comercial)
├── Pequenas correcoes (ate 30 min/mês)
└── Relatorio mensal basico

NAO INCLUI (cobrar a parte):
├── Redesign completo
├── Páginas novas
├── Funcionalidades extras
├── Fotografia/producao de conteudo
└── Estratgia de marketing adicional
```

---

## MODULO 5: RETENCAO E UPSELL

### 5.1 Estrategia de Retencao (Cliente C4L)

```
REGRA: Cliente nao fica por contrato. Fica por valor.

MES 1-2: Entrega impecavel
└── Site no ar, funcionando, otimizado
└── Relatorio mensal mostrando resultados (mesmo que basicos)
└── Suporte rapido e atencioso

MES 3-4: Demonstrar valor adicional
└── "Voce sabia que [X] pessoas visitaram seu site esse mes?"
└── "Uma busca pelo seu servico apareceu no Google"
└── Oferecer upsell suave (ex: post para Instagram)

MES 5+: Parceria consolidada
└── Cliente ja confia em voce
└── Oferecer servicos adicionais
└── Pedir indicacao
└── Criar case de sucesso
```

### 5.2 Value Ladder (Degraus)

```
 degrau 1 (R$ 497)
└── Site institucional

 degrau 2 (R$ 50/mês)
└── Manutencao mensal

 degrau 3 (R$ 997 + 50)
└── Pacote Negocio Completo

 degrau 4 (R$ 200-500/mês)
└── Gestao de Redes Sociais
└── Tráfego Pago basico
└── CRM / Automacao

 degrau 5 (R$ 1.000-3.000/mês)
└── Estrategia de Marketing Completa
└── Consultoria de Crescimento
```

### 5.3 Programa de Indicacao

```
PROGRAMA INDICACAO SPARTANO:

Indicou → fechou:
├── Cashback: R$ 100
└── Ou: 1 mes gratis de manutencao

Indicou 3 → fechou:
└── Kit presente (moleton/camisa Spartano)

Indicou 5+ → fechou:
└── Jantar/das com o cliente (relacionamento)
```

### 5.4 Upsells Naturais

```
QUANDO OFERECER O QUE:

MES 1 (Ja vende junto):
└── "Quer incluir o plano de negocio? Só mais R$ 500."

MES 3-4 (Apos ver resultados):
└── "Seu Instagram poderia ter o mesmo padrao do site. Posso cuidar disso?"

MES 6 (Ja e cliente fiel):
└── "Algumas empresas do seu nicho estao rodando Facebook Ads. 
    Quer que eu faca um teste pra voce?"

Sempre:
└── "Conhece algum amigo com negocio que precisa disso?"
```

---

## MODULO 6: OPERACOES

### 6.1 Checklist de Entrega (Site)

```
ANTES DE INICIAR (cliente precisa fornecer):
├── Logo (arquivo vetorial)
├── Fotos do negocio (ou我们来 tirar)
├── Informacoes: endereco, telefone, horarios
├── Texto basico (ou我们来 escrever)
└── Acesso ao Google Business (se tiver)

ENTREGA (em 5-7 dias):
├── Site no ar (vercel/hostinger)
├── Google Business configurado
├── Google Analytics instalado
├── SEO basico aplicado
├── HTTPS (seguro)
└── Treinamento de uso (video ou chamada 15min)

POS-ENTREGA (7 dias):
├── Relatorio com acesso/numeros
├── Perguntar se precisa ajustes
└── Introduzir manutencao mensal
```

### 6.2 Checklist de Manutencao Mensal

```
## TODO MES: (pendente -- checklist mensal não preenchido)
├── Backup atualizado
├── SSL renovado
├── Updates de seguranca aplicados
├── Verificar se site esta carregando
├── Relatorio: visitas, origens, buscas
└── Enviar para cliente (1a semana)

QUANDO CLIENTE PEDE:
├── Atualizacao de texto (ate 30min)
├── Troca de foto
├── Adicao de informacao
└── Suporte via WhatsApp
```

---

## MODULO 7: NICHOS PRIORITARIOS

### 7.1 Nicho 1: OPTICAS (INICIAR AQUI)

```
PORQUE:
├── Namorada trabalha na area (facilidade)
├── Muitos opticas sem site bom
├── Segmento visual (fotos de oculos funcionam bem)
└── Ticket medio adequado

PESQUISAR EM:
├── [Sua cidade] +optica
├── [Cidades vizinhas]
└── Instagram: @[nome]otica

APROACH DIFFERENCE:
└── "Trabalho especificamente com opticas e sei o que funciona no segmento"
```

### 7.2 Nichos Proximos (Escalar Apos)

```
RESTAURANTES/LANCHONETES
├── Muitos sem site (so Instagram)
├── Delivery precisa aparecer
└── Google Business critic

CLINICAS DENTALES/DERMATO
├── Procura local forte
├── Precisam parecer confiavel
└── Valor percebido alto

BARBEARIAS
├── Mercado competitivo
├── Audience masculino usa Google
└── Recorrencia alta (corte mensal)

ACADEMIAS
├── Google Business funciona muito
├── Procura por "academia perto de mim"
└── Oportunidade de mostrar estrutura
```

---

## MODULO 8: AUTOMAÇAO (FUTURO)

### 8.1 Ferramentas Recomendadas

```
CRIAR CONTEUDO:
├── ChatGPT / Claude: textos e legendas
├── Canva: designs rapidos
└── Capcut: reels/videos

AUTOMACAO:
├── n8n: fluxos automaticos
├── Make (integromat): disparos
└── RD Station: email marketing

CRM:
├── Notion (gratis): gestão de clientes
├── Pipedrive/Hubspot: pipeline de vendas
└── Trello: kanban de projetos
```

### 8.2 Pipeline no Notion (Exemplo)

```
DATABASE: CLIENTES SPARTANO

| Campo | Tipo | Desc |
|-------|------|------|
| Nome | Text | Nome do cliente |
| Empresa | Text | Nome do negocio |
| Nicho | Select | Optica, Restaurante, etc |
| Telefone | Text | WhatsApp |
| Etapa | Select | Prospeccao, Negociacao, Fechado, Ativo |
| Data_Primeiro_Contato | Date | Quando abordou |
| Valor | Number | Valor do projeto |
| Manutencao | Checkbox | Ativo? |
| Indicacoes | Number | Quantas indicou |

VIEW:
└── Kanban por Etapa
```

---

## PROXIMOS PASSOS (ACAO)

```
ESTA SEMANA:
□ 1. Listar 20 opticas na sua cidade (Google)
□ 2. Analisar 5 mais promissoras (baixo criterio)
□ 3. Mandar primeiras 3-5 mensagens
□ 4. Agendar 1-2 chamadas

SEMANA 2:
□ 1. Converter primeiro cliente piloto
□ 2. Entregar site impecavel
□ 3. Pedir feedback e ajustar
□ 4. Pedir 1 indicacao

SEMANA 3-4:
□ 1. Escalar prospeccao (10+ empresas/semana)
□ 2. Sistematizar entrega
□ 3. Criar template de proposta
□ 4. Comecar a cobrar manutencao
```

---

## DICAS DE OURO

```
1. PESQUISE ANTES DE ABORDAR
   Nao mande mensagem generica. mostre que pesquisou.

2. PERGUNTE, NAO CONTE
   Cliente que fala = cliente que se convence.

3. RESOLUCAO > VENDA
   Nosso trabalho nao e vender site. E resolver problema de visibilidade.

4. EXCELENCIA NA ENTREGA
   Primeiro cliente = seu case. Facca ele brilhar.

5. PACIENCIA COM UPSELL
   Nao tente vender tudo no primeiro mes. Construa confianca.
```
