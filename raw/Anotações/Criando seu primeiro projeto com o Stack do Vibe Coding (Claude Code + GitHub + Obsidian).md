---
title: Criando seu primeiro projeto com o Stack do Vibe Coding (Claude Code + GitHub + Obsidian)
source: https://www.youtube.com/watch?v=PNmV75GH610
author:
  - "[[rafael-melgaco]]"
published: 2026-04-22
created: 2026-04-22
description: Quer começar a construir e monetizar soluções com Vibe Coding? Essa aula é a Introdução ao mundo do Vibe Codiung com tudo que você precis apara dar o start Inicial.Entre para a nossa Comunidade, com
tags:
  - clippings
  - IA
  - Obsidian
  - Rafael-Melgaço
---
![](https://www.youtube.com/watch?v=PNmV75GH610)

Quer começar a construir e monetizar soluções com Vibe Coding? Essa aula é a Introdução ao mundo do Vibe Codiung com tudo que você precis apara dar o start Inicial.  
  
Entre para a nossa Comunidade, com acesso à todas gravações, cursos e formações: https://programaelixir.automatiklabs.com.br

## Transcript

**0:00** · tarde, rapaziada.

**0:02** · Bora que bora. Agora foi testando o áudio. Vamos ver se hoje o microfone bom dos magos vai funcionar.

**0:17** · Beleza. Beleza. Deixa eu ajustar minhas telas. Cara, meu obsidian desconfigurou tudo do nada. Por isso o atraso aqui.

**0:27** · Deixa eu só ajustar a tela aqui para ficar no jeito.

**0:37** · É isso. Boa tarde, rapaziada. Boa tarde.

**0:39** · Boa tarde. Bora que bora começar.

**0:42** · Hoje nós estamos aqui para botar na prática o que nós aprendemos na aula de ontem. Quem não participou da aula de ontem, cara, vocês têm aí até o fim do dia de hoje, eh, para consumir o conteúdo que foi passado no dia de ontem, né? E basicamente hoje nós vamos colocar em prática, nós vamos criar o seu primeiro projeto.

**1:03** · Eu vou mostrar, não só criar aqui na, né, na prática, na tela, mas eu vou te mostrar o passo a passo que você deve utilizar boas práticas, como que você vai colocar projetos úteis pra sociedade aí, como que você vai criar coisas que podem resolver problemas de empresas, como que você vai criar coisas que podem resolver os seus problemas, como que você vai realmente criar coisas que são úteis, ok? E tem Mago ali falando comercial, meu Mago.

**1:26** · Eh, ou você assina o YouTube Premium ou cara, os comerciais é uma forma da gente trazer uma monetização a mais pro canal, tá? Hoje, como é uma live gratuita, tô trazendo um conteúdo grátis para você. Então, cara, só um anunciozinho ali, acho que não não tem problema, né? Já é o pagamento, vamos dizer assim, pra gente poder tá aqui num feriado fazendo um conteúdo como esse. Beleza? Mas o conteúdo de hoje vai ser insano, porque o que eu vou mostrar para vocês aqui vocês não vem nem em curso pago nenhum, tá?

**1:58** · Eh, apesar de que isso aqui é uma aula de curso pago, porque vai para dentro da nossa comunidade e vai ser, eu vou passar dicas para vocês que eu aprendi ao longo dos últimos 10 meses, cara. Então, eu falo 10 meses, mas já tem um ano, né? Já tem dois meses que eu falo 10 meses, mas já tem um ano que eu tô aí no Vibe Coding. Aprendi muita coisa, errei muito, acertei muito, tive bons resultados, tive resultados ruins e o objetivo é fazer com que você entenda e compreenda as boas práticas do Vibe Coding aqui.

**2:25** · Então, o projeto que nós vamos criar será fornecido para vocês no final, será colocado para vocês aqui como um código aberto para vocês poderem contribuir, para vocês poderem utilizar, copiar, duplicar, vender, faz o que vocês quiserem com o que vai ser criado aqui, beleza? A menos que seja uma solução \[ \_\_ \] eu falo assim: "Nossa, acho que eu vou vender isso aqui.

**2:44** · Brincadeira". Mas no final eu vou fornecer. Então, o material eh e o código será fornecido para dois públicos aqui, tá? Se você é da nossa comunidade dos magos, você tem acesso ao código que eu vou criar aqui hoje. E se você não é da comunidade dos vagos, mas vai participar até o fim, fica até o final que eu vou te mostrar como que você vai pegar acesso a esse código que nós vamos criar aqui. Então, nós vamos construir um projeto do zero, tá? Primeiro nós vamos passar pelos conceitos da construção de projeto e aí nós vamos construir esse projeto do zero.

**3:14** · Vou corrigir alguns erros que provavelmente vai ter erro aqui que a IA vai cometer.

**3:20** · Vamos subir isso pro GitHub. Vamos fornecer isso pra web para que as pessoas possam acessar no www, etc., né?

**3:27** · Ou não, pode ser uma solução local.

**3:28** · Vamos ver com base no andamento da aula aqui.

**3:32** · E aí vocês vão ter acesso a esse projeto. Qual que é o aprendizado que você pode ter certeza que você vai ter aqui no conteúdo de hoje? Aprendizado número um, você vai aprender as boas práticas do Viboding mesmo, né? Você vai aprender o jeito set de conversar com o que que você não deve fazer, os erros que eu cometi, que você não deve cometer, né? Quais são as melhores skills, o que que é uma skill, né? Quais são as melhores MCPs? E como que você constrói soluções que realmente vão resolver o problema das pessoas e não somente ser uma solução bacana para você mostrar nas redes sociais, para você mostrar pro seu tio, pro seu amigo e etc. Tá? Então vamos começar aqui.

**4:04** · Beleza? Antes de tudo, né? Você que tá aí no chat, já me conta primeiro antes da gente começar com a aula aqui. Me conta primeiro de onde você tá falando, de onde você é, né, para eu conhecer, para ver se tem alguém aqui que tava na live de ontem, se tem alguém aqui que é novo e tudo mais. Então vamos lá. Boa tarde Maria Ortiz Brasil, boa tarde Artur Paiva, boa tarde Guilherme Fernandes, boa tarde Alecão. Boa tarde Apolo. Boa tarde F Júnior. Boa tarde Cláudio Cassimiro. Tava aí ontem, Felipe Queiroz tava aí ontem também.

**4:35** · Hoje eu estou em Arraial, Tuuti SP.

**4:39** · Deixaram um grande abraço pra equipe do Rafão. Estamos junto, Felipão, acompanhando desde os primórdios aí, desde a época dos dinossauros, desde a época a gente fazia automação em máquina de datilografia.

**4:50** · Boa tarde, Vinição de Brasília, Camila Lira, Carlos Eduardo Bauer.

**4:57** · Bora que bora que hoje o conteúdo, cara, tá \[ \_\_ \] hein? Eu quero fazer uma live bem divertida também, tá? Eu não quero que o conteúdo seja somente um conteúdo bom, eu quero que ele seja excelente.

**5:09** · Então, para que ele seja excelente, além de ser algo que vocês aprendem, eu quero que a live seja divertida também, tá?

**5:15** · Então, vou contar com a interação de vocês para que a gente possa ter uma colaboração mútua aqui. Fechou? Fechou, fechou.

**5:26** · Rio de Janeiro. Bora que bora, Lecão.

**5:29** · Rio de Janeiro, 40º. Deve est 40º hoje, né? Porque aqui tá calor hoje. Você tá doido. Falou que ia chegar o frio e o frio nada, nada de vir frio aí para nós.

**5:39** · Então, bora que bora. Ó, estamos aqui com a ceninha da tela. Deixa eu ver se eu consigo voltar pro meu iPhone.

**5:45** · Ah, deu, deu, deu, deu. Aí, ó. Pronto.

**5:48** · Beleza. A aula de hoje é criando o seu primeiro projeto com stack do Vibe Coding. Cloud Codes mais GitHub mais Obsidian. Na aula de ontem, então eu te ensinei o stack para você utilizar o Vibe Coding sem limites, tá? Com as três ferramentas que eu te entreguei ontem, você pode criar o que você quiser, literalmente o que você quiser, tá? Aí vai depender da sua experiência, da sua prática, da sua criatividade e do da sua disciplina e empenho para você praticar, praticar, praticar e ficar melhor. Mas cara, você pode literalmente construir solução para qualquer problema que possa ser resolvido via computador, né, para uma tecnologia.

**6:19** · Então, problemas que podem ser resolvido via computador, via digital e tudo mais, você vai construir soluções aqui que você tenha o poder de construir qualquer tipo de solução dessa, tá? Ao final da aula de ontem, com poucos comandos do Cloud Code, a gente criou algumas coisas. Eu vou mostrar isso para vocês aqui hoje. Vocês lembram, eu dei alguns comandos para inteligência artificial para ela executar e criar algumas coisas ali.

**6:41** · Então eu pedi para ela criar uma landing page com design profissional master e dei apenas um comando. Vou mostrar para você como que ficou. Eu não mexi em mais nada, tá? Eu criei roteiro para um vídeo completo de 25 minutos em alguns minutos, tá? Foi 1 minuto, 2 minutos. ia criar, criou, eu mandei o material da aula, mandei o roteiro e ela criou um vídeo de 25 minutos, criou carrois para postar no Instagram e iniciamos um projeto de um dashboard de agente de voz para conversar com a gente, com o nosso obsidian via vozes. E aí eu vou mostrar para vocês o resultado disso.

**7:12** · Esse aqui foi o que deu um pouquinho mais de trabalho, mas nada mais do que quatro promptes a mais ali. Não foi só num tiro, mas basicamente com mais três, quatro promptes ali, eu arrumei. E o nosso agente de voz que foi começado, iniciado na aula de ontem, ficou pronto.

**7:30** · Então vamos passar rapidinho só para vocês verem o que que a gente conseguiu criar na prática mesmo ontem com aprendizado, tá? Então vamos lá. Olha aqui, criador de carrois. Criamos diversos carrosséis aqui. Eu mostrei para vocês o Grof OS, é uma extensão de cloud code que eu desenvolvi. Criou diversos carrosséis. Ele fez pesquisa na web, pesquisou ali com base no meu obsidian.

**7:52** · Ele leu meu obsidian, viu quem eu sou, qual que é o tipo de assunto que eu falo, quem é meu público alvo, eh, viu conteúdos que estão no hype ali, que podem dar bom engajamento, trouxe aqui já num painelzinho para aprovar, revisar ou rejeitar.

**8:05** · Outra coisa que ele fez foi essa landing page que eu achei maravilhosa, tá? Ele fez a landing empage pra nossa comunidade dos magos, que assim, cara, ficou muito boa mesmo, tá? Eu não dei referência nenhuma, não falei quem que era o nosso público alvo, não falei quem que era o produto completo, só falei o nome e o preço, mas eu não expliquei o que que tinha no produto, não expliquei quem que eu era, não expliquei nada.

**8:23** · Falei: "Quero que você crie uma lente de empeijo \[ \_\_ \] para esse produto". A proposta do produto é essa e o preço é esse. Que que ele fez? Ele vasculhou no meu computador inteiro. Ele leu no meu obsidian quem eu sou, que estudou para mim ali sobre mim, ficou uns 30 minutos estudando, entendeu quem eu sou, foi lá escreveu uma carta que, cara, e é exatamente o que eu escreveria numa numa sessão dessa da página. Trouxe aqui o que que tem na comunidade e acertou. Ele não inventou nada que não tem na comunidade, porque em algum aí melhorou. Pronto.

**9:03** · Eh, então simplesmente o cara buscou no Obsidan, encontrou o conteúdo que era era preciso para ele ter contexto para criar a página e usou como referência. Ó, então ele acertou em todos os entregáveis, tá?

**9:18** · A única coisa que ele colocou aqui que ainda não existe lá porque é um projeto que a gente ainda tá desenvolvendo, é o curso da trilha de vibe coding com cloud code, com cloud code. Mas ele de qualquer forma ele achou esse documento e assumiu que era uma entregável e colocou. Cara, ele simplesmente achou isso na plataforma, tá? Colocou aqui, ó, toda terças às 14 horas a gente constrói aqui. Ninguém consegue copiar. Lembra que eu falei da proposta? Ele trouxe isso aqui também, tá? Então, o design ficou impecável. A COP para mim muito boa, tá? A posição das informações muito boa.

**9:49** · Então criou uma página de vendas pro meu produto. Cara, eu tava aqui brincando com vocês, conversando, só pedir para ele, ele fez. E por último, mas não menos importante, ele criou, cara, o nosso painel do James, tá? Ele criou o James pra gente conversar com o nosso obsidian. Vou mostrar para vocês aqui.

**10:07** · Hello, how can I help you today? Antes, antes de eu testar ele, pera aí, deixa eu sair dessa página aqui do do James.

**10:13** · Deixa eu sair aqui, ó, para não ficar invadindo. Qual que era a proposta desse James, né? Vocês lembram da ideia? Eu falei assim, galera, vamos criar um painel de voz que a gente possa conversar com o nosso segundo cérebro e ele pode criar documentos, ele pode eh ler esses documentos, ele pode trabalhar nosso obsídio, ele pode trazer informações, a gente pode conversar com ele com tudo que existe dentro do nosso obsídio, ele vai trabalhar ali. E a proposta era que a gente conseguisse fazer isso na aula.

**10:38** · A gente não conseguiu concluir o projeto todo na aula em si ao vivo por conta que o Cloud Code realmente demorou ali umas duas tr horas para executar tudo. Então não dá para ficar du 3 horas na na live esperando ele concluir, mas ele já trouxe um resultado muito interessante de primeira. Eu dei uns três, quatro ajustes de direção ali que ele teve que corrigir alguns bugzinos que ficou e assim ficou o projeto, tá? Criou uma página de tutorial ensinando a configurar.

**11:05** · Inclusive, eu vou liberar esse código para quem tava na aula de ontem, para quem recebeu o material do Notion de ontem. Eu vou colocar o link do GitHub para vocês clonarem esse projeto no material de ontem. Então você que tá hoje e não veio ontem, sinto muito, ou você tem que ser da comunidade dos magos, da nossa comunidade paga, tá?

**11:24** · ou você tem que ter vindo ontem e tem que ter acesso ao material do Notion de ontem para receber esse código aqui. Se você veio hoje, você vai receber o código do que a gente vai criar hoje.

**11:34** · Mas basicamente o que que isso aqui eh ele trouxe? Ele trouxe o tutorial para você instalar o Node 20+, o PNPM, né?

**11:41** · Eh, trouxe aqui, ó, todo o tutorial para você colocar o James para rodar na sua máquina. Então, trouxe todo o tutorial, o prompt que você coloca no Eleven Labs, a tu que você vai criar no Eleven Labs, cara, criou todo o tutorial como você vai configurar o Envi local e cara fez tudo. E aí ficou aqui basicamente prontinho o James. Eu vou conversar um pouquinho com ele para vocês verem o resultado. Cara, foi muito rápido.

**12:06** · Hello, how can I help you today?

**12:08** · Oi, James, tudo bem? Cara, eu tô aqui para mostrar pra galera na live o seu funcionamento. Eh, eu quero que você acesta a pasta Ecossistema Labs e me diga aí o que que você encontra nessa pasta.

**12:22** · Oi, Rafael, deixa eu dar uma olhada na pasta Ecossistema Labs para você. Não tem nenhum botão para eu desativar o microfone, né? Então pode ser que se eu tiver falando aqui, ele vai ser interrompido. Ó lá, tu use diretor Ah, não, ele tá usando, ó, trabalhando, ó. Ó, tá vendo as ferramentas sendo executadas aqui? Buscando Glob sistema, ó. Tá trabalhando aqui, ó.

**12:54** · Aqui embaixo, ó. Sistema, ó. tá buscando as mesmas pastas mesmo do computador. Comando, lembra que eu falei para mostrar os os pensamentos dele? Tá navegando, ó. Já achou aqui, ó.

**13:06** · Ecossistema Labs.

**13:09** · Resposta pronta. Vai responder. Ó, parece que a resposta foi interrompida enquanto você tava explicando pra galera. Deixa eu consultar de novo. Tive um problema consultando o cérebro. É, talvez, talvez o ato de eu falar interrompeu ele, mas você vê que ele navegou e ele trouxe aqui, né, a resposta bonitinho. Eu já testei ele, ele tá funcionando. Então, o ato de eu estar falando aqui, ainda não tem nenhum botão de mutar, de pausar. Talvez se eu usar esse aqui do próprio navegador, ó, usando agora.

**13:40** · Ah, talvez aqui, ó, se eu não Entendido, Rafael. Faz sentido quando você fala durante a consulta, o sistema de voz interpreta como uma nova entrada e interrompe.

**13:52** · Quando quiser testar de novo pra galera, é só me chamar que eu busco a pasta eistema Lab, certinho, tá? Eh, cara, então pode fazer a busca de novo que eu vou mutar o microfone aqui.

**14:07** · Ainda tô aqui, Rafael. Quando quiser continuar, né? Enfim, ele funcionou direitinho, navegou, criou o arquivo, fez tudo, tá?

**14:16** · Só que eu não vou deixar ficar 2 minutos aqui sem a live rodando e esperar ele trazer a resposta aqui, senão vai ficar chato para vocês. Mas funcionou. E o propósito era só mostrar para vocês alguma das coisas que você pode criar ali com segundo cérebro, com stake.

**14:30** · Então, no nesse projeto a gente usou o Cloud Code para programar e o cloud Code ele é o motor da IA, ou seja, você tem uma IA ali para você conversar com ela em tempo real de voz. que não usa a PK, não usa créditos da sua Open, não usa crédito do seu do seu cloud, Antropic e etc. Ele usa diretamente o seu plano do cloud code, tá? E aí eleven labs, beleza? Não é um projeto tão útil assim, mas é só para mostrar para vocês. E e ele ele sai um pouco do que eu falo sobre criar boas soluções.

**15:01** · Ele não tá dentro da categoria boas soluções porque é uma solução que não resolve um problema eh real, vamos dizer assim, na minha visão, né? pelo menos não resolve nenhum problema meu. Eu não usaria esse James, né? E ele é legal para você gravar um conteúdo de marketing, para você mostrar no Instagram pô, olha o que que eu fiz e tals, mas na prática mesmo ninguém usa isso, né? E é mais fácil usar o cloud code. O Cloud Code pode fazer a mesma coisa que ele que ele faria ali naquele painel. Você só tá colocando um painel de voz pro cloud code, talvez para algumas pessoas seria interessante, mas enfim, só para mostrar para vocês o que que dá para criar, né?

**15:33** · Então você vê que a bolinha ali tava reagindo à voz, né? aqueles negocinho ali, tem muita coisa para melhorar, mas foi feito ali ao vivo com poucos comandos, eh, enquanto a gente trocava ideia. Beleza? Então, na aula de hoje eu vou mostrar para vocês, na prática como vai bicodar como um verdadeiro mago e criar coisas verdadeiramente incríveis com cloud code, tá? Então, isso aqui vai ser a base inicial para você aprender a construir soluções, tá?

**15:58** · Não só construir soluções, monetizar essas soluções e resolver problema de outras pessoas e ser pago para isso, né? Afinal, você tá aqui para poder realmente ser monetizado. Você não quer usar IA somente para se divertir. Afinal, tem outras formas melhor para se divertir.

**16:16** · Você vai para uma fazenda, vai pescar um peixe, vai dar um rolé, vai viajar, vai pra praia, né? Então, IA, ela é divertida, é, mas é melhor a gente utilizar ela para fazer dinheiro. Então, vamos começar aqui, cara, já de cara, já de cara mesmo, com alguns erros que se você cometer no mundo das inteligências artificiais, do Vibe Coding, pode tirar seu tempo, seu dinheiro. Por que dinheiro? Porque você vai gastar token e não vai ter bons resultados.

**16:41** · Então, já quero de cara te passar aqui algum algumas direções de dicas e truques do que que você nunca deve fazer no vibe coding. Número um, evite prompt de um tiro só, ou seja, faça isso e isso assado assim e tal e pronto. E joga lá na E. Cria uma landing page bonitona, feita assim, assim, assado e tals, tá?

**17:01** · Ah, Rafa, mas você mesmo disse que você fez ontem a página com um comando só.

**17:06** · Você mesmo disse que você fez eh isso ali com poucos comandos. E aí eu vou te explicar uma grande diferença aqui. A diferença é que eu utilizei um único comando porque antes eu configurei skill, eu configurei o ambiente, eu criei todo, tem todo o mecanismo, vamos dizer assim, por trás, todas as ferramentas por trás trabalhando a meu favor. Então eu já tinha meu obsidian alimentado, o meu obsídia já tinha tudo sobre a minha empresa, né? O meu obsían já tinha tudo sobre o produto, eu tinha as skills para criar o design, eu tinha as skills para criar a COP.

**17:34** · Então, no meu cloud já tem tudo isso turbinando para que ele fique bonitão. Então, eh, eu dei um promp de um tiro só, mas foi um prompt que já direcionou o cloud sobre como que ele utilizar os recursos que ele já tinha, né? Número dois, eh, outro erro que as pessoas cometem muito é não ler o que que a IA tá dizendo, tá?

**17:54** · Então, às vezes a IA ela vai te dizer coisa ali no chat e ela vai falar: "Ó, ontem aconteceu isso, né? Ó, eu vou executar isso assim, assim, assado e tals. E se você lia ver que, pô, não era isso que eu pedi, então tá errado.

**18:08** · Então, se você tivesse lido, você ia corrigir e ia falar: "Ó, cara, bom, o que pelo que você me explicou, não é isso que eu queria. Você tá falando besteira aí. Eu queria assim, sem assar." Então, se você ler, você consegue corrigir. Mas muit das vezes a IA já te disse o que ela ia fazer. Aí ela te entrega um resultado ruim e você bota culpa na IA. Só que a culpa é sua porque você não leu o que que ela trouxe no chat para você. Ou seja, você não leu o que que a IA trouxe no chat, consequentemente ela fez cagada e não te trouxe um bom resultado, tá? Número três, nunca devolva eh nunca desenvolva nada com pressa, tá?

**18:41** · Então você desenvolver qualquer tipo de recurso, ferramenta, solução compressa, sem querer, né, consequentemente sem querer ler aí, ah, ficando mandando só um prompt e quer ficar pronto rápido, cara, você realmente vai ter um resultado ruim e vai acabar tendo o efeito inverso, porque você faz com pressa, porque você quer uma parada pronta rápido e você vai acabar tendo uma coisa cheia de book e vai gastar muito mais tempo. Então, evite desenvolver com pressa, tá?

**19:05** · Gaste muito mais tempo escrevendo o prompt, né, explicando para o que que você quer fazer, especificando o que que é um bom, um bom resultado, tudo mais, porque aí sim ela vai te entregar algo muito melhor e aí sim vai economizar tempo.

**19:19** · Então é contrainttuitivo, né? Porque quanto mais tempo você gasta explicando para o que você quer, menos tempo você vai gastar no seu projeto, porque quanto mais bem especificado, maior a chance dela fazer algo realmente fiel ao que você procura, né?

**19:33** · Número quatro, não documentar o que está sendo feito. Isso é um grande erro, tá?

**19:37** · Muitas pessoas perdem o benefício da do próprio aprendizado, autoaprendizado da inteligência artificial. Então, às vezes, você criou algo, você fez algo que eh acertou muito, né? Então, você fez algo ali que teve muito um bom resultado, teve um bom eh um bom retorno e você aprendeu com aquilo ali. Só que ao invés de você anotar ou você documentar isso, você simplesmente deixa passar e guarda na sua memória. Só que a sua memória é limitada. e você consequentemente vai esquecer esseado.

**20:05** · Então vamos supor que você usou um prompt, por exemplo, como que eu eu desenvolvi meu método de prompts para ter resultados muito melhores com menos prompt e tudo mais, porque eu documentei. Então eu testava um prompt, testava outro, testava outro e eu via que um prompt específico, prompt a era melhor do que o B. Então documentava o promptim assim assado é muito melhor. E pedia pra inteligência artificial armazenar isso no obsidian. Então tudo isso começou a virar memória e aprendizado para inteligência artificial.

**20:30** · E ao longo de, pô, são 12 meses fazendo VB coding, ao longo desses 12 meses, um ano já praticando, são muitas documentações que vão virando aprendizado para inteligência artificial, fazer trabalhos cada vez melhores. Então, quanto mais você utiliza o Cloud Code, mais você vai aprender e a sua IA também.

**20:46** · Consequentemente, se você usa a intenção de direcionar IA para guardar esse aprendizado, você tem uma IA muito melhor todos os dias, tá? Eh, outro outro quesito aqui que é fundamental também é criar novas features e implementações sem verificar se já existe alguma base, tá? Então, cara, muit das vezes você tá criando um software, você tá criando um sazinho ali para você ou ou ou um software mesmo, alguma coisa, um CRMzinho e aí você vai criando novas features. Você cria primeiro Camban, depois você vai criar uma agenda, depois vai criar um sistema, tal, vai criar, né, as tabelas.

**21:17** · E aí, às vezes você vai criar uma coisa nova que pode reaproveitar algo que já existe. E ao invés de você, pô, parar e pensar e falar assim: "Pô, reaproveita isso aqui que já existe para pegar como base, às vezes um design, né? Às vezes uma estrutura, às vezes uma arquitetura, às vezes um banco de às vezes uma tabela do banco de dados. Ao invés de você reaproveitar o que já existe e pedir pra inteligência artificial economizar tempo com aquilo, você simplesmente pede: "Cria agora uma nova fase", né?

**21:42** · Então, você tem uma tela X, você quer criar a tela Y. Às vezes a tela Y pode pegar 50% ali do do processo dela reaproveitando da tela X. E é só você falar: "Cara, na tela X já tem tal, você consegue reaproveitar isso?" E aí a reaproveita, ela economiza tempo, token e mantém um padrão no seu sistema. Então, muita gente comete erro, eu já cometi muito esse erro, de criar novas coisas sem pensar no que já existe, evitando até criar coisas duplicadas e evitando o retrabalho, né? Outro ponto, cara, isso aqui é crucial, irmão. Isso aqui é crucial, de verdade, tá?

**22:14** · Muita gente faz muitas tarefas com o mesmo projeto ao mesmo tempo. Então, às vezes você vai abrir um CRM, ó, você vai criar um CRM e você quer criar a tela de login, aí você quer criar o CRM, você quer criar o design do CRM, aí você quer criar o agente de A que vai ler o CRM, tudo ao mesmo tempo.

**22:37** · Então você tá trabalhando com uma atividade de setor de autenticação, segurança e e login, né, experiência do usuário ali. outro, você tá trabalhando com uma questão de usabilidade de interface, que é o CRM, e você tá trabalhando com a questão de motor de inteligência artificial com LLM. São três tarefas distintas. A chance de você travar num bug lá na tela de login e ter que deixar de lado a parte da IA e ter que deixar de lado a parte de design é grande. E aí você vai fazendo várias tarefas do mesmo sistema ao mesmo tempo.

**23:05** · Chega um momento que começa a dar bug em todas, você fica e sobrecarregado, né, lotado de coisa na sua na sua mente ali, na sua eh cabeça e consequentemente o resultado é muito ruim com isso, né? Então evita fazer várias coisas do mesmo projeto ao mesmo tempo, tá? e até mesmo várias coisas em vários projetos ao mesmo tempo. Ontem eu fiz em vários projetos ao mesmo tempo que foram tarefas que eu tô acostumado a fazer várias vezes, que eu já repeti 200 vezes, né? E porque era demonstração aqui, não, eu não ia utilizar isso ali para nada em específico, apesar de ter gostado muito da página, né?

**23:37** · Eh, enfim, esse aqui são alguns erros que eu recomendo que você evite. Beleza?

**23:51** · Agora vamos paraas boas práticas. A gente falou o que não fazer. Agora vamos falar sobre o que fazer, tá? Número um, ao contrário de não documentar, sempre criar doutrinas com base em grandes acertos, tá? O que que é doutrina?

**24:09** · documento de doutrina é um documento que vai doutrinar a sua inteligência artificial, ou seja, vai treinar ela para sempre trabalhar com um mentalidade específica. Então, doutrina, ele cria a mentalidade. Então, vamos supor que você criou uma mentalidade ali, você entendeu que se você criar sempre, por exemplo, a tela de login antes de criar o sistema, você consegue eh fazer com que as regras de negócio, com que as conexões entre a os pontos fiquem muito melhor, certo? Então, você sabe que isso é sempre melhor.

**24:42** · Você vai criar a tela de login primeiro para depois você criar o sistema. Isso é uma doutrina que você pode colocar para sempre que for criar um software do zero, crie primeiro a tela de login para depois criar um sistema. É uma doutrina.

**24:54** · Então, ao longo do tempo, você vai aprendendo, você vai adquirindo certas ventalidades. Documente, isso crie documentos com essa doutrina. Não é você que vai escrever o documento, explica para Iá e pede para ela criar esses documentos, tá? Eh, criar uma hierarquia de desenvolvimento.

**25:10** · Exatamente. Uma hierarquia ali, tipo, né? A hierarquia está dentro de doutrina, mas não é somente isso da hierarquia, né? É você realmente ter uma uma mentalidade que a sua inteligência artificial vai seguir. Beleza?

**25:24** · Segundo ponto, documente no seu segundo cérebro tudo aquilo que você acredita como trabalho bem-sucedido. Como eu disse, né? Ao contrário de não documentar, é documentar. Então, cara, acertou alguma coisa? Documenta.

**25:35** · Terceiro, crie de forma gradativa, tá?

**25:37** · Não sai criando um monte de coisa ao mesmo tempo, não. Usa o efeito bola de neve ao seu favor. Às vezes você quer pressa, você quer criar algo rápido, você quer algo pronto para ontem, né, pô, a galera que codava na mão demorava anos às vezes para para ter um software no ar. Hoje a galera quer ter um sistema super complexo, pronto em 2 horas, em 3 horas, né? Então, tenha paciência e crie de forma gradativa. Você vai criar coisas muito maravilhosas, sim, você pode criar coisas muito complexas e grandes, porém vai criando de forma gradativa.

**26:07** · Usa o efeito bola de neve, é de contexto a seu favor. O que significa isso, cara? Quanto mais você cria, quanto mais o seu projeto vai evoluindo e mais ele vai crescendo, mais contexto a inteligência artificial já tem sobre o seu próprio projeto para ela poder utilizar como referência. Então, vamos supor, ela criou uma tela nova, ela criou uma nova página para você. Ali já é um contexto para ela pegar como referência para uma próxima página.

**26:34** · Então, uma coisa que para mim, cara, foi assim lindo, né? Eu acertei o o a forma de criar agentes de A em código, né? Então, por exemplo, eu criei primeiro um agente de A, gerador de promptes. Então, primeiro eu fui focar em aprender como que eu criava o agente de A com código lá atrás, né? Então, como que eu colocava IA para trabalhar no back end, como que eu interagia com front end, como que as mensagens apareceriam no chat, isso era complexo para mim, né? pô, fazer a mensagem aparecer no chat e tals.

**27:04** · Eu primeiro aprendi essa base, então falei: "Pô, então beleza, tô aprendendo aqui a criar o agente de A." Aprendi como que ele faz para imprimir as mensagens no chat, como que ele faz para eh responder, tudo mais. Então eu aprendia isso e depois eu ia para uma outra tarefa já sabendo disso e aí eu criava uma um novo um novo jeito de fazer a gente melhorado com base nesse, ia melhorando o meu agente de A, ia melhorando os recursos com base nisso, tá bom?

**27:32** · Então isso vai virando bola de neve e aí chega um momento que você simplesmente chega para e fala assim: "Conecta isso com isso, com isso, com isso, com isso, com isso, com isso, com isso, com isso e forma isso." Pum, ela cria uma parada surreal ali, tá? Eh, número quatro, sempre use skills para tarefas mais complexas, tá? Então, sempre que você for fazer uma tarefa mais complexa, cara, tem aí seu leque de skills, tem as suas ferramentas, suas skills prontas para você utilizar, tá?

**27:59** · Eh, porque elas vão te ajudar a produzir resultados muito melhores, beleza? Por quê? Porque às vezes você quer executar, criar uma landing page e, pô, é uma tarefa simples, mas aí depende, né?

**28:12** · Vamos supor que se você tem ali uma landing page que você quer criar e ela vai ser a landing page que você vai rodar muito tráigo para ela. Você vai colocar muito anúncio enviando para essa landing page. Landing page é uma coisa simples, é, mas ela vai receber muito dinheiro de anúncio, vai receber muito tráfego. Então ela se torna simples agora? Não, porque agora ela tem que converter muito, ela tem que gerar muito lucro, ela tem que trazer muita retenção, tem que converter muito lead.

**28:39** · Então, uma coisa que era simples, ela se torna complexa. Então, se você criar uma IA ou uma página de vendas com IA de qualquer jeito, querendo fazer um, ter um resultado mais rápido, você pode acabar jogando dinheiro fora, tá? Tá? Então, utilizar skill vai garantir com que você tenha mais habilidade da inteligência artificial para criar aquilo. Você pode ter um trabalhinho para criar as skills.

**29:02** · Você mesmo pode criar suas skills. Você pode ter um trabalhinho para procurar as skills para aquilo, montar o seu stack de skills. Porém, quando você for criar algo, vai ficar um resultado muito melhor. Então, principalmente em tarefas mais complexas, cara, sempre tem a skill para você utilizar. Que que são skills?

**29:21** · Skills são documentos que ensinam a sua inteligência artificial a trabalhar do jeito certo em determinadas tarefas.

**29:27** · Então você tem uma tarefa específica de design, né? Crie skills de design ou baixa skill de design. Eu já mostrei para vocês ontem aqui, né? Essa esse site aqui onde a gente tem diversas skills, né? A gente tem aqui skill de frontend design, code review, né?

**29:44** · Revisor de código, um desenvolvedor front end, eh um senior front end. Então aqui, ó, esses azulzinhos são agents, esses papelzinho aqui são skills, né?

**29:55** · Então, cada um é uma coisa. Então, aqui você tem já diversas skills que você pode baixar. Ensinei ontem vocês a utilizar o comando para baixar, né? Pega aqui o front and design, copia, cola no terminal, você baixa ali. Então, se você não acompanhou a aula de ontem, tá? A aula de ontem vai ficar na nossa comunidade, tá? Aí hoje é até meia-noite aí, até o fim do dia aí para você poder assistir, beleza? Então corre para você poder assistir a aula de ontem, não agora, né? Vai depois lá assistir para você aprender tudo. OK.

**30:24** · Clipe de tubo e deve ter traduzido esse clipe de Ah, tá. Piper clip.

**30:39** · Entendi. O meu os me o meu chat aqui, o YouTube ele fica traduzindo igual você mandou Piper Clip, chegou para mim aqui, ó, clipe de tubo. Piper Clip, eu não sei, nunca vi. Você deve ser uma ferramenta aí, né, de skills que você tá falando, não conheço, tá? Então aqui estão alguns erros e acertos com base na minha experiência. Tem mais para eu passar para vocês, mas isso aqui são algumas eh alguns erros e acertos. Beleza?

**31:09** · Agora vamos lá, cara. Nós vamos criar coisas aqui, tá? Antes da gente criar, preciso passar para vocês mais dois conceitos muito importantes, beleza? Eu sei que tem muita gente que acha chato, não, Rafa, vai ficar muito em conceito, teoria, mas é é necessário para vocês criarem a filosofia, a mentalidade correta para programar do jeito certo, porque se eu quiser fazer uma live de entretenimento fera, eu vou sair criando um monte de coisa doida aqui, ninguém vai entender nada e você sai daqui só com a diversão, mas você não sai daqui com o conhecimento. Então essa teoria traz o conhecimento para você, beleza? Então vamos lá.

**31:40** · Qual que é a técnica para você ter resultados muito melhores com Vibe Coding? Tá? Então, primeiro de tudo, tá?

**31:49** · Antes de você se preocupar em escrever prompts que já vão prever tudo que vai ser feito no projeto, porque tem muito cara que ensina você a escrever um prompt muito bom, tá? Eu tenho uma técnica que eu para mim funciona muito melhor do que escrever um prompt bom.

**32:04** · Vou te mostrar agora, tá? Então, o que que muitas pessoas fazem? Elas vão ali no no terminal, no cloud code, na na IA que elas vão programar e elas gastam um tempo danado escrevendo um promp realmente cheio de técnicas, né, cheio de de hackzinhos. Eu também gosto dos hackezinhos, ela fica muito no promp é que a inteligência e ela foca em fazer e a acertar o que ele entendeu de primeira. Então, ah, eu quero que você faça isso, isso, e isso, aí especifica, faça tal, isso aqui, conecta com tal, tals. Beleza, excelente.

**32:31** · Mas e se eu te disser que tem uma forma muito mais eficiente de você escrever paraa inteligência artificial e garantir que ela execute o trabalho fiel ao que você pediu? Porque um problema que a I tem muito é justamente isso. Você pensa numa maçã e ela cria uma manga. Você pensa num miojo e ela cria um arroz com feijão.

**32:56** · Então assim, a inteligência artificial ela tenta ser o mais, vamos dizer assim, rápida possível para executar o que ela tem que executar. Ela é preguiçosa, vamos dizer assim. Ela ela tenta ir pelo caminho mais rápido, tá?

**33:13** · Então, se você não coloca travas, impecílios nesse nessa atuação dela, ela sempre vai procurar o caminho mais rápido, encurtando certas eh decisões que poderiam ser forçadas por você se você desse o prompt correto.

**33:29** · Então, vamos supor, você quer criar um painel de prospecção de clientes, né, automático ali você vai ter um uma um agente de a de prospecção de clientes, você vai ter um agente de a que vai ficar buscando na internet potenciais clientes para a sua empresa, né? Então você tem ali esse painel, você pode chegar para IA e escrever um super prompt. Ó, você vai construir agora um painel de de prospecção de cliente assim assim assado, tá?

**33:55** · Esse painel vai ter isso, vai usar sa, vai fazer isso, arquitetura essa, esse banco de dados e tal e tal e tal, tal, tal, tal. Pronto, execute. Enfim, você escreve um prompt \[ \_\_ \] Você especificou tudo, você falou: "Você vai usar isso com isso, vai usar essa e a, vai linkar essa tabela nessa, a experiência vai ser assim". Você realmente escreveu um prompt de nível Oscar, né?

**34:20** · Ótimo. A inteligência, quando você envia esse prompt, a intelig, por mais que o prompt seja muito bom, você tá jogando uma loteria. A inteligência artificial, ela pode acertar ou não o que você fez.

**34:32** · Por quê? Porque a parte bom que você manda um prompt direto para inteligência artificial, sem essa primeira técnica aqui, que é pedir para ela interpretar o que você mandou, o que que você tá correndo? Você tá correndo um risco da sua inteligência artificial começar a executar alguma coisa sem ter entendido direito o que você pediu para ela fazer.

**34:54** · Então, deixa eu te fazer, deixa eu te dar um exemplo seguinte. Vamos pegar aqui alguém do chat aqui, ó, o Neriton Dias. Vamos supor que eu chego pro Neriton e falo assim: "Ô, Neriton, cara, é o seguinte, ó. Eh, hoje nós vamos ter uma festa aqui em casa, tá? E hoje vai ser a festa da manga." Beleza, cara?

**35:13** · Presta bastante atenção.

**35:15** · Ali no quintal do vizinho tem um pé de manga muito top, tá? Eu quero que você pegue as melhores mangas que tem naquele pé lá, tá? Não pega todas para ele não desconfiar, porque a gente vai fazer, a gente tá sem dinheiro para comprar a manga aqui. Nós vamos lá roubar a manga do vizinho. Então você vai lá pegar as melhor manga possível, só que você não pode pegar todas para ele desconfiar.

**35:31** · Pega só as melhores mangas, tá? Depois que você pegar as melhores mangas no vizinho, na verdade antes, Niton, você vai passar no supermercado, pegar uma sacola, vai comprar um pão lá, mas vai pegar um monte de sacola que você vai pegar essa sacola para você colocar a manga dentro, tá? Você vai colocar a manga dentro dessa sacola. Então depois você vai lá no vizinho e vai colocar a manga. E o prompt é assim, tá? Tem muita gente que escreve promptim. Vai para um lado aí. Não, não. Em vez de de apagar, escrever de novo, fala: "Não, não, perdão, você corrige no próprio pronto, né?" Então é assim mesmo. Então você vai lá, vai pegar a manga. Depois que você pegar essa manga, você vai fazer o seguinte.

**36:02** · Lá na esquina tem o seu Zé, ele tem um facão, tá? E ele tem uma máquina top para descascar a manga muito rápido. Você vai pedir para ele, você vai pagar cinco conto para ele, você vai descascar essas mangas. Nós vamos descascar essas mangas tudo, tá? Então você vai descascar a manga e já vai trazer no outro, nas outras sacolas, você vai colocar as mangas prontinha.

**36:18** · Beleza? Chegando aqui, você traz, bota na geladeira que eu vou estar na rua. Quando eu chegar, eu mesmo vou fazer o suco, vou fazer os doces de manga, vou fazer tudo com a manga aqui. Beleza, Niton? Pode ir lá fazer. O Niton vai lá.

**36:30** · Na hora que o Niton vai lá, ele vai no pé de manga e ele pega as mangas que ele achou melhor. Ele pega as mangas que ele achou melhor. Vai no supermercado e pega a quantidade de sacola que ele achou que tinha que pegar. Vai lá no no seu Zé e corta a manga de um jeito que ele achou que tinha que chegar. Na hora que ele chega, né, eu falo, falo assim: "Nossa, Niton, \[ \_\_ \] merda, cara".

**36:49** · Cara, olha essas mangas que você pegou, cara. Tudo verde, Ningon. Olha aqui com bicho a a manga aqui, Ningon. Olha, você descascou a manga, você raspou a carne da manga toda, você tirou a carne da manga toda, as sacolas furadas. Que isso, Neriton? Não, olha aqui, tem que voltar lá para fazer que acontece, né?

**37:10** · Isso acontece muito quando você manda a inteligência artificial criar coisa para você. Você dá um comando para ela e você quer que ela seja, tenha bola de cristal para adivinhar exatamente como que você quer. Por quê? Por exemplo, no caso do Niton aqui, cara, o que que é uma boa manga para mim? O que que é uma boa manga pro Niton, né? Eu não especifiquei o que que é uma boa manga. Eu falei para ele pegar a melhor manga. O que que qual que é a quantidade de sacola? Que tipo de sacola que ele tinha que pegar, como que ele tinha que cortar a manga? Não falei como que ele tinha que cortar.

**37:34** · Falei que ele tinha que cortar a manga. Então, a culpa é minha ou do Niton? A culpa é minha. Por quê? Porque eu não falei pro Neriton com especificidade o que ele tinha que fazer.

**37:44** · toda especificidade. E digo mais, eu posso até não ter falado, mas eu não perguntei pro Neriton se ele entendeu o que eu falei. Isso acontece muito na inteligência artificial. Você dá um comando para ela e aí o prompt pode ser \[ \_\_ \] pode ser muito bom mesmo, só que você não pede pra inteligência artificial te dizer o que interpretou.

**38:03** · Então vai ficar na sorte, vai ficar na loteria o que ela interpretou ou não. E cara, muit das vezes quando você pedir para ela falar assim, ó, me diga o que que você interpretou, você vai ver que ela interpretou algo errado, que se você tivesse mandado seria ainda pior. Por quê? Quando você pede para ir a interpretar alguma coisa, ela gasta todo o esforço dela. Ela não vai gastar token pesquisando, ela não vai gastar token planejando, ela não vai gastar tokenando decisão, ela só vai gastar token para interpretar. Só isso.

**38:31** · Então, ela vai usar todo o esforço computacional dela para interpretar o que você pediu. Então, quando você pede para ela toda a ideia, fala assim: "Me diga o que você interpretou do que eu acabei de te pedir", ela vai se esforçar nisso e você vai ver que às vezes a interpretação dela tá errada, mesmo ela colocando todo o esforço somente para interpretar.

**38:54** · Agora imagina se você tivesse mandado o prompt de um tiro só sem mesmo perguntar o que ela interpretou. O que que ia acontecer? O trabalho é ficar merda. E é isso que acontece com você quando você vai criar suas coisas. Você pede para ela trazer um um arroz com feijão, ela traz um miojo para você, né? Então isso é uma prática que você tem que tomar muito cuidado. Então a primeira técnica que eu utilizo da inteligência artificial.

**39:16** · Escreve o prompete que você quiser. Cara, não precisa ser promete profissional. Não se preocupe com promete profissional. Não precisa se preocupe se vai ter as melhores técnicas de promet. Explica a sua ideia com o máximo de detalhes possível que você puder. De qualquer jeito, cara. Você pode ser analfabeto, pode ser o que for.

**39:30** · Somente explica a sua ideia com o máximo de detalhes possível que for. Pode corrigir sua ideia no meio do caminho, em vez de apagar, pode fazer tudo vacaiado, mas não esquece de um comando no final do prompt. Antes de avançar, me diga o que você interpretou dessa ideia, porque quando você fizer isso, vai acontecer várias coisas. Número um, a inteligência artificial ela usa todo o poder computacional dela para uma coisa só, interpretar sua ideia, tá? junto com interpretar sua ideia.

**39:57** · Aí vem a segunda coisa, ela vai se esforçar para escrever a melhor descrição, a melhor especificação da sua ideia possível. Ou seja, ela vai especificar o que que ela entendeu da sua ideia da melhor forma possível. Então ela vai trazer, eu entendi isso com isso, com isso, com isso, com isso, com isso, com isso. Ela vai ser muito prestativa em explicar a sua ideia e às vezes ela vai até explicar a sua ideia melhor do que você mesmo imaginou a ideia, tá?

**40:29** · Esse é o primeiro passo. Então, a própria explicação da IA sobre o que ela interpretou da ideia já é também o prompt que você estava buscando. Então, você não precisa escrever bons promptes, você não precisa ser um mestre de prompt, não precisa escrever o promp com as melhores técnicas, você precisa de duas coisas, trazer o máximo de detalhes possível da sua ideia. Não se preocupa com a forma que você tá falando, tá falando com português bonito, tá falando com português feio, só explica a sua ideia. Pode terro de português, pode ter vírgula fora do lugar e no final você coloca: "Antes de avançar, me diga o que você interpretou da sua ideia".

**41:02** · Então essa é a primeira dica, tá? Isso aqui, igual o Alex falou, já vale ouro, tá?

**41:07** · Beleza? Na hora que ela explicar a ideia dela, você tem aí vai ter um papel que vai ser dinâmico com base na resposta dela. Então, com base na resposta da inteligência artificial, os próximos passos eles podem variar um pouco, tá?

**41:21** · Então, a inteligência artificial às vezes ela vai explicar a ideia e vai fazer algumas perguntas. Por exemplo, a sua ideia é esse, esse isso, mas eu não entendi isso aqui. Isso aqui você quis dizer o quê? Então, próximo passo é responder as perguntas dela. Então, responda a pergunta dela, mas nunca deixa aí, responda as perguntas da inteligência artificial, mas nunca deixa a inteligência artificial avançar com criação de plano ou com a execução do plano sem antes você dar essa autorização. Primeiro você está brifando a ideia. Que que é brifar a ideia?

**41:52** · Colocar na mesa ali todas as informações, é organizar as informações, é planejar tudo primeiro, você e ela, tá? E aí são três fases. Primeiro é o briefing, depois é o planejamento, depois a execução, tá? Então briefing é isso que a gente tá fazendo, ó.

**42:05** · Briefing, primeiro briefar, depois planejar, depois executar, tá? Então essa primeira tarefa que nós temos fazendo aqui, te pedi para ela explicar a ideia, é o briefing. Beleza? Aí só depois ela vai planejar. Mas calma, não vai pro planejamento ainda não. Depois que ela explicou sua ideia, você responderu as perguntas dela, que pode ser dinâmica, ela pode fazer pergunta ou não, ela pode entender sua eh ideia de primeira, você vai pro segundo passo. O segundo passo é você explicar agora o que que seria um resultado bem sucedido essa tarefa.

**42:37** · Então vamos lá. Você explicou a a tarefa para inteligência artificial. Quero criar isso, isso, isso, assim, se assado, coisa de especificação. Tal, me diga o que que você interpretou de ideia. Explicou, tá? OK. Agora você vai falar assim, ó. Agora, eh, nós vamos avançar para o plano. Mas antes de criar o plano, eu quero que você entenda completamente e que você leve isso como filosofia de vida. O que que é o resultado de sucesso dessa tarefa?

**43:03** · Você vai explicar com o máximo de detalhes possível. Você vai fazer aí a visualizar, vislumbrar o que que realmente é o resultado bem-sucedido daquela tarifa. O que que seria isso? Aí eu vou dar o exemplo da manga lá.

**43:17** · O que que eu faria agora com o caso do Nériton? Eu eu pedi pro Niton explicar o que que ele entendeu da ideia. O Neriton me explicou, eu corrigi tudo que o Neriton falou: "Beleza, os erros que ele cometeu eu reexpliquei. Ningiton foi lá, fez e agora o Neriton volta e eu vou explicar para ele falar assim: "Neriton, antes o Niton vou falar assim: Neriton, ó, o que que é um resultado bem sucedido da sua tarefa?" Cara, você vai trazer as mangas com o máximo de carne possível.

**43:43** · Carne, quando eu falo carne, é é a fruta da manga ali, eu vou chamar de carne da manga, tá? É com o máximo de de de massa da manga possível, tá? Eh, as mangas elas tm que est sem bicho nenhum, tá?

**43:55** · Tem que tá cheirosa, deliciosa. Não quero manga com amassado de mão, quero que elas estejam intactas ali, tá? Então vocês trazem elas intactas. Tá dando até água na boca, agora manga.

**44:05** · Cara, eu não quero manga lascada com pedaço de carne tirado. Eu quero as mangas mais perfeita que você imaginar, tudo separadinha em sacola. Eu quero as mangas mais verdes de uma sacola, manga mais madura em outra. E o resultado bem-sucedido é o seguinte, você vai chegar aqui, vai ter manga verde na sacola de manga verde, manga madura na sacola de manga madura, não tem bicho nenhum, elas estão perfeitas, não tem marca de mão e tá tudo bem organizadinho. Isso é um critério de sucesso.

**44:30** · Se você chegar aqui, se você tiver no meio do caminho ver que não tá assim, pode ter certeza, você pode voltar, tá? É a mesma coisa que você vai fazer com a inteligência artificial. Você vai explicar para ela o que que é um resultado de sucesso naquela tarefa.

**44:48** · Ô, e ah, nós vamos criar essa página. E o resultado de sucesso essa tarefa é o seguinte: a gente rola pela página, tem nenhum travamento, a gente não encontra nenhuma inconsistência visual, não tem nenhuma imagem em cima de texto, não tem nenhum texto em cima da imagem. A sensação visual é agradável. O texto ele realmente é convincente. A gente lê aquele texto, a gente não sente preguiça de ler. Cara, todo o tráfego que é enviado nessa página, a pessoa, a página é carregada rápido, tá?

**45:16** · A pessoa chega na página, ela vê o conteúdo mais rápido possível, ela sabe, ela tem clareza de todas as informações, ela não fica confusa com o conteúdo da página, ela saber exatamente o que pensar, ela pensa exatamente o que ela tem que pensar, ela clica no botão para comprar, não tem dificuldade nenhuma e tu tá? Então tudo que você for criar, você vai fazer isso no Rafa, mas aí você tá gastando um tiro de canhão para matar o mosquito, não é, meu mago?

**45:43** · Aí é outra parada que você tem que entender que vai por mim, gastar esse tempo todo para iniciar uma tarefa vai te trazer, por incrível que pareça, muito mais velocidade do que você imagina. Porque muitas pessoas quando vão tentar fazer uma parada muito rápido, elas acabam criando uma parada cheia de bug, cheia de trava, cheia de inconsistência e acabam tendo que refazer o trabalho. Tenho retrabalho, tem que refazer, fica uma merda, né?

**46:16** · Então acaba criando algo que, pô, tem que corrigir. Aí você gasta 10 minutos no prompt e 3 horas para corrigir, 4 horas para corrigir, ou às vezes tem que jogar o projeto fora, né? Então essa é a dica. Beleza? Depois disso, a inteligência artificial, ela vai te fazer perguntas. Responda essas perguntas da forma correta, tá?

**46:33** · Eh, e aí na hora que ela terminar ali todo esse processo, você vai pedir para ela explicar como ela faria, então, para, eh, executar tudo que você pediu com critério de sucesso para atingir o máximo do resultado, eh, a satisfação máxima do resultado desejado.

**46:52** · Pediu para ela explicar, essa explicação já é o plano, tá? Então, em vez de você pedir agora, cria o plano, ela vai explicar, ela vai já trazer ali o plano, tá? Depois disso, você vai acionar uma skill de execução. Eu gosto de executar tarefas com skills, ou seja, ao invés de eu falar faça isso, agora pode fazer, eu simplesmente chamo uma skill que é especialista em executar esse tipo de tarefa longa, tá?

**47:16** · E aí a skill já entende que ela tem um plano para executar, ela vai acionar vários terminais e tal e vai executar e começa a executar o projeto, tá? Então nós vamos fazer isso aqui na prática, beleza? Nós vamos colocar todas essas técnicas aqui que eu te ensinei em prática, beleza? E aí pra gente criar uma solução, a gente precisa primeiro entender que tipo de solução que a gente vai criar, tá? Evite, evite criar coisas e evite criar soluções que ninguém vai usar, tá?

**47:43** · Evite criar soluções que você vai mostrar somente pra sua mãe, pro seu pai ou pro seu tio ali que vai achar bonitinho e não vai comprar, né? Evite criar soluções que realmente não vão resolver o problema de ninguém. Você tem que criar coisa, cara, que pode trazer dinheiro para uma empresa, pode melhorar a produtividade de alguém que realmente vai ser útil. Por quê? Porque senão você desanima, porque senão você gasta dinheiro, porque senão você perde tempo, tá? E tem outros, igual falei, tem outros hobbies muito mais divertidos do que ficar criando coisa com inteligência artificial que não eh que não gere resultado nenhum.

**48:20** · Então vamos lá. Primeiro, pensa no problema que você quer resolver.

**48:24** · Muitas pessoas começam pensando na solução, ou seja, você abre o cloud coach e fala assim: "O que que eu vou criar hoje?"

**48:33** · E aí você já abre lá e fala assim: "Pô, hum, que que eu vou criar? Já sei, vou criar um app fitness de cálculo de caloria, né? Nós já sei, vou criar um app para organizar minhas finanças, que é o que todo mundo faz, né? Um appar finanças.

**48:51** · Nó, já sei, vou criar um CRM que esse aí também, né? Eh, então você entra na frente do computador e fala assim: "Já sei que eu vou criar". Aí você vai, bota ali a a a mão na massa para começar a criar alguma coisa sem você saber onde você quer chegar, né? Então você não sabe para onde você quer ir, você simplesmente começa a criar e você cria o quê? Não sei, tô criando. Não faz sentido isso, tá? Então começa pelo problema, tá? E pensa qual problema você quer resolver com IA, tá?

**49:18** · Escolheu um problema, avalia o impacto, vê se realmente vale a pena você resolver esse problema, avalia o impacto disso aí, tá?

**49:27** · Então isso realmente faz uma diferença na vida das pessoas? Elas realmente pagariam por essa solução? Isso melhoraria a minha vida ou a vida de alguém? Se tiver não para alguma dessas respostas ou para várias dessas respostas, pula fora que você vai perder tempo, tá? Terceira pergunta: qual seria o critério de sucesso dessa tarefa, tá?

**49:48** · O que que seria realmente um resultado bem sucedido dessa tarefa? Então, por exemplo, tô criando ali um tudo issist, né? Eh, um exemplo ali, que é tudo isso, pô, o problema que eu resolvo é que as pessoas têm dificuldade para gerenciar suas tarefas, né? Tem muita coisa para fazer e eu quero resolver esse problema, tá? Mas isso realmente faz diferença na vida das pessoas? Pô, pode fazer. Se as pessoas anotarem bem os problemas ali, né, elas podem realmente fazer. Mas elas vão ter disciplina para anotar as tarefas, pô, não sei. Isso já é um problema. A disciplina delas já é uma coisa que elas têm que resolver, beleza?

**50:19** · Mas as pessoas às vezes não tm. É uma ferramenta que muitas empresas já têm, pô, tem para caramba, né? Ferramenta de tudo isso, isso aí, até o meu voto já criou uma dessa com o celular dele. Eh, então elas pagariam por essa tradução?

**50:33** · Provavelmente não, tá? Melhora a minha vida? Pode ser que melhore. Mas será que um Excel, um Trelor, um Clickup, um Notion, o Obsidian, não melhoraria a minha vida mais do que e isso aí? Não seria mais fácil já usar uma ferramenta gratuita que já existe. Então, tô dando exemplo do Neriton aqui, mas, né? É, é um exercício para você entender, cara.

**50:52** · Realmente evite criar coisas que as pessoas que já existe, cara. Evite criar coisas que já existe. A não ser que você vai criar uma coisa melhorada, tá? Igual eu falei, eu falei na aula de ontem, você só vai criar coisa que existe com quando essa coisa responder duas perguntas. Número um, isso vai me fazer economizar dinheiro? Ou seja, as soluções que existem são caras o suficiente para valer a pena eu criar a minha do zero?

**51:14** · Se sim, sim, pode criar o que já existe.

**51:16** · Número dois, eu tô criando algo diferente nisso que já existe. Eu tô inovando e fazendo isso de uma forma melhor, que resolve o problema de uma forma mais rápida ou mais barata? Se sim, sim, você pode criar o que já existe. Agora, estou criando algo que já existe, só para falar que eu tenho algo que já existe, que é igual que tal coisa, cara, pula fora, tá?

**51:39** · E aí, beleza? definiu o problema, avali o impacto, definiu o critério de sucesso. Agora faça uma engenharia reversa de como que você resolveria o problema. Isso aqui vai te trazer insumo para você resolver o problema ali, eh, de forma muito fácil, né? Então, você fazer engenharia reversa já vai te trazer insumo para você saber como que você vai executar a tarefa, tá bom?

**52:01** · Agora nós vamos fazer esse exercício aqui pra gente criar isso na prática, tá? Então, primeiro de tudo, cara, eu trouxe zerado aqui, as ideias vão fluir na minha mente agora. Eu vou fazer esse exato exercício. Agora nós vamos usar o inverso. Eu vou começar listando o problema, tá? Depois eu vou utilizar minhas técnicas de briefing, planejar e executar, evitando cometer esses erros e acertos com o conteúdo da aula passada.

**52:29** · Então, eu vou conectar tudo agora na prática. Eu vou usar as ferramentas ensinadas na aula de ontem com os conhecimentos e direções passadas na aula de hoje, na prática aqui, tá?

**52:39** · Então, comece pelo problema. Qual problema você quer resolver com inteligência artificial? E aí agora eu vou falar um monte de problema que vem na minha mente. Eu vou listar aqui. É esse exercício que você faz, tá? Listi vários problemas que vem na sua mente, tá? Então, vou colocar aqui, ó, problemas aleatórios tanto de empresas quanto problemas de da sociedade que existe aí no momento, tá? Então vamos colocar aqui, ó, eh, tráfego pago tá muito caro, já é um problema que tá que tá nítido aqui, tá? Tráfego pago tá muito caro, OK? Eh, vender hoje tá muito mais difícil.

**53:15** · Precisamos atingir muito mais vezes a mesma pessoa para vender algo. Então, vou listar problemas, não quer dizer que eu vou resolver todos eles. Eu vou escolher um para resolver. Tá. Ó, deixa eu colocar aqui um problemas. Tráfego pago. Vender hoje tá muito difícil. Precisamos atingir muito mais vezes a mesma pessoa para vender algo.

**53:39** · Outro problema aqui que me vê, ah, eu vou colocar problemas aleatórios que vem da minha vida aqui, que eu vou percebendo, tá? Eh, hoje em dia todo mundo fala o que quer na internet, eh, e não existe punição para isso, o que acaba fazendo com que muitos sejam manipulados por fake news ou conteúdos de informação inversa.

**54:09** · O que a informação inversa é quando a informação ela passa a informação com significado inverso do que realmente é. Por exemplo, a pessoa usa, ela meio que distorce algo, né? Algo significa X, só que ela explica como ela usa toda a lógica para explicar que significa Y para usar justamente o argumento eh que seria contra a ao seu favor para poder inverter a situação, né? Então isso aqui é um problema que eu vejo muito, inclusive eu criei o de Cerna já que resolve esse problema, né? Por isso que eu lembrei disso aqui.

**54:39** · Eh, tráfego pago tá muito caro, vend tá muito mais difícil. Precisamos atingir muito mais vezes a mesma pessoa para vender algo.

**54:45** · Eh, que mais?

**54:47** · Eh, inteligência e a hoje em dia é uma bomba de informação e não conseguimos saber o que é útil ou que não é, criando confusão mental e paralisia por análise excessiva. Ou seja, a gente não sabe eh o que que é o que que é bom, o que que não é, o que que a gente vai para cima, o que que a gente não vai, né? Então isso aqui é um outro problema que existe.

**55:27** · Que mais?

**55:31** · Hã, as pessoas hoje em dia estão muito estressadas e, eh, comentando muita merda no post dos outros, ao invés de viver a própria vida, criando eh discórdia e ódio entre os outros. Isso aqui pode virar solução, Rafa? Que coisa aleatória. Calma que isso aqui vai virar solução.

**56:09** · Eu vou mostrar que tudo isso aqui tem soluções que você pode criar e monetizar, inclusive, tá? Até mesmo comentário eh negativo pode ser monetizado. Vou te mostrar aqui que pode, tá? Tô pensando em problemas aqui. Beleza? As pessoas estão muito estressad muita merda no postá criando discord e ódio entre os outros. Trafic tá muito caro. Vendá muito difícil. Hoje em dia tá todo mundo fala que quer na internet.

**56:31** · Não existe punição para isso. Que mais?

**56:33** · Que mais? Que mais? Hã?

**56:38** · Entender hier gerarquia de manda aí, manda aí, manda aí no no TDH, né? TDH é um assunto em alta falta de foco. Eh, as pessoas hoje têm muita dificuldade, dificuldade em focar em uma coisa só, né? Hum. Eu vou escolher um desses aqui que eu já tô, já tô, já tô com um favorito aqui, tá? Eu não conseguindo saber o que é útil, o que não é. confusão mental e paralisia para análise excessiva, tals.

**57:07** · Eh, estão muito estressado, comentando muita merda no post dos outros tal, criando Discord, ódio. Os outros tem muita dificuldade em focar uma coisa só.

**57:23** · Eh, acho que já tá bom, tá? Eu já gostei de duas aqui, tá? Eu já gostei de dois problemas que a gente pode resolver. Eu gostei desse, hoje, hoje em dia todo mundo fala o que quer, é, mas eu gostei muito desse aqui também, que eu acho que faz sentido pro nosso tema de hoje. E hoje em dia é uma bomba de informação e não conseguimos saber o que é útil, o que não é, criando confusãoentão e e paralisia por análise excessiva, tá?

**57:47** · Então, a gente tem muita informação sobre inteligência artificial, muita novidade, a gente não consegue acompanhar, a gente não sabe o que que realmente é útil, o que que não é poderíamos criar uma solução para isso, tá? Então, eu gostei dessa solução porque é algo que pode resolver, acho que o problema de todo mundo aqui, resolve o meu, resolve o seu. Eh, inclusive o Alex deu uma boa lembrança aí, ó. Se você não curtiu o vídeo, não deu like ainda, já curte o vídeo, se inscreve no canal, tá?

**58:18** · Estamos fazendo live aí direto aqui no nosso canal para você não perder nenhum conteúdo, porque todo final da da live a gente tá liberando o material e liberando o código do que a gente cria aqui, beleza? Então, IA hoje em dia é uma bamba de informação, gostei desse, tá? Tráfego pago tá muito caro. Beleza, como que eu resolver esse problema? Não tenho nenhuma ideia aqui agora. para vender hoje tá muito mais difícil muitas vezes para vender algo. Eh, também ah, já tem o Tomic que ajuda a resolver isso aqui. Não faz sentido, tá? Então não vou resolver esses dois aqui hoje.

**58:48** · Todo mundo fala que a internet não existe punição, tal, tal, tal. Não tem. Acho que é uma coisa de muito longo prazo, né? Eh, as pessoas hoje estão muito estressad comentando muita merda. Eu falei que tem como resolver, tem como resolver, tá? Você pode criar uma inteligência artificial que, por exemplo, fica elencando os principais comentários negativos das pessoas nos seus posts, tá? Uma ferramenta que vai fazer o seguinte, você é um influenciador, você vai colocar essa IA plugada no seu Instagram, isso é uma ideia que eu tive agora, tá?

**59:18** · A inteligência artificial vai ficar lendo os comentários que você recebe, tá? e vai ficar analisando padrões comportamentais da sua audiência junto com padrões comportamentais da da que a própria neurociência estuda e tudo mais para entender o que isso indica. por exemplo, ó, você tá recebendo muito comentário, tal, isso significa que a sua audiência em específico, ela é uma audiência muito carente emocionalmente que e você costuma trair essa pessoa por conta do teor conteúdo.

**59:47** · Então, por exemplo, ela analisa os comentários, analisa o conteúdo, traça padrões e fala: "Ó, você cria um conteúdo muito assim, por isso você atrai muitas pessoas emocionalmente dependentes, que consequentemente querem sua atenção nos comentários, ficam comentando besteira por conta disso. E você tem duas coisas que você pode fazer. Você pode começar a criar um conteúdo mais assim ou você pode começar a usar isso a seu fador e vender produtos assim para essas próprias pessoas que estão comentando.

**1:00:16** · Ou seja, uma IA que te ajuda a tomar decisão com base em comentários negativos. Ela vai analisar padrão de comportamento do consumidor, vai analisar os seus vídeos, vai traçar padrões e vai dizer o que que você pode fazer. Então é um oráculo de Instagram, né? Você cria lá um oráculo de Instagram que avalia esses comentários negativo e transforma isso em renda ou em insite para você melhorar o seu conteúdo, né?

**1:00:38** · Olha aí que legal. É uma solução para um problema, tá? Eu digo porque é um problema que eu enfrento muito, tá? Eu não sei por, mas direto aparece uma galera do Mimimi nos meus dos meus posts. Eu queria ter uma uma IA que que fizesse isso, me trouxesse esse insite.

**1:00:53** · Vou deixar até essa ideia aqui, beleza?

**1:00:55** · Vou deixar até essa ideia aqui anotada, mas eu não vou focar nela hoje porque eu acredito que seja uma solução mais trabalhosa, né?

**1:01:05** · Eh, as pessoas hoje já tem muita dificuldade em focar uma coisa só, cara, já tem muito muito curso para TDAH aí que pode ajudar a resolver isso, né?

**1:01:13** · Beleza?

**1:01:15** · Próxima parte, tá? Então, ó, nós vamos criar uma solução para isso aqui, beleza? avalia o impacto. Agora vamos problema, vamos só criar solução. Solução para isso, solução, tá? E hoje em dia é uma bomba de informação e não conseguimos saber o que é útil, o que não é, criando confusão aumentando paralis por análise excessiva. Vamos criar uma IA, que monitora os as principais fontes de novidades da IA.

**1:01:46** · e a eh e elenca a relevância, impacto e eh utilidade dessas novidades para cada tipo de pessoa. a pessoa preenche o perfil perfil dela em um lugar, o que ela faz, o que ela está aprend uma ideia melhor.

**1:02:18** · Vai usar o obsidian, tá? vai usar o obsidian para isso. A pessoa preenche um em o perfil dela em um lugar, o que ela faz, o que ela está aprendendo no momento, o foco de vida dela, tudo isso em notas do obsidian.

**1:02:36** · A e usa o obsidian para aprender sobre a pessoa e em um painel elenca as novidades do momento que realmente são úteis para ela, categorizando e justificando o porquê de cada uma. Exemplo, isso aqui já vai virar até um pront para, né?

**1:03:03** · exemplo, eh, ela traz uma novidade da Antropic sobre Cloud Maned agents. explica o que ele faz, sua utilidade, qual a compatibilidade e utilidade com a fase atual da pessoa, com a fase atual da pessoa. Utilidade disso para a vida dela dá uma nota de zer a 10, do quão vale a pena focar e um veredito final. sobre aquela novidade.

**1:03:53** · Então, olha aqui, já criei uma solução para um problema que existe e tá aqui uma coisa que a gente pode até monetizar e hoje em dia é uma bomba de informação e não conseguimos saber o que é útil, o que não é crian confusão mental é para dizer para nós excessivo. Perguntando para você aqui, você utilizaria uma solução dessa? Digita um no chat se sim ou dois se não. Tá? Vamos ver se isso vou vou abrir uma enquete aqui, ó. Vamos abrir uma enquete. Pera aí. Iniciar uma enquete.

**1:04:22** · Você usaria essa solução?

**1:04:28** · Vou colocar aqui, ó, iniciar a enquete, tá?

**1:04:32** · Então aqui já temos a solução. Beleza? Segundo ponto, eu vou avaliar se isso realmente gera impacto na vida das pessoas. Eu já tô fazendo essa enquete aqui, ó. Você pode abrir o enquete. Então, já tô fazendo uma enquete aqui, ó. Votem aqui no chat, por favor. Acabei de soltar a enquete aqui. Beleza. Só tem três votos. Pode voltar. Não é possível que só tem robô aqui na live. Volta aí, galera. Volta aí.

**1:05:02** · Seis votos. Só tem 70 pessoas. Só seis votos. Ou a galera tá muito atrasada na live, ou a galera botou o robô para gravar a live e não tá e não tá prestando atenção no conteúdo.

**1:05:16** · Volta aí. Você usaria essa solução, uma IA, para te ajudar a definir e escolher o que que vale a pena você consumir ou não sobre inteligência artificial?

**1:05:30** · Ó, 75%.

**1:05:32** · Acho que pela amostra aqui a galera tá preguiçosa, então não vou esperar todo mundo responder. Eh, pela amostra aqui, 67% já tem muita, muito mais volta aí, ó, cinco em não e 10 em sim, né? já tem uma proporção bem maior aí em sim.

**1:05:48** · Beleza? Então, acredito que seja uma solução relevante, né? E aí, beleza?

**1:05:54** · Ainda ainda tem uns diferenciais que a gente pode trazer sobre produto. Vou mostrar aqui, ó. Tá? Então, avalia o impacto. Isso realmente faz diferença na vida das pessoas? Faz sim.

**1:06:05** · Faz diferença.

**1:06:08** · Faz diferença sim, porque filtra. porque eh mantém a pessoa sempre atualizada, filtrando o que realmente é útil para ela. Eh, e já traz direcionamento de como ela aproveitar essa novidade da melhor melhor forma possível.

**1:06:45** · Excelente, tá? Eh, elas pagariam por essa solução?

**1:06:52** · As pessoas talvez não pagariam por isso, mas as empresas de IA ou eh provavelmente sim. Então, por exemplo, eu acho que as pessoas não pagariam por isso, a não ser que seja um valor muito barato, tá? Então eu talvez não pagaria por isso, porque eu precisaria testar para ver se isso ali realmente é algo bacana. Mas o que que eu vejo aqui como uma possibilidade de monetização?

**1:07:24** · Anúncio e pagar para remover anúncio.

**1:07:26** · Então, por exemplo, a gente pode fazer um app de Não vou fazer aqui um app de celular porque app de celular dá trabalho demais para fazer em live aqui, tá? Por causa das ferramentas que a gente tem utilizar, mas talvez elas pagariam para remover anúncios, tá? Ou eu poderia monetizar através do próprio anúncio, né? Então eu coloco anúncios de inteligência artificial lá dentro, tá?

**1:07:46** · Empresas de a eu foco em entregar esse conteúdo de graça na internet, as pessoas usam e eu monetizo ou através de anúncios ou através de parceria com empresas de inteligência artificial que querem divulgar os seus produtos lá dentro, né?

**1:08:00** · Então, novos software, novos sistemas que são lançados, eles podem divulgar os seus produtos lá, mas as empresas já provavelmente eh pagariam por uma atenção ali. Poderíamos monetizar com anúncios, poderíamos vender algo para essa audiência. Então, esse aqui seria um produto onde talvez eu monetize de outra forma, tá? Mas é um produto que dá para ganhar dinheiro. Então você consegue monetizar, consegue monetizar com isso sim. Tá beleza?

**1:08:31** · Eh, qual seria o isso? Melhora minha vida?

**1:08:39** · Melhora minha vida. Qual seria o critério de sucesso dessa tarefa? O critério de sucesso dessa tarefa é a pessoa, ela utiliza o app, começa a reduzir seu consumo de IA desenfreado, diminui sua ansiedade por estar com medo. de perder as tendências. De perder as tendências.

**1:09:20** · sabe sempre o que está sendo lançado e se sente tranquila porque confia na ferramenta e que ela trará no momento certo as novidades que são realmente úteis para ela e ela consegue ter muito mais produtividade. otimizar muito mais seu aprendizado no mundo das e as e acaba tendo mais qualidade emocional no trabalho com a e a por outro lado, por outro lado, o critério de sucesso para a empresa são

**1:10:17** · feedbacks positivos publicados no aplicativo. Alto nível de indicação para amigos.

**1:10:30** · Tráfego cresce muito rápido e a solução atrai atenção de empresas de tecnologia que querem posicionar o seu produto nessa plataforma, tá? Então, olha aqui, já estamos, olha como que a solução tá tomando forma, tá?

**1:10:58** · Um simples problema já tá virando um promp. Isso aqui vira promp, tá? Um simples problema já tá virando todo esse prompt aqui, tá? Vamos pro próximo. Faça uma engenharia reversa do problema, tá?

**1:11:11** · Então aqui eu vou mostrar como que a inteligência artificial ela trabalharia. É a uma e a de pesquisa buscaria nos principais portais que costumam estar na vanguarda na vanguarda da IA e na publicação de news leder cases de sucesso, tendências Eh, protocolos de mercado, eh protocolos de mercado, uma I pesquisaria eh, como é que chama? Avaliar.

**1:12:09** · Não, não é avaliar. avaliaria, não, né? Tipo assim, eu quero que ela eh categorizaria, avaliaria, categorizaria todos todas essas novidades. adicionaria em um banco de dados com base na data de lançamento, pico de relevância, eh pico de relevância, traçaria as soluções com base no perfil do usuário.

**1:13:01** · usuário e direcionaria direcionaria as melhores novidades para ele em um feed onde ele pode salvar, favoritar, onde ele pode favoritar a novidade e obter ter tutoriais de uso casos. Aqui tem a monetização, hein?

**1:13:36** · Aqui vem uma ideia de monetização, hein?

**1:13:38** · Que a Gora acabou de ver uma ideia. Pô, você pode até não pagar para ficar vendo as novidades, mas você pagaria para, por exemplo, chegou uma novidade lá do cloud code e aí foi elencado que isso ali é útil para você. Se você tá no plano free, você tem acesso às novidades, mas se você tá no plano pago, é mostrado para você também como utilizar essa ferramenta, quais são os principais casos de uso da comunidade dessa ferramenta e como que você pode aplicar isso no seu negócio na prática. Já a IA já geraria ele um um PDF, um tutorial completo, um material completo para você utilizar isso ali.

**1:14:08** · Aí eu duvido você não pagaria uns R 19,90, R$ 29,90, R$9,90 por mês para ter acesso às melhores soluções filtradas e já receber ainda um como usar, quais são os casos de sucesso com isso ali, como que você poderia aplicar isso na sua realidade, hein?

**1:14:26** · isso ali e obter tutoriais de uso, casos de uso, casos de sucesso e o que a comunidade está falando sobre essa solução. Tá aqui, cara. Tá aqui a ideia completa, tá? Aqui já virou um prompt. Então, começo pelo problema, avalio o impacto, qual seria o critério de sucesso, faço engenharia revesso do problema. E aqui ainda tem um extra, né? Como transformamos isso em dinheiro? Tem várias possibilidades.

**1:15:05** · Anúncios e modelo premium. Que que é fremium?

**1:15:10** · Uso free para receber as novidades, mas pago para receber o material completo das novidades favoritadas. Então, a gente tem ali o modelo premium, tá? Anúncios e patrocínios de empresas de IA que pagam para se posicionar nesse app. Isso ali acabaria virando uma rede social, né? Uma mini rede social. No Rafa. A gente consegue criar isso durante essa aula aqui.

**1:15:48** · Conseguimos criar um MVP disso, tá?

**1:15:51** · Conseguimos criar um MVP disso. Não vai ficar um modelo \[ \_\_ \] estilo startup pra gente lançar, mas já dá para criar uma solução disso.

**1:16:01** · Então, beleza, vamos pegar aqui. Que que eu vou fazer, ó? Vou copiar isso aqui. E agora nós vamos pra prática. Agora eu vou abrir o meu terminal, que foi o que eu te ensinei a usar ontem, tá?

**1:16:19** · Ó, vou colocar ele aqui bem posicionadinho na minha tela.

**1:16:25** · Tá? Se você não sabe abrir esse terminal, se você não sabe utilizar esse terminal, na aula de ontem eu ensinei tudo sobre isso, os comandos que você pode utilizar no terminal, como abrir isso aqui, como criar uma pasta, tudo belezura, tá? E nós vamos iniciar esse projeto aqui agora utilizando todas as boas práticas. Primeiro, eu vou até sentar aqui agora, que agora vai ser uma parte mais prática. Deixa eu sentar aqui um pouco. Pera aí.

**1:16:59** · Beleza.

**1:17:00** · Já peguei uma cadeira, ó. CD menos. OK. Aqui eu coloco criar uma pasta MKIR.

**1:17:14** · Eh, vou criar uma pasta. Como que vai chamar esse projeto?

**1:17:18** · Eh, já sei. Antes disso, eu vou usar o cloud Code. Vou abrir o cloud AI no navegador mesmo para me ajudar com o nome. Estou criando essa solução. Ah, pera aí aqui. Vamos pegar aqui, ó. essa solução. Eh, me ajude com um nome para essa solução.

**1:18:05** · Inspire-se em nome de empresas que são considerados nomes geniais. Primeiro, pesquise sobre como escolher com os nomes nos melhores locais para isso aí. Tá vendo, cara?

**1:18:29** · Tudo é no capricho. Até para escolher o nome a gente coloca um capricho, tá?

**1:18:34** · Então assim, cada solução que a gente vai criando, a gente vai fazendo no capricho. Então tô escolhendo o nome, vamos fazer no capricho. Tô já expliquei toda a ideia para inteligência artificial. Agora vamos colocar aqui tudo isso aqui eh caprichado. Beleza?

**1:18:50** · Ó, tenho o material suficiente. Curto stripe notion figo nome preciso ser phonological loop memória. Tá briefing name tal.

**1:19:01** · Farol minha favorita.

**1:19:05** · Peneira, faros e lumen. Lumen já existe muito. Norte, vigia, Tino. T discernimento, pô. Tino. Ei, Tino é um nome que, pô, fica bacana, né? Tino, crio. Filtro fino, pneu seletiva. Crivo, pô. Crivo. Ei. Crivo. Eai. É, é um nome bacana, né, pô? Crio é um nome tipo assim diferentão. Gostei de crio. Eh, peneira, votem aí. Farol. Não gostei de farol, não gostei de pô peneira. E gostei desse faros aqui, ó. Faros ai tivo.

**1:19:51** · Eu gostei desse crivo, tá? Eu vou de crio. Eu vou de crio. Vou confiar na minha intuição aqui. Vou de crio. Beleza. Então vai chamar crivo. Crio é gíria para cigarro. Não, mas você tá isso, esse esse essa gíria aí não chegou na minha região não. Deixa eu colocar aqui. Crio é gíria para cigarro.

**1:20:21** · Vamos ver.

**1:20:24** · Boa pergunta. Vou verificar. Deixa afirmar. Vamos ver. É, ninguém conhece essa. Confirmar. Obrigado. Cri registado no Brasil, especialmente no sul. Porto Alegre.

**1:20:36** · Passar pela seleção.

**1:20:38** · Farol. Tá per limpo. Vino aí vai falar que tino é júria para cerveja daqui a pouco. Então vamos dei. Pô, tino é Tino é bacana também. Tino. Colocar gir cigarro aqui no negócio é \[ \_\_ \] né? nome Tino. E aí eu vou explicar o significado aqui dessa solução aí, ó. Limpo tertino é positivo puro.

**1:21:20** · Beleza?

**1:21:22** · OK. Vamos criar algo na prática. Ótimo. Então agora eu vou copiar todo o conteúdo para ir até um contexto, né, do como que eu respondi essas perguntas. E agora sim eu posso abrir meu terminal.

**1:21:35** · Então MK, vou colocar aqui, ó, tino AI, tá? Tino AI e CD Tino AI. Pronto. MK de ir para criar a pasta. CD Tino AI para ir pra pasta. E agora cloud para eu entrar na pasta. Dou enter e estou dentro da pasta com cloud code, tá? E aí eu sereno o aplicativo invasor aqui que eu tô com dificuldade para baixar, ó, para remover. Ele entra no meio. OK.

**1:22:04** · Ótimo. Então aqui nós já temos o tino AI. Excelente. Excelente. Tá. Agora para começar esse projeto, eu vou fazer o seguinte, tá? Eu vou colar aqui. Deixa eu ver. 26 lines. É isso. Vou colar isso aqui. Antes eu vou colocar assim, ó. Quero criar esse.

**1:22:28** · Vou colocar. Ah, na verdade, eu tenho uma skill para isso. Eu vou usar a minha skill ideia to execution, tá? Ideia to execution. Eu criei uma skill para interpretar melhor as minhas ideias, tá, galera? Quem quiser acesso também na comunidade dos magos, eu libero para você essas skill, esse pacotão de skills que eu tenho. Eu tenho várias, tá? Eu tenho o Epic Executor, não tem muita skill boa. Essa ideia to execution, ela interpreta melhor a ideia, ela dá uma aflorada melhor na ideia, tá?

**1:22:53** · Eh, antes de avançar, me diga o que interpretou dessa ideia, qual seria sua estratégia de execução para construir isso?

**1:23:10** · E qual seria uma boa ideia de regras de negócio, telas, fatures para atender os critérios de sucesso.

**1:23:30** · Verdade. Aqui, ó.

**1:23:37** · É, vai.

**1:23:39** · Mandei. Tá. Então agora eu fiz o primeiro passo do nosso prompt, que é explicar a ideia paraa inteligência artificial e pedir para ela, antes de avançar, me dizer o que que ela interpretou dessa ideia. Tino é límpino é positivo puro. Farol acho é ótimo. Só crio é uma marca de papel para fumo. Ah, boto fe.

**1:24:11** · Farol achei. Ó, mas farol achei um nome muito eh, como é que eu posso dizer? Muito, sei lá, acho que a probabilidade já ter algum algum aplicativo chamado Farol. Farol, farol app, ó, farol. Farol, aqui, ó. Transforme, acompanhamento e resultado. E foi feito por IA, inclusive, ó. Feito por IA, ó. Isso aqui, ó. Ia pura. Não só existe como existe um feito por Iá completo.

**1:24:47** · Aqui essa landing page aqui foi criada no Lovable ainda, ó. Eu conheço 2024 e Soluções digitais aí, ó. PR Soluções Digitais criou um aplicativo Farol App.

**1:25:12** · Ó, problema real, saturação informacional em IA, fomo paralis para análise, consumos enfriados sem aplicação prática a dor emocional, ansiedade, tanto quanto operacional. Então, presta bastante atenção na forma com que a inteligência artificial ela se esforça para explicar a ideia e especificar os pontos da ideia, como que isso se torna, acaba se tornando o prompt que você pode utilizar a seu favor. Olha aqui. Então, vamos lá.

**1:25:45** · Problema real. Exatamente. Tá. Solução Tino, curador pessoal que aprende quem você é, lendo o seu VTE, monitora fonte de vanguardar, pontua cada novidade, zerar 10 para você com justificativa. Aprofunda o que você favorita.

**1:26:00** · Tutoriais, casos, comunidade. Valor para o usuário. Troca scroll ansioso por feed confiável e minimalista. Justifica porque importa ou não para ele, citando o seu contexto. Transforma novidade em próxima ação quando vale a pena. Escopo in MVP. Ingestão do V obsidian, perfil vivo, monitoramento de 20, 30 fontes de A, rank personalizado.

**1:26:21** · Aí trouxe aqui feed diário, digeste semanal por e-mail, telemetria das métricas, scope out, não, agora chatb genérico, editor de obsidian, eh, geração de conteúdo autoral, app mobile nativo, tá, beleza? Critério de sucesso pessoa retenção D7 D30 queda no tempo gastar solto centag favoritos efetivamente explorados NPS TAM. Beleza. K Factor 1.1, tráfego orgânico crescente, embaldo de empresa já querendo posicionar, feedback, clube qualificado, premiums, mais mais nativos. Ok, ok, ok. Marcados, mais chipos.

**1:27:04** · Beleza. Estratégia de execução. Muito bom.

**1:27:09** · Prova a tese do rank personalizado, tá?

**1:27:12** · Trouxe aqui a stack versão gator tal fases, regras de negócio, telas, features, perfil de verdade de fresc maxia ranking público é indiscordável são sempre marcados.

**1:27:28** · On boarding, ó. Beleza, ele captou bem a ideia, porém eu não quero fazer uma solução de web aqui, onde a gente vai ter que utilizar VERCEL, vai ter que utilizar uma uma solução, vamos dizer assim, complexa, tá? Eh, eu vou mudar um pouco a rota aqui. Vou mudar um pouco a rota aqui. Deixa eu abrir meu chatt, tá? Eu vou mudar um pouco a rota aqui.

**1:28:01** · Eu, invés de eh cobrar por anúncio e tals e focar em tráfego alto, só para essa aula que eu tô fazendo uma aula agora, eu quero criar essa solução para que o motor de IA e o motor de pesquisa, toda a infraestrutura de IA vai rodar no cloud code em background. Eu tô gostando muito de criar soluções assim.

**1:28:20** · Então nós não vamos utilizar a estrutura web, tipo VERCEL, essas coisas. nós vamos criar toda a solução para que ela rode em local, já pensando em que isso seja um um projeto clonável, com tutorial e tudo mais para as pessoas poderem clonar e usar nas suas máquinas. E a gente eh vai fornecer esse código pra galera da nossa comunidade para esse projeto, tá? Então, qual que qual que é o objetivo de arquitetura aqui? Isso tem que rodar 100% no cloud code da pessoa.

**1:28:48** · A pessoa vai clonar o GitHub, vai colocar isso do computador e ela vai ter ali as skills, vai ter os agents, vai ter o painel, o dashboard visual completo dessa, dessa interface que traz ali os melhores portais e tudo mais, eh, do momento específico para ele no computador dele, tá? E aí ele vai criando o próprio banco de dados dele ali com base no momento em que ele entra. Por quê?

**1:29:16** · Não tem necessidade da gente acumular vários dados do banco de dados de coisas que já não são novidade mais. Ele vai ter ali uma solução personalizada que vai rodar no local dele e tudo mais, beleza? Com o próprio cloud code, não vai precisar ficar pagando assinatura de Vercel, de nada, enfim, roda tudo ali no computador. Pode ser?

**1:29:38** · Coloca ele para trabalhar gerando somente HTML, que aí é só clicar e executar já no navegador.

**1:29:44** · Boa, boa.

**1:29:47** · É, coloca aí para gerando só HTML que é só trabalhe gerando somente HTML para que eu apenas clico e ver se executa no navegador.

**1:30:06** · Acrescentei isso aqui no prompt que é para fazer aquilo de ontem, né?

**1:30:11** · Tipo, ele vai me perguntando as coisas pelo navegador e eu vou respondendo ele pelo navegador, tipo clicando, né?

**1:30:21** · Então, beleza.

**1:30:26** · Eu mudei um pouco a rota por não quer dizer que isso é a melhor solução, tá?

**1:30:29** · Mas eu gosto de criar soluções locais porque ela aproveita o próprio cloud code. Tipo assim, a gente não precisa ficar conectando API, a gente não precisa ficar conectando end points, a gente não precisa ficar conectando nada, a gente já conecta, a gente já usa o próprio cloud code como o motor de inteligência artificial que a gente quer utilizar, tá?

**1:30:49** · Choreographing.

**1:30:54** · Agora o bichinho vai trabalhando, tá?

**1:30:56** · Agora deixa ele trabalhar ali. Enquanto isso, vocês quiserem mandando dúvidas aqui no chat. Tinai, versão estratégica forte e clara. Tri triagem inteligente de novidades otimizadas. Ó, inteligente. Muito bom. Muito bom. Triagem inteligente de novidades otimizadas.

**1:31:20** · Tinoyai.

**1:31:22** · Muito bom. Newton. Newton Malton. Você que inventou isso aí ou jogou na IA aí, ó. Tá vendo qual que é a parada boa de construir as paradas em comunidade?

**1:31:37** · Galera vai contribuindo com as ideias que vai fazendo umas paradas interessante, vai trazendo umas ideias bacana aqui. Inclusive você que tá aqui, ó, não deixou seu like, não se inscreveu no canal ainda, já deixa o like, se inscreve no canal. Hoje é feriado e nós estamos aqui, ó, com um conteúdo desse que você só vê e olhe lá em conteúdos pagos, em comunidades pagas, tá?

**1:32:02** · Ó, pivô cham pivô captado e faz muito sentido pro contexto da aula. Vou refletir a nova arquitetura em um segundo, mas primeiro entrega o que você pediu, um HTML standalone que você clica e vê o tino funcional navegador. Beleza?

**1:32:18** · CL Cor de forma elegante as skills substituir serverless functions o file system local ah importante e o obsidian V é uma pasta local da pessoa. Ele deve ter essa conexão fácil e um local para selecionar qual é o VT que ele vai usar como a base. O banco de dados do front end é também o próprio obsidian, uma pasta específica.

**1:33:03** · Específica.

**1:33:07** · que uma pasta específico que armazena as novidades.

**1:33:16** · Tudo categorizado.

**1:33:19** · O front end lê os arquivos dessa pasta para organizar essas novidades. Ó, agora vai dando uma visualizada aqui sobre como que eu estou executando a tarefa para vocês entenderem o princípio da criação, tá? É o mais importante aqui, como que eu estou executando é mais importante do o que que eu estou fazendo, o que que eu estou executando.

**1:33:52** · Tá bom? Criando deixa o bord de mocado agora sociedade fonte. E já começou executando, né? Já começou executando sem eu pedir. Vamos ver que que ele que que ele já tá fazendo. Enquanto isso, vamos dar uma exploradinha aqui para ver se a gente acha alguma coisa interessante de novidade. Ó, esse web fed aqui é novo. Webad está no cav. Ó, achei um bom MCP, hein, Ax? Tá, ó, já achei uma boa novidade para nós aqui, hein.

**1:34:49** · Vamos baixar esse MCP aqui.

**1:34:53** · Sucessful installed.

**1:34:57** · Vamos abrir um chatzinho aqui, ó, para testar. Na verdade aqui, ó. MCP Cloui plugin plugin plugin blin.

**1:35:21** · Cadê como usar o MCP do web?

**1:35:36** · Porque eu tô olhando os MCP que possem podem ser úteis úteis para essa tarefa aqui, ó. Se web fétil pode ser interessante para buscar as novidades, né?

**1:35:48** · Aí, ó, tá vendo? Você pode utilizar paraa sua solução o site do AI Templates para você buscar coisas que podem te ajudar. Por exemplo, eu achei esse web chat aqui, vou até traduzir para você, ó. Não que eu não saiba inglês, tá? Mas para você mesmo. Busca na web.

**1:36:04** · Funcionalidade, busca de conteúdo web e extração de dados. Acesso a APS externas, coleta de conteúdo, web e integração de fontes de dados externas. Aí, ó. Interessante. Então, esse MCP pode ajudar a gente a rodar melhor o essa parada, tá?

**1:36:30** · GitHub Integration Browser US MCP.

**1:36:36** · Ou qual que é diferença entre esse e esse?

**1:36:45** · Nossa, esse aqui, ó. Memory integration. Olha esse memória persistente e gerenciamento de contexto para sessões de cloud code. Armazene e rechame, né? Chame novamente informações entre conversas e projetos. Gostei desse MCP aqui, ó, que eu vou trazer também para pro meu cloud code. Vou turbinar mais meu cloud code aqui, ó. Trazer mais um MCP. mais poderoso que aparece também.

**1:37:30** · Ah, aqui, ó. Quanto preferinas web fet bass? Entendi. Tá. Então aqui ele já ele já matou a charará, ele já matou que os os que eu tinha já são melhor do que isso, tá? Então aqui agora, ó, memória integration. Vamos baixar mais um mcp. Beleza, agora abre o cloud. Baixei o MCP memory memory integration.

**1:38:16** · Qual?

**1:38:18** · Como usar, acionar ele.

**1:38:28** · Ó, Cloud Coach falou que a minha decisão arquitetural é elegantíssima, hein?

**1:38:34** · Obsídia é um banco de dados também, não só fonte perfil, frontend, tal, tal, tal. Uma pasta, ó, essa solução que eu vou criar é uma solução que você vai clonar o repositório GitHub. E você vai poder usar na sua máquina. Aí você vai poder eh sem precisar, por exemplo, utilizar a estrutura na web, subir nada, criar conta, não. Você vai utilizar o seu próprio cloud code para rodar soluções.

**1:39:03** · Eu tenho feito muitas soluções assim, hein? Solução direto no cloud code. Crio o plugin para cloud code, eu crio soluções. Por exemplo, o James que eu criei ontem, cadê ele? Aqui, ó. local tá no 5173. Deixa eu ver aqui, ó. 5173. Aí, ó, esse James aqui iniciando. Tá rodando.

**1:39:24** · Hello.

**1:39:27** · Oi, James. Beleza? Tô aproveitando aqui que eu tô na pausa do conteúdo. Eh, você tá com acesso ao meu obsidian, né, cara?

**1:39:35** · Eu quero que você busque aí, tipo assim, qual que é o assunto que eu tenho mais eh estudado no momento, né? assim, me ajuda aí entender um pouco mais sobre os principais insightes que eu tive nos últimos momentos aí.

**1:39:52** · Boa, Rafael. Deixa eu consultar o cérebro para você. Aí agora eu mutei o microfone aqui, ó, para não conseguir falar mais nada para pro James não.

**1:40:13** · Vamos ver.

**1:40:30** · A a o \[ \_\_ \] de dar aula de IA, né? Eh, cloud code, diferente do N8N que a gente saía criando a gente mesmo, é que a gente tem que esperar ir a criar, né?

**1:40:39** · Tem que ficar nesse silêncio constrangedor aqui, ó. Enquanto isso, inventando outras coisas para fazer. Quanto a IA vai fazendo, ó. Ó, tá, tá navegando, ó. Isso aqui foi o que a gente criou ontem com poucos promptes, hein? Um painelzinho de voz que acessa nosso PC e faz coisas aqui, ó, pensando tal. V Ros comandos debe aqui.

**1:41:28** · Tive um problema consultando o cérebro.

**1:41:30** · Tenta de novo.

**1:41:32** · Ah, vai cagar. James, tá me escutando?

**1:41:34** · James?

**1:41:37** · Você navegou esse tempo todo aí para falar que teve problema?

**1:41:40** · Rafael, tá me ouvindo? Quer que eu tente de novo?

**1:41:44** · Tá mutado aqui.

**1:41:46** · James, você não serviu para gastar o nosso tempo aqui. Não serviu. Muito obrigado pela sua prestatividade em ser inútil. James sempre me surpreendo, né, de forma negativa. Quer que eu faça BRP automória ainda. Deixa eu ver aqui. Que você instalou no LED graf server oficial do entro totalmente diferente do auto memonar. Não existe um comando ativar mesmo. Salva isso no memório gráfico. Ah, lá tá. Consulta o que você tem no menor gráfico. Beleza. Aí, ó. Entendi.

**1:42:33** · Create entity, nova po. Nossa, cara, olha. Criar entidades, criar relations.

**1:42:39** · Add obs observations.

**1:42:41** · Grabã. Beleza. Top, hein?

**1:42:47** · Já ganhamos skills novas aqui, ó. Tudo isso que a gente vai fazendo, colocando MCP novo, skill nova, obviamente que com objetivo, né, sem sair enchendo o seu cloud code de coisas, vai deixando o nosso cloud code melhor. Então agora, por exemplo, eu baixei esse MCP de memória aqui, ó.

**1:43:03** · Agora a gente tem esse criar entidades, criar relações, né? Por exemplo, eh, eu tenho a entidade Rafael Meu Gço, a entidade Automatic Labs. Eu posso ligar aqui agora, por exemplo, vou colocar aqui, ó, create, tá? Não, não é uma skill, é uma tool, né? Beleza.

**1:43:26** · Abra meu obsidian.

**1:43:32** · Deixa eu ver aqui, ó. Obsidian.

**1:43:43** · Obsidian V.

**1:43:48** · Obsidian V. Não quero documentos Obsidian V. Aprenda sobre mim e meus projetos para criar entidades, relations e deixa eu ver observações.

**1:44:17** · Faça isso de forma autônoma, navegando pelos conteúdos de forma estratégica. com base nos próprios links do Obsidian. Vou mandar ele se treinar aqui, ó, esse novo MCP que eu baixei para depois já testar quem quem sabe eu já não trago isso aí numa próxima aula para vocês para ver se aqui é realmente é útil. Mande ele se treinar com meu obsidian. Aí você já vê a utilidade de ter um obsidian bem estruturado aqui, né?

**1:44:47** · Como eu tenho um obsídian com muita informação, que eu já trabalho com ele com muita informação, esse MCP de memórias aqui que eu criei, que pode ser utilizado para armazenar memórias entre conversas, já pedi para ele ser alimentado com o que tem no meu obsidian, por isso que a gente chama de segundo cérebro. Ali é um banco de informações com anotações minha, anotações da foram se acumulando e a gente pode construir alguma coisa útil com isso aqui agora, tá?

**1:45:12** · Ó, então vou fazer isso de forma estratégica. Primeiro, carrega as ferramentas, tá? tá executando. Enquanto isso, o bichinho tá aqui trabalhando, ó. Já são 15 minutos trabalhando, tá? Para quem fala que consome muito token até agora, ó, foi tá trabalhando tem muito tempo, mas olha aqui, ó, 71.3.000, 5.000 tokens aqui, ó.

**1:45:37** · Ele não é uma quantia absurda de tokens, tá?

**1:45:42** · Aí tá subindo aqui, subindo, subindo, subindo, que provavelmente ele tá escrevendo alguma coisa aqui no background. Agora parou. Tá trabalhando aí sem essa sacada que que ele mandou de já ter MCP melhor já é natural ou você configurou? Natural, cara. Tipo assim, ele viu que eu já tinha outros MCPs que fazem coisas parecidas e tomou a decisão de falar isso. Eu não treinei ele para falar isso não.

**1:46:17** · Eu não pedi para ele nem pedi para ele elencar isso, nem nada. Vou ler os documentos de alto valor narrativo. A história fundacional, ó aqui, ó, já pegou história fundacional de 70.000 alunos estatal do Tom são peças que vou observações não óbvias que o gráfico precisa capturar. Interessante, ó. tá criando memória.

**1:47:04** · Aproveitando pro Mechã aí, já aproveitando que a Paulin já me deu o alerta aí, eh, todas essas aulas, as gravações delas são cortadas, tratadas, melhoradas e enviadas pra nossa comunidade dos magos, tá? A comunidade dos magos é um lugar onde você tem acesso a todos os materiais dessas aulas. Você tem trilhas de estudo te ensinando a sair do zero, chegar aos R$ 10.000 mensais. Tem trilhas de estudo te ensinando a lógica de automações e inteligência artificial.

**1:47:33** · Teremos curso de vibe coding com cloud code e o objetivo é a gente realmente se transformar numa comunidade que cria soluções juntos. O objetivo dessa semana aqui de aulas que eu tô fazendo todos os dias é já preparar vocês, treinar vocês para se tornarem capazes de utilizar cloud code, utilizar ferramentas como essa para começarmos a construir juntos, tá? Então, dentro da comunidade nós construímos, construiremos soluções ao longo de meses aí para diversos setores do mercado brasileiro juntos, onde todos ganham com isso, tá?

**1:48:04** · E aí, quem tiver dentro da comunidade, obviamente, faz fará parte de um movimento que vai revolucionar eh vários mercados. Eu posso dizer que a gente vai revolucionar o Brasil, mas para ser um pouco mais humilde nesse momento, tá? Nós vamos começar revolucionando alguns mercados juntos lá, beleza? Então assim, qual que é o valor que você extrai de estar nessa comunidade? ter um conteúdo direcionado, ter uma prática direcionada para você não se perder no mercado. Lembra essa solução que a gente tá construindo?

**1:48:35** · Você tem isso de forma natural na comunidade, né? Então, se você quiser conhecer melhor, o link tá aqui no chat que a Paulin mandou e garanta a sua vaga aí, tá? Se você já é aluno da formação, quer ter acesso àos bônus que a gente tá lançando e tudo mais, chama Gabi. E se você quer ter toda essa infraestrutura aqui que eu estou mencionando nas aulas, cloud code, eh, quer ter modelos locais, etc., na VPS, às vezes seu computador não é bom, às vezes o computador é um pouco mais lento.

**1:49:03** · Cara, a Hostinger, ela é uma é uma parceira nossa que fornece computadores na nuvem, vamos dizer assim, né? falando numa linguagem mais simples, onde você consegue ter máquinas aí para rodar sem gastar o seu a memória do seu computador, sem precisar de nada disso. Ó, abriu aqui um dashboard do Tino AI. Então, tudo isso pronto aí, ó. Já temos aqui um painel criado, hein, cara. Ó, vamos ver. Conectar VT.

**1:49:39** · Ó, abriu a pasta de documentos. Olha, vamos ver se isso aqui é funcional mesmo, hein? Obsidian V. Selecionar.

**1:49:48** · Permitir.

**1:49:51** · Não encostrei a P criar agora. OK. Criou já a pasta tino. Ó, vamos ver. Hoje sumiu algumas coisas aqui. Você está, olha, cara, um prompzinho. Você vê o poder do prompt bem estruturado. Já criou, ó, exemplo de novidade. Obviamente tá com moques aqui, né? Esta é uma novidade gerada pelo exemplo setup inicial. OK. Rode o comando refresh para popular essa paz com novidades. Hum. Exemplo de novidade. Tá. expandir.

**1:50:29** · Beleza.

**1:50:32** · Favoritos. Perfil. Nó, cara, isso aqui para rodar no seu computadorzinho, hein?

**1:50:36** · Fontes monitoradas, estrutura esperada dentro do do VAL. Tá. Formato. Dá. Beleza. Ó, tá ficando bom. Vou entender como que usa isso aqui. Mas primeiro vamos ver o que que ele criou. 4 hoje favorito. Opa, carpansível favoritar perfil renderizado. A skill do comando cloud refresh que vou pular o motor.

**1:51:17** · Ótimo.

**1:51:20** · antes de avançar para a fase dois.

**1:51:24** · Então, ele fez essa parte ali inicial que tem quatro abas, três sessões, tá?

**1:51:32** · Uma recomendação de quanto considerar, quanto focar e quanto ignorar. Eh, card expansível com justificativa citando VT, mas botões favoritos, certeiros. Então ele vai expandir citando qual pasta ali, qual arquivo do seu VT justifica a escolha de ser um uma coisa você focar ou considerar. O perfil renderizado a partir de perfil MD, OK?

**1:52:00** · Para avançar, configra o esquema. Beleza? Ó, antes de avançar para a fase dois, me diga como você faria isso focando nos critérios de sucesso que elenquei e além disso, como extrairia as infos do meu obsidian para criar esses docs da estrutura tino de forma já automatizada. em um setup inicial, assim que o usuário o usuário baixa o beleza.

**1:52:49** · Ó, o Tino tá aqui, favorito, não tem nenhum perfil. Config já conectado num vzinho do obsidian. Subpasta lida pelo dashboard, tino zerativas, tal, tal, tal. Vamos ver aqui no meu obsidian se ele realmente criou essa pasta.

**1:53:17** · Vamos ver.

**1:53:19** · Tino, criou. Ó, vamos abrir aqui o obsidian, ó. Tino, favoritos, novidades, exemplo, novidade. E ele vai utilizar o próprio Tino como ele vai utilizar o próprio Tino como banco de dados para popular o nosso HTML, tá? Ó, config perfil.

**1:53:54** · Beleza?

**1:53:57** · Tá tudo aqui, ó. Identidade escrever que você era. Beleza, tá tudo aqui. Aqui está o plano reduzir consumo desempado. Blá bláã. Inventário rá localizar o vale. Inter. Tá, deixa eu só ler para não fazer besteira. Critério de sucesso features com medir. Beleza. Aqui é os critérios de sucesso, tá? OK. Setup automatizado. Como extrai o perfil do obsidian fa qualor inventário rápido. Não li conteúdo exame.

**1:54:54** · Beleza, beleza, beleza.

**1:54:59** · Pronto.

**1:55:00** · Tá top. Tá top. A estruturazinha tá ficando top, hein. Agora três perguntas antes de avançar. Profile Syncorrente. Quer que eu suporte? Tino profile 5 automático. Exemplo, a cada 20 refres o Tino compara o val com perfil salve sugere recar significativ automático. Cara, quero não tem automático bonitinho. Thumbs down como sinal de treino. Concorda que thumbs down só registra, mas não regres automaticamente. Mais seguro. Us ver o sinal. Decide seir do perfil.

**1:55:36** · Pode ser o escopo do MPP para sessão. Ataco na ordem tinupo refr de boa e para intervalos sem fim ou vou até timo deep dive na primeira leva.

**1:55:56** · Hum.

**1:55:58** · Vai até o fim de forma 100% autônoma. Use a skill Epic Executor.

**1:56:12** · Não, caramba.

**1:56:15** · Epic Executor.

**1:56:18** · Eh, usei skill Epic Executor.

**1:56:22** · Siga para isso. Faça os testes end to end automáticos para garantir que os critérios de sucesso estão sendo atendidos e as criações estão funcionais. Que que é o skill Epic Executor?

**1:56:44** · Tá, esse Epic Executor, ele executa tarefas longas e complexas ao mesmo tempo que ele ele tem ele aí, cara, ele é tipo um polvo, ele vai executando várias armazenamentos de memória, registrando checkpoints e tudo mais. Tipo assim, ele vai até uma parte, registra um checkpoint, atualiza o documento que tem todo o plano que ele tem que executar, aí ele testa isso, aí ele avança paraa próxima etapa.

**1:57:14** · Então o Epic Executor é uma skill que incentiva e influencia o nosso cloud code a ir fazendo as coisas devagarinho, ou seja, ele vai executar, vai armazenar, documentar no obsidian em algum lugar.

**1:57:34** · do projeto em específico, tudo aquilo que foi feito, vai atualizar o plano, o épico, né, que foi criado. Tipo assim, ó, isso aqui do plano eu já fiz, fiz assim sem assado. Vai testar, aí ele volta depois do teste, ó, testei, funcionou. Se não funcionou, ele corrige o bug e vai executando assim até o fim do projeto de forma autônoma.

**1:57:55** · Então essa skill Epic Executor, cara, ela garante muito mais precisão de tarefas longas, porque justamente ele segue um processo de ir iterando o que ele tá fazendo. Aí é surreal, cara, é surreal, tá? Esse Epic Executor aqui, ele dá outro nível pra sua paradinha aí, ó. Tá executando, tá?

**1:58:25** · Vamos ver aqui o que que o Cloud Memory criou. Criouó 12 gráficos. Person Rafael meu gasto. Ó, ó que legal. Três entidades em seis tipos. Persona Rafael Meu Gasto, companhia automatic Labs. Produto Tomic West, Tomic CRM, Tomix Quest, Tomix Propest, DeNAna, Maestre, Circuito da Realidade, Syncra iOS, eh, Project Cairos, Obsidian V.

**1:58:52** · 22 relações em voz ativa. Beleza, ó, já fez bastante coisa. Mencionado como parceria de Grove, automatic pro, setores individuais a seis níveis, tal, tal, duas coisas que você precisa decidir. Cuidado com o drift, o gráfico estalizou o estado valor daqui 3 hor.

**1:59:14** · Tá beleza.

**1:59:18** · Enquanto isso, vamos dar uma explorada aqui, né? Agora a nossa tá trabalhando, pode ser que ela demore mais uns 10, 15 minutos aí e já já a gente vai ver como que funcionou essa paradinha.

**1:59:37** · Vamos continuar dando uma explorada aqui no AI templates, tá?

**1:59:41** · Esses hooks são automações que você coloca no seu cloud, beleza?

**1:59:53** · Nossa, isso aqui, cara, ó, secret scanner detecta automaticamente secrets hard coded, ou seja, chaves, apc, etc., que forem hard code no seu código e podem vazar ali no navegador. Vou colocar isso aqui também, o meu cloud. Vamos baixar isso aqui. Secret scanner user colocar em todos. Vamos ver se tem mais. Hook é uma automação, tá? Ele é automaticamente ativo quando a identificar isso ali.

**2:00:40** · Change track dependência update formate para telegram notifios comand blocker comand loger. Ó, você pode colocar o auto git aqui também para ele automaticamente fazer o ed do GitHub executar ações.

**2:01:13** · Hum.

**2:01:15** · Não, não, não. Beleza, MCPs. Aqui já deu uma olhada. Deixa eu ver aqui, ó. Ah, aqui, ó. Nesses settings é onde você tem aqui a turbinadinha do seu esse contex usage e tals que aparece no meu cloud code aparece umas uns negócios mais bonitinho aqui embaixo e tals. É desses settings aqui que eu baixei.

**2:01:47** · Telemetry project privacy focus retention set chat transcript retention APK help. Que que é isso?

**2:01:58** · Autêntica. Ah, tá.

**2:02:01** · GLM Code Plan Des Risk service project service óimizador de performance B. Ah, não, isso aqui não quero. Não quero melhorar minha performance colocando o limite, não. Vamos ver os trendings aqui. Ah, os trending sempre são os mais basicão, né? Frontin design, developer, tal. Uix designer.

**2:02:50** · Vamos ver de só de skills, cara. skills. Tem a skill creator no seu, no seu leque aí, tá? No seu, na sua negócio de ferramentas. Aí tenha sempre a skill creator, que é criador de skill, porque ela você pode criar todas as skills que você quiser, tá? As melhores skills são as que você cria, tá? Existem muitas skills boas disponíveis, mas as skills que você cria com base na sua demanda, elas são muito boas. Beleza? Eu posso criar inclusive uma skill aqui enquanto isso.

**2:03:29** · Eu posso criar uma skill aqui para vocês. Quer ver? Ó, vamos criar uma skill. Vou te dar um exemplo, ó. Vou acionar aqui o skill creator.

**2:03:46** · Vou mostrar para vocês como que vocês podem criar uma skill usando a mesma lógica do criador de de criar e eh produtos, projetos e tudo mais, tá? Eu vou criar uma skill para justamente monitorar o meu cloud code, como é que tá minha estrutura de skills e tudo mais para para fazer uma reciclagem das minhas skills. Vamos ver aqui, ó.

**2:04:16** · Cara, eu quero ter uma skill que quando eu acionar ela, ela vai ler todas as minhas configurações de cloud code, cloud MD, ela vai avaliar como é que estão os meus MCPs, minha quantidade de skills e tudo mais para verificar a saúde de toda a configuração do meu cloud code, se o meu cloud.m MD dos projetos, eles estão com boas com boas práticas.

**2:04:41** · Se eu tenho skills que, por exemplo, se conflitam, se eu tenho skills em SS, eu tenho skills duplicadas, se eu tenho MCPs, por exemplo, dois MCPs que fazem a mesma coisa e um faz melhor que o outro e algum é desnecessário.

**2:04:56** · Enfim, é um grande auditador, auditor mesmo de skills, configuração de cloud, plugins, etc., para me ajudar a manter meu cloud sempre na máxima performance, tá? O critério de sucesso dessa skill é sempre que eu ativar ela, ela vai trazer um diagnóstico completo, melhorar a performance do meu cloud, trazer insightes do que que ela poderia fazer para melhorar a performance do meu cloud, eh monitorar skills ali.

**2:05:17** · E o interessante é que ela usa pesquisas na web, né, para pesquisar skills do momento, tendências que podem me ajudar, skills novas também que eu possa baixar, né? Ela usa vários sites de referência, fórums, Redit, GitHub, locais aí onde os

**2:05:36** · maiores nerdes do mundo utilizam, onde o Andre Carpate eh utiliza, onde o Boris Cherne da Pantropic utiliza para buscar skills e tudo mais, para se manter antenada mesmo, trazer também de skills novos. É realmente ali um oráculo da do Cloud Code que me ajuda a manter meu cloud code sempre na melhor performance.

**2:05:56** · Não sei se isso seria melhor, uma skill, várias skills, como é que seria? Então, antes de executar, me diga o que que você interpretou da ideia dessa skill. Ó, mesma técnica de prompt.

**2:06:10** · Rafa, que falta de foco que é essa? Você tava criando um trem, já foi para outro, já foi para outro. É porque a gente tem que fazer várias coisas, né? Porque senão a gente fica parado olhando pra tela. Prefere que eu f parado olhando pra tela ou a falta de comida? Aqui, ó, gente, vou ficar parada esperando executar essas seis waves aqui, ó.

**2:06:28** · Digita um. Se você prefere ficar parado olhando pra tela aqui, ou digita dois, se você tá gostando do TDAH e do da falta de foco.

**2:06:46** · Ó, já soltei aqui para ele criar a skill, tá? O que eu entendi, você quer um oráculo do cloud code, uma skill única aqui quando acionada, executa um help check, cheque completoará do setup e devolve um diagnóstico acionável, tá? Qual terminal o cloud code está aberto no meu do meu computador terminal normal?

**2:07:16** · Cara, eu tô achando que tem é só robô na live ou então a galera não tá deixou a a aba aberta. Hoje eu pergunto para vocês, vocês não respondem. Tô falando sozinho aqui. Pelo menos fica a gravação aí pra galera da comunidade.

**2:07:32** · Então, bora lá. Eh, criando a skill aqui, o que eu entendi, você quer um oráculo do cloud code, uma skill que quando acionada executa um help check completo. Você tar beleza? Trouxe aqui a interpretação. Scopo diagnóstico, cinco eixos. Cloud MD audit, Skill audit, MC, NCP audit, plugin settings audit, web intelligence, beleza? Tá. Output, relatório markd, beleza? Resumo executivo, OK? A pergunta arquitetural, uma skill ou várias? Minha recomendação skill só com referências, scripts, banded, não várias skills separadas.

**2:08:05** · Então aí, ó, já trouxe toda eh estrutura aqui para skill, uma skill com várias vários bundles, né? Antes de eu começar, preciso confirmar cinco coisas.

**2:08:19** · Idioma do relatório.

**2:08:21** · Ptbr. Dois.

**2:08:24** · autonomia que só recomendações ou também executa, recomenda e executa, porém antes de executar pede confirmação permissão. três escopo dos do cloud code globalá. Ela encontra todos cloudm do eh da máquina e faz com todos. Pergunta pro usuário se qual que qual que ele quer que audita, qual ele ou se quer todos, etc. Tá? Eh, ele tem que saber identificar os projetos que tem cloud no PC.

**2:09:39** · Quatro.

**2:09:45** · Sou aluno desde a formação médica. É um prazer, professor. Hoje tem minha empresa de marketing Bigode sempre trazendo luz. Tamos junto, tamos junto, meu mago. Aluno mago aqui presente. Tamos junto, tamo junto. Boa tarde pessoal. Joerson de volta. Tamo junto, João Anderson. Evaristo. João, aprendendo sempre. Tamo junto. Ótima tarde a nossa Ótima tarde a todos nós. Consigo fazer no antigravit.

**2:10:09** · Consegue, consegue, consegue. Tá, dá para você utilizar no chat. Opa, apertei enter sem querer. Ah, mágica. Voltei com o negócio para trás. Quando você apertar enter sem querer, se você apertar ESC rápido o suficiente, ele cancela o a execução, tá? Quatro. Webc roda junto com audit local. É o modo opcional Oracle, tipo Oracle with web.

**2:10:34** · Eh, opcional. opcional.

**2:10:42** · Eh, somente quando o usuário quiser se manter atualizado ou buscar novidades. Cinco. Métrica de sucesso concreto.

**2:10:57** · Perform abstrato.

**2:11:00** · Eh, preciso trigerar só sensação de setup. C e qualidade dos resultados que o cloud code oferece. Antes de avançar, busque repertório na web para criar essas skills, seguindo as melhores práticas.

**2:11:36** · Aqui não tem energia de feriado não, filho. Nem, mano, tem muitos anos que eu não que eu não sei o que que é um feriado. Não, não porque eu não descanse nos feriados, mas é porque a minha mente não não trabalha mais com feriado. Tipo, sempre eu trabalhei nos feriados porque dia de semana eu trabalho. A regra aqui é essa. Dia de semana eu trabalho, final de semana não.

**2:11:54** · Então se é feriado, se é Natal, se é ano novo, exceto em algumas épocas que eu tiro uma semana ali de de férias, né, a gente tá trabalhando. Então, esse trem de feriado para mim é é até estranho porque igual a cidade aqui tá o marasmo, cara. Eu não entendo. Tipo, a galera realmente desliga o cérebro no feriado, né? A galera ela, tipo, chegou o feriado, parece que a pessoa ela, ela muda de personalidade, muda de tudo.

**2:12:23** · Acabou, acabou a vida. Ó, agora temos duas coisas sendo executadas. Um criando skills, tá? Outro criando aqui o projeto. E vai demorar um tiquinho, né? Tá na wave 3 ainda. 13 minutos gastos, ó. Não gastou tanto o token ainda.

**2:12:46** · 48.000 tokens.

**2:12:49** · Obviamente ele tá gastando alguns tokenzinho aqui em paralelo, né?

**2:12:55** · E tá criando. Mas vai ficar bom. Vai ficar bom.

**2:13:02** · E você viu, né, galera? Eu tô fazendo tudo aqui ao vivo, então não tem nenhum segredo. Tipo assim, não tem como eu esconder segredo de vocês, né? Ah, o Rafael tá escondendo o ouro, né? Não, tá tudo aqui mostrando para você. Tudo que eu tô, tudo que tá sendo feito, tá sendo mostrado na tela para vocês entenderem que é só fazer, é só pegar e executar, meu mago. Não tem segredo nenhum, cara. E até agora aqui o o gasto da minha IA tá em 47 centavos. É isso mesmo.

**2:13:34** · Para fazer tudo isso, 47 centavos nessa janela aqui. E a galera tá falando que Cloud Code tá caro. Não, não é possível. Olha o tanto de coisa que o bichinho já fez, pesquisou, já criou estrutura, já analisou minhas minhas paradas, já já criou um teste. Ah, não, esse aqui é o skill creator. Ah, não, esse aqui é o skill creator, não. Tá beleza.

**2:14:18** · Eh, deixa eu só colocar aqui, ó. Vi que você mencionou aí um projeto de mundo virtual, né? O que seria isso?

**2:14:32** · Vamos ver.

**2:14:42** · Vamos abrir aqui algumas. A tava pesquisando algumas referências pro conteúdo de hoje. Vou abrir aqui. How to hunting my second brain. Assombração do meu segundo cérebro. Um guia prático para fantasmas de ad obsidian e como coexistir pacificamente com eles. Meu código obsid está assombrado durante anos no lugar tranquilo e organizado. Ó que legal. Uma pessoa falando sobre talvez atividades autônomas do obsidian dele, né? uma biblioteca digitalos pensamentos, projetos e aprendizados. Não era arrumado, mas era familiar.

**2:15:17** · Porém, no último ano, uma nova presença se instalou ali. Meu cofre no obsidian sempre foi segundo cérebro. Ultimamente parece que ele tem uma segunda alma. Assombrado por uma consciência artificial, um fantasma que promete trazer conhecimento além do véu da mera compreensão humana. Como um Gaspar, né, que é o Gasparzinho. Sei algumas coisas sobre fantasmas e naturalmente sempre acreditei que eles podem ser amigáveis.

**2:15:40** · Será que isso que é isso que temos?

**2:15:42** · No momento, essa nova presença parece menos uma ameaça e mais um mistério. Meu cofre está assombrado e preciso conhecer o espírito. Mas por onde começar? O mundo dos plugins de A para Obsidian é um turbilhão de poder, magia e projetos abandonados. Eu me sentia perdido. Eu precisava me livrar de toda essa confusão. Tinha que descobrir quais desses espíritos são os benéficos, em quais posso confiar. Primeiro, parece que existem dois tipos principais de assombração. Fantasma que controla o teclado e fantasmas que controlam o sistema de arquivos.

**2:16:14** · Fantasma um, espíritos escribas. O primeiro tipo de fantasma do obsidian trata e há como uma sessão espírita invocando invocados da terra dos plugins da comunidade. Eles fornecem um tabuleiro digital que canaliza um espírito escriba. Esses fantasmas amigados vendam suas anotações por meio de uma interface pré-configurada.

**2:16:34** · Mas devemos lembrar, isso aqui é um texto de marketing, provavelmente, né?

**2:16:37** · Não estorreal isso aqui, mas devemos lembrar que como um tabuleiro ouja ouja ija realmente funciona. A prancheta não se move sozinha, ela é impulsionável pelos vieses inconscientes das pessoas que as tocam. Um espírito escriba de a sempre disposto a agradar funciona de maneira muito semelhante. É um tabuleiro que frequentemente soletra exatamente o que você queria ouvir. Pergunte a ele, isso é uma boa ideia e você provavelmente receberá um alegre. Sim, sim, sim, sim.

**2:17:02** · Não sei se tá absolutamente certo. Essa é uma ideia brilhante. Esse é o perigo do espírito escriba. Não se trata de um fantasma hostil, mas sim de um bajulador. Uma ique concorda apenas com que você cria, você cria uma perigosa câmara de eco, refletindo seus próprios preconceitos como a voz artificial e autoritária. A magia é sedutora, mas devemos ter cuidado com o espírito que só nos dizem o que queremos acreditar. Eu não tô entendendo.

**2:17:28** · Ou i já ou i já ou ija. Não, eu não consigo pronunciar isso.

**2:17:38** · A escolha pracidade.

**2:17:41** · Conexões. Eu não tô entendendo qual que é o objetivo desse texto aqui. Não, que é uma lá super poder. Ah, tá. Ah, tá. né? Um texto, tipo, ele trouxe uma historinha interessante, mas no fim ele vai ensinar como, né, utilizar o obsidian especialista marcador de o volter por proteger do sistema de arquivos. Interessante. Tergast Claudiano, ele criou uma história, né, com obsidian dele. Isso aqui é uma solução, provavelmente que ele criou para autonomizar o obsidian dele.

**2:18:31** · Aí eu tinha visto que a eu tinha feito pedido para ela fazer algumas pesquisas e eu vi que ela me trouxe também uma pessoa que tinha criado um mundo virtual simulado que fica rodando automaticamente com inteligências artificiais.

**2:18:45** · Quero achar ela.

**2:18:47** · Ela falou que alguém criou um mundo virtual onde e as estavam vivendo como se fosse uma vida real simulada. Eu quero ver isso. Quanto um nosso A tá na wave 4 ainda. Cloud R. Não, não. Se foi isso aqui não não entendi. Se for isso aqui não ficou.

**2:19:25** · É mais um dos projetos que a galera, a galera gasta um tempão fazendo e e não sabe para que que vai ser utilizado. O negócio fica pronto. O cara fala: "Ó, que legal, tem um painel aqui bem colorido, bem interessante, mas para que que nós vamos usar?" Eu não sei. Isso aqui para mim é mais uma dessas criação, né?

**2:19:48** · Não dá para entender nada com nada, tá? Mais um projeto que se eu fosse avaliar aqui eu reprovaria. Dá para entender nada.

**2:20:00** · Ah, é uma terra sendo simulada aqui, né?

**2:20:03** · Totalmente confuso. É coisa para maluco mesmo. Acho que nem eu que sou maluco consegui entender isso ali. Isso aqui é Danropic, tá? Vamos ver mais algumas coisas interessantes. Vamos ver se nosso Ó, o criador de skills já terminou. Ah, não, ainda não. Oráculo CC. Beleza. Trigger principal.

**2:20:48** · Mistura três. Onde procurar?

**2:20:57** · Isso mesmo. Concordo com você. Modo fix autonomia. Quando para pergunta tem del B. Apresenta a lista. Teste cases. Depois vou rodar dois três cajos de teste. Sugiram aita meu cloud sem argumentos. Audit e me mostra que consigo remover para deixar mais enxuto. Modo fix que tá rolando de novo de skill essa semana.

**2:21:30** · Esses funcionam?

**2:21:37** · Funcionam, tá? Funciona. Tá beleza, tudo respondido. É, o projetinho tá fluindo aqui, né? Eu espero que ele acerte de primeira, bicho, porque já táem 23 minutos trabalhando aqui. 20. E mas eu acho que vai ficar bom.

**2:22:03** · Como ó, o bom do app, eu lembra que eu falei, ele vai executando devagarinho. O bom do Epic Executor é esse, né, cara?

**2:22:11** · raramente.

**2:22:13** · E aí se acontecer isso aqui ao vivo, vocês vão presenciar um dos raros casos, mas raramente ele faz uma grande cagada quando eu uso a skill Epic Executor, tá? Então assim, quando eu utilizo o Epic Executor para executar tarefas longas, ele costuma entregar um resultado muito bom, porque ele testa muito antes de entregar.

**2:22:38** · Rafael, qual o link dessa biblioteca, cara? É esse aqui, ó. AI template, Rafa, estou tentando criar um buscador na web, mas mas assim, essa informação eu não sei onde localizar tipo faturamento e o regime tributário das empresas determinado segmento. Meu mago, eu vou te dar uma um insight e aí você cria a solução que você quiser com isso. KitHub, Receita Federal.

**2:23:23** · Quer ver?

**2:23:28** · Ó, tinha uma aqui, ó, tinha um GitHub que eu encontrei que ele tem acesso ao banco de dados completo da Receita Federal.

**2:23:47** · GitHub receita CNPJ.

**2:23:59** · Ah, eu já sei onde que eu posso encontrar o nome desse GitHub. Cara, tem todos os CNPJs do É um repositório GitHub que tem um Python que raspa todos, tem atualizado o banco de dados todos CNPJ do Brasil, que é é dado público, né? E você pode criar suas integrações com isso. Você pode se virar ali e criar o que você quiser com isso.

**2:24:21** · Deixa eu abrir aqui o Tom XRM tava lá dentro. Eu coloquei essa base no TAMIC CRM. É público e permitido para você utilizar tools. Deixa eu ver aqui. Hã play ora começou estante serena abrir. Eu abro o cursor, cara. É um inferno. Estante serena abrindo. Tol tem MP public scripts RF import.

**2:25:06** · Aqui ó, esse RF import service CR service eu acho que é RF ali, ó.

**2:25:19** · RF import.

**2:25:29** · Ah, cara, não vou achar o nome dele. Eu sei que ele tá lá dentro já do do Tomic. Eu acho que é esse aqui, ó. Esse projeto foi criado com banco de dados lá na CSV.

**2:25:43** · Instale diesel. Aqui, ó, tem alguns tem alguns caras, só você pesquisar na web repositórios de GitHub públicos, tá?

**2:25:54** · Que você vai encontrar e aí você consegue, aí você cria soluções ali dentro. Aí você cria uma solução para ficar raspando CNPJs, né, para buscar contato. Aí você cria todo o seu workflow estratégico paraa inteligência artificial executar o que você quer que ela execute. Um tá criando skill, outro tá aqui ainda.

**2:26:21** · Out tá aqui executando, ó. Tá executando, ó. Esse QA aqui, ó. que significa quality assurance, ou seja, eh, verificador de qualidade, vamos dizer assim, né? O que que tá passando ali, né? Então, ele executou o QA, QA, não é QNA, não, QA para verificar se o que ele tá executando tá funcionando.

**2:26:45** · Então, toda vez que você vê a Ia com esse Q a aqui, ó, Qway, significa que ela tá testando o que ela fez na prática. Então, por isso que o Epic Executor ele demora um pouco mais, porque ele não só programa, ele também executa o que ele tá programando, tá?

**2:27:04** · Eh, mas com todo o desenvolvimento de prompt, o que você entregou para ele faz ele errar menos. Essa é a intenção.

**2:27:11** · Exatamente.

**2:27:15** · Exatamente.

**2:27:18** · E aqui tá na wave 5. Eu prevejo, tá? Presumo que, ó, hanker agent refresh command deve ser rápido, download deve ser rápido. Então, o seis e o sete devem ser tarefas rápidas. O end to end switch validado critérios um pouco mais devagar porque vai ter que abrir o o playw e vai testar na prática, tá? Ele simplesmente abre o navegador e começa a navegar pelo navegador começa a testar.

**2:27:43** · Acho que eu posso pular esse wave 8 na hora que chegar ali e vai ter regressão final mais relatório do Éepico, tá? que aí é uma coisa bem rapidinha. Então acho que esse hanker é a última tarefa demorada. 6 e 7 deve ser mais rápido, tá?

**2:27:59** · E esse thumbs downlog aqui é aí o end to end é uma coisa mais devagar que eu posso fazer eu mesmo na mão e pular pedir para ah não executar isso aqui e eu mesmo executo, tá? Ó e tá trabalhando nesse ciclo todo e até agora gastou 107.000 tokens mais 90.000 tokens 200.000 tokens.

**2:28:28** · e tá trabalhando. Deixa ela trabalhar aqui. O outro já tá criando as skills, ó. Tá escrevendo os script Python, né? Já tá avaliando aqui tudo. E aí nós temos as nossas atividades sendo executadas em paralelo. Enquanto isso, quem quiser mandar dúvidas aí no chat, pode mandar. Será que ele tá atualizando aqui em tempo real ou não? Deixa eu ver. Acho que não. Acho que ele vai atualizar só na hora que ficar pronto mesmo.

**2:29:11** · Enquanto isso, vamos continuar lendo aqui o as as novidades que a inteligência artificial trouxe para nós. Deixa eu trazer outras. Cloud code agent brain cloud dead product manager.

**2:29:35** · Cara, tem um cara que é muito bom de vocês acompanharem, é esse cara aqui, ó. Andres Andrey, né?

**2:29:45** · Deve ser Andre que fala. Andre Carpat. Ele é o cara que rhou o termo vibe coding e hoje ele tem 173.000 seguidores. Eu não tenho isso nem no Instagram, o cara tem 173.000 seguidores no GitHub, tá? Ele também publica coisas no Twitter muito boas. Andrei Carpate, tá? É um cara bom para vocês acompanharem.

**2:30:22** · Andre Carpate.

**2:30:24** · E é muito bom você ver quem que essas pessoas seguem também, né?

**2:30:29** · Ó, ele segue o Alex Stationman também é um cara que tem bastante seguidor. 1.6K é uma quantia boa no Git Hub. Esse Hitter Arthur replace public archive e tal. Tem aí bastante estrelas do Git Huba.

**2:30:57** · Jing Space. Eu quero achar alguma ferramenta famosa aqui, ó. Michael News. Sim. Esse aqui eu já tinha ouvido falar. Magic paper S2 Tools, ó, Neural Network. Olia, olha como que a gente acha uns trem muito da hora do nada aleatoriamente caçando aqui, ó. Esse cara criou aqui, ó, neural networks, é redes neurais e deep learning. Diz repositório conta code for my book. Ainda não code exemplos. Ah, não, só exemplos. Tem 1.7.000 estrelas.

**2:31:41** · Se Michael Nilson aqui, eu já vou falar 12000 seguidores. É, os cara famoso e não chega perto do Andrei Carpate. Esse cara é cabuloso. 63 repositórios. Carpate, GitHub, nano chat. Ó, vamos ver aqui. Carpatithub.io. Vocês podem pegar referência de como que esses caras populam o GitHub deles também para você ir aprendendo, né, a gerenciar o GitHub como portfólio. Ah, ele criou um aplicativo de caloria.

**2:32:20** · Ah, até ele, ó. Só que o cara começou a brincar com isso em 2024. Olha aqui, cara. Começou a brincar com isso em 2024, maio, 30 de maio de 2024, cara. Tem muito aplicativo. NGPT, render git, n gpt reader ll conil, ó, 75.000 estrelas.

**2:32:50** · Ele gosta de trabalhar muito com essa parada de LLM mesmo, né?

**2:33:02** · Ó, cinco terminou. Tá construindo agora a wave 6, tá construindo já a tarefa final, né?

**2:33:12** · Aquela sete ele vai ser bem rapidinho. A seis também acredito que seja. E já totalizou. Para quem pergunta aí se o cloud code trabalha por muitos minutos, já totalizou aí mais de 34 minutos. Para uma pessoal que é ignorante, como extrair informações desse gituba.

**2:33:35** · Vamos usar um exemplo aqui. Quer usar um exemplo?

**2:33:40** · Ó, vou usar um exemplo aqui, ó. Eu vou vir nesse, deixa eu ver aqui, eu vou abrir uma pasta no meu obsidian porque eu quero armazenar o conhecimento do meu obsidian. Então, venho aqui, tá? Eu vou fazer a minha IA aprender o máximo possível com obsidian eh Andrei Carpacho. Vou vir em documentos. Vou vir aqui em Obsidian V.

**2:34:11** · Obsidian V.

**2:34:15** · Vou entrar nessa pasta e vou colocar aqui, ó, cloud. Esperar abrir o cloud. Ó, Cloud tá tá demorando. Espera o Cloud abrir e eu vou jogar pro Cloud o GitHub completo do Andrey Carpate para ele poder estudar, extrair documentos, criar estrutura de documentos para poder estudar sobre isso. Ó, vamos colocar aqui o Obsidian Master Kit. Sincroniza o Vald Obsidian Master Kit.

**2:35:03** · Tá aqui não tem nenhuma eh skills para isso que eu posso utilizar. Estude o repositório do Andre Carpat. Eu vou mandar, na verdade um outro prompt. Fazer o seguinte, vou digitar aqui, ó. Ó, vou vou ditar, né? Não digitar. Dititar.

**2:35:27** · Tá vendo esse cara aqui? Esse GitHub, esse é uma das maiores referências em LLM do mundo. Ele que cunhou o termo vibe coding, inclusive. E ele também é muito especialista em obsidian, eh, segundo o cérebro e tudo mais. Eu quero que a partir do GitHub dele, do Redit que você encontrar, vou vou pegar todas as redes sociais dele aqui, você estude sobre esse cara e extraia o máximo de conhecimento possível que você puder sobre ele, eh, pra gente extrair de

**2:35:55** · aprendizado sobre obsidian, segundo o cérebro e principalmente com coisas que fazem sentido para quem sou eu. Para isso, você vai estudar o meu obsidian, entender quem eu sou, meus projetos, o que eu faço, entender o que que pode ser útil para mim, o que que não pode, elencar tudo o que faz sentido, o que não faz. E com base no que você encontrar de informações sobre o decarpato, você vai trazer esses insightes para mim. você vai criar uma pasta de documentos estruturadas com esses essas informações.

**2:36:25** · E dentro dessa pasta, eu quero que tenha um arquivo em específico que tem que ter além dos outros arquivos que você vai criar, que é um arquivo explicando eh como que eu posso, por exemplo, crescer meu GitHub me inspirando no que ele faz, no forma com que ele faz, tudo mais, modelando o que ele fez. Então aqui vai um exemplo, né? Só joguei, só joguei aqui, ó.

**2:36:58** · Aí aqui antes de avançar me diga o que entendeu. E aí você pode jogar, você joga aqui, pede paraa inteligência artificial. O próprio cloud code, ele tem as ferramentas de web scrapping que vai navegando e deixa aí trabalhando.

**2:37:13** · Vai trabalhar uns 20, 30 aqui, vai demorar também porque é uma tarefa longa, né? vai pesquisar, vai para um lado, vai pro outro, vai ler seu obsidian, vai gastar token, mas vai te ajudar a trazer informações e aprendizados sobre isso. Ó, parece que tá acabando, ó. Seis foi rapidinho.

**2:37:42** · Agora vai pro sete. Lembra que eu falei o seis ia ser rápido. Agora o sete e o oito já vai ficar pronto. Parece que o sete já vai acabar. Ó, ele criou o plano do set aqui rapidinho.

**2:37:59** · Points, três pontos.

**2:38:03** · Vamos download.

**2:38:09** · Ah, ele demorou porque ele escreveu cara, o comando que fez demorar, que arregaçou aqui no tempo de de execução, foi justamente eu ter pedido para ele usar o Epic Executor. Se eu não tivesse pedido para ele usar o Epic Executor, ele teria feito mais rápido, mas a qualidade não seria a mesma, né?

**2:38:34** · Só essas duas lives de ontem e hoje já dá para criar um curso \[ \_\_ \] com conteúdos que muitos não entregam, tá? E vai e vai ser criado, a gente vai cortar essas lives, pegar as partes que realmente fazem mais sentido e o resto, o que foi conversa fiada, a gente vai tirar e vai transformar esse em curso. Ainda tem mais essa semana, tá? Amanhã tem mais, depois de amanhã tem mais. Essa semana tem live todo dia.

**2:39:02** · Santo dia, temos live essa semana e tá fluindo o fluxo. Tá fluindo o fluxo. Ó, tanto de ferramenta que o bichinho tá usando.

**2:39:32** · Qual que é esse? Qual pasta tá aqui, ó?

**2:39:34** · Tino, né? Vamos abrir a pasta para ver como é que ela tá ficando. Tinai. Ó, vários documentos já criados. Scripts, ó, já temos vários scripts criados. A lib também os testes, ela tem mais teste do que script. O o exemplo de VT, configurações, documentos, histories, top. E tá indo, filho. Tá indo. Vai dar o quê? aproximadamente uma hora de projeto.

**2:40:21** · Se eu não tivesse em live, no momento desse, eu estaria, eu eu teria levantado, ido ali tomar um cafezinho, comer um pãozinho com manteiga na chapa, um café com leite. E essa é a vida do vibe coder, né? Você joga o comando, vai tomar seu café.

**2:40:44** · Ó, o oráculo CC já foi criado. Aí, voltando, lembra que eu eu tava ensinando para vocês a criar skills, tá?

**2:40:52** · Criei uma skill para auditar o meu cloud code, né?

**2:40:58** · E aqui, olha o que que ele fez. Já rodou um smoke test, já encontrou 33 plugins, 221 skills, tá? Várias

**2:42:19** · Oi. Ei, pronto.

**2:42:21** · Eh, meu celular acabou bateria. Não sei porque que ele não tá carregando. Ah, eu já sei por que não tá carregando. Porque eu, ô, cara. Ah, não. Olha isso aqui. Vou mostrar para vocês um negócio.

**2:42:35** · O cabo tá no meu celular, certo? Eu botei, tô achando que o meu celular tá carregando. Olha onde tá a outra ponta, ó. Vou puxando, vou puxando o cabo. Pera aí. Vou puxando o cabo, ó. Presta atenção na câmera aqui. Pera aí que eu vou mostrar para vocês. Tá vendo, ó? O cabo tá aqui, ó. Presta atenção. Presta atenção. Olha isso, galera. Olha onde tava a outra ponta do cabo. Na babá eletrônica.

**2:43:06** · Ah, Rafa, mas por quê? Você é burro e não viu? Porque olha aqui, porque tem outro cabo que minha esposa botou no computador, que a pontinha tá no computador, o cabo do do Apple Watch dela. E aí, como a ponta que vai no computador é igual, eu achei que era a ponta do meu. Tava os cabos embolado aqui e eu não vi.

**2:43:26** · Ou seja, a esposa da gente vem no computador, mexe nos nossos capo, não avisa e é isso aí mesmo. E a gente tem que aceitar caladinho. Ó, galera, já terminou o set, hein? tá fazendo os testes.

**2:44:01** · Tô doido para testar esse tino aqui, que esse tino aqui, se ficar como eu realmente trouxe, realmente é uma solução que eu acho da hora, hein?

**2:44:13** · Comand shift R. Vamos ver aqui.

**2:44:18** · Eh, ele ainda não tá executando isso aqui, ó. 45 minutinhos de projeto, hein?

**2:44:33** · Se a gente fizesse no multiterminal, se a gente estivesse fazendo isso aqui no multiterminal, eu suponho que a gente teria terminado isso aqui em 10 minutos.

**2:44:44** · Rafa, que que é multiterminal? Você consegue colocar vários terminais para conversarem um com o outro. Esse terminal conversa com esse, conversa com esse. Cada um faz uma tarefa, um pesquisa, outro faz, outro executa e tals. Eles terminam a tarefa muito mais rápida, um revisa, outro faz, fica muito melhor, né? Eu não faço com o multiterminal porque o multiterminal hoje ele é exclusivo de MacBook e eu sei que 90% das pessoas aqui não tem MacBook, então eu preciso fazer com as ferramentas que a maioria vai ter.

**2:45:13** · Porém, se você tem MacBook, eu recomendo que você baixe uma ferramenta chamada maestre, de maestre, tá? E o demestre ele vai revolucionar sua forma de de fazer. Eu posso depois fazer uma livezinha quando lançar uma para Windows. Eu tinha que é porque o terminal do Windows ele é mais limitado, né? Mas depois eu podia fazer uma livezinha ensinando vocês a usar esse tipo de recurso, porque cara, é outro nível, tá? É outro nível de criação.

**2:45:38** · Se vocês acham que o que vai ficar pronto aqui vai ficar bom, que eu já tenho certeza que vai ficar bom, você é porque vocês não viram o como que fica com vários terminais. Boa noite, boa tarde, cheguei agora. O que está sendo criado, cara? Nós estamos criando uma IA para resolver esse problema aqui, ó.

**2:46:02** · Tá? Qual que é o problema? Hoje em dia é uma bomba de informação e não conseguimos saber o que é útil, o que não é. criando confusão mental e paralisia por eh análise acessível.

**2:46:11** · Então, IA hoje em dia tem muita informação, muita novidade, muita coisa sendo lançada. Então, nós estamos criando uma solução para resolver esse problema. Então, a gente tá criando um painel de A que monitora todas as fontes de novidade da IA, elenca, relevância, impacto, utilidade suas novidades, lê o seu obsidian, que é o seu segundo cérebro, e cria um ranking de coisas que faz sentido para você, que não faz, traz casos de uso, utilidades e tudo mais para suas atividades do obsidian.

**2:46:36** · E para que você possa estudar essas novidades, eh, tipo assim, lançou uma nova ferramenta, essa essa IA vai se encarregar de cuidar disso para você.

**2:46:47** · Ela já te traz, ó, cara, lançou uma nova ferramenta. Não faz sentido você estudar porque o seu perfil é esse. Você tá focado nisso e essa novidade aqui não vai te gerar valor nenhum. Ou lançou essa nova novidade com base no seu perfil, faz muito sentido você estudar isso aqui, porque isso aqui eh pode gerar valor com base no que você faz.

**2:47:08** · Então, basicamente, a gente tá criando essa solução para trazer uma triagem de novidades que fazem sentido, novidades que não fazem sentido e tudo mais para pessoas que estão no mundo das IA, entendeu? E aí tá terminando agora.

**2:47:21** · Demos aí quantos comandos, galera? Foram uns cinco, seis prontos, né? Usamos o Epic Executor, que é uma skill que eu tenho muito \[ \_\_ \] e ele tá executando tudo aí. Tá, 48 minutos já rodando. E eu tô aqui batendo papo furado enquanto ele executa para mostrar o resultado. Ó, ó, ó, ó, ó. Já tá rodando o local host aqui, ó. Já tá tentando rodar o local host, ó. Beste, olha lá 5175, porque o 5173 tá tá ocupado.

**2:48:01** · Vamos ver aqui. Local host 5175. Será que ele vai abrir aqui? Será que ele vai abrir no 5174?

**2:48:09** · Não.

**2:48:12** · 5173. Tá o James. Deixa eu ver o que que ele tá tentando fazer aqui. Eu vi ele tentando entrar ali, ó, em algum local host, ó.

**2:48:43** · 5180.

**2:48:47** · Será que foi na 5180?

**2:48:51** · Não foi. Ah, não subiu ainda não. Só só tava verificando essa áudio mesmo. Tá terminando. Ó, ele tá executando o teste aqui, provavelmente, para ver se não tem nenhum erro.

**2:49:33** · Inclusive, deixa eu perguntar enquanto ele tá aqui, ó. Existe algum multiterminal para Windows?

**2:49:55** · Warp. Vamos ver se o warp aqui. O warp aqui, ó. O áps da Argentina, será que vai ser? Ó, produtos terminal design funcionando. É, tá aparecendo que esse warp aqui.

**2:50:48** · Code regent. Deixa eu ver aqui, ó.

**2:50:52** · Code regent.

**2:50:59** · Ó, pô, os cara faz umas landing page bonita, né, cara?

**2:51:04** · Para que isso? humilhar a gente que não sabe fazer isso, nem conhar sin action custom layout settings file explorer c grand para é ele é multiterminal mas ele não conecta Será for terminal isolar.

**2:51:54** · Eu acho que elas não comunicam entre si, viu? Igual D maestra, eu acho que não existe, pô. O D Maestre é muito \[ \_\_ \] cara.

**2:52:08** · O D Maestre ele é uma parada assim surrealmente surreal. Eu vou mostrar um exemplo para vocês do Dmaestre, tá?

**2:52:18** · Enquanto a nossa IA tá utilizando ali o fazendo a obra dela, vou mostrar para vocês o que que o Demaestre é capaz de fazer. Basicamente o Dmaestre é essa ferramenta aqui e ela você consegue conectar conectar vários terminais desse. É, eu uso é ele para desenvolver, tá? Ela não usa esse terminal que eu tô usando aqui na live, não. Ela conecta vários terminais desse e você consegue colocar eles para conversarem entre si.

**2:52:55** · Então, tipo assim, ó, ele tá carregando aqui, ó. Tá carregando os cloud aqui. Eu posso pedir para esse terminal aqui, ó, Cloud Code 1, mandar mensagem para esse, mandar uma mensagem para esse.

**2:53:08** · Eles executaram a tarefa juntos. Então, tipo assim, falou: "Ô, Cláud, ô, carinha. Tá vendo o Cloud Code 3 ali?

**2:53:15** · Manda mensagem para ele, pede para ele fazer isso. O Cloud Code 4 faz isso, você gerencia e vocês vão executar a tarefa junto. Então, executar a tarefa com com o maestre fica muito mais rápido, muito mais rápido mesmo, cara. Fica assim, surrealmente mais rápido, né? Surrealmente mais rápido.

**2:53:35** · Vocês querem que eu executo alguma tarefa com eles aqui? Depois eu posso executar. Espera só o nosso Epic Executor terminar aqui, porque o bichinho já foi, ó, já tá até subindo pro GitHub, cara. Ele já criou o projeto do GitHub. O Epic Executor, ele faz de forma automática. Ele criou o projeto GitHub, já fez o ED, já subiu o projeto, já tá fez tudo sozinho, cara, sem pedir nada. Não pedi nada. Ó, repositórios.

**2:54:05** · Vamos ver aqui o Tino. Se tá aqui o Tino.

**2:54:11** · Tino.

**2:54:13** · Não, Tino não tá aqui. Vamos ver. Acho que ele não criou ainda o É, ele não criou ainda. Ele só fez o ED pro Git. Deixa eu fechar o cursor. Pois é, mas não tem para Windows. A parada é todo mundo comprar um MacBook. Aí vende o Windows que tem, compra um Macão.

**2:54:46** · Brincadeira, cara. Já já eles devem lançar algum simulador de Mac. simulador de Mac não tem, que o Mac é tudo fechado para isso, né? Mas já já eles devem lançar alguma alguma coisa para isso. Já já eles devem, com certeza. Mas olha aqui, ó, a câmera travando, meu meu meu microfone deve estar falhando.

**2:55:09** · O D Maestre, ele também faz isso com no PC da gente, tá?

**2:55:14** · É por isso que tem que ser um MEC potente. Lá já travou tudo.

**2:56:37** · Pronto, cara. Eu tive que fechar o Dmaestre aqui que ele tá com muita, muito terminal rodando e quando eu abro ele, ele roda.

**2:57:24** · Ei, ei, agora voltou, agora voltou. Voltou, voltou, agora voltou, cara.

**2:58:09** · Aí, ó, para quem quer tá querendo usar o demaestre, não fique triste não, porque ele causa isso no computador, tá?

**2:58:14** · Ele tava tentando executar os cloud terminal na parada e que consome memória para caramba. Se você tem muito terminal aberto no seu no seu maestre, cara, consumiu uma memória do meu comp inteiro. Ele atingiu 60 GB de uso de memória aqui para carregar. Para abrir ele é o custo, cara. O dia que eu que eu vou abrir ele aqui, eu tenho que abrir e deixar ele aberto, igual fechei pra live ficar mais leve. Só que na hora que você abre, ele ele é gasta mais memória porque ele carrega todos os terminais que tá juntos e aí ele carrega.

**2:58:45** · Tem 37 terminal aberto. Já travou de novo, ó. Ele nossa jáou meu PC. O mais tá aberto mais. E meu PC ainda tá sofrendo os efeitos colaterais, maestre. Nem tá aberto mais. Pronto. Tá. Vamos acelerar aqui pra gente mostrar o resultado do tino.

**2:59:26** · Vamos ver aqui. Inteligência artificial terminou, tá?

**2:59:34** · Eh, rod agora se deu rode automático. Isso para mim e já deixe no ar automático tudo isso para mim. E só me avisa para eu abrir o HTML.

**3:00:01** · Vamos ver.

**3:00:05** · Já terminou. Vamos ver como é que ficou. Imagina isso no Windows, pô. O Windows não é tão ruim assim, não. Dá para jogar CS melhor do que Windows. Dá para jogar joguinho. Fechar uns trem aqui agora, né, pra gente poder testar o nosso Tino. Já até fechei o meu Tino aqui. Aê, galera. Vamos ver, ó. Conectar VT. Vamos clicar aqui para conectar VT.

**3:00:54** · Vamos conectar aqui no nosso Tino AI.

**3:00:58** · Selecionar.

**3:01:00** · Permitir. OK.

**3:01:03** · Tin AI. Beleza. Tá a mesma coisa de antes, né?

**3:01:11** · Ah, tá. Ele pediu para rodar aqui o dev server de novo. Vamos lá. Ele não tá identificando. Já vi que ele não tá identificando o conectar V. Ah, tá. Não é o VAL, cara. Tava conectando o Tino. Aí não dá, né? V permitir.

**3:01:32** · Beleza.

**3:01:35** · OK.

**3:01:45** · Ah, Serena, vai tomar banho aqui. Abri meu tino, mas não tem nada lá. Tem só o dashboard com o mock.

**3:01:58** · Cadê as novidades?

**3:02:01** · Rod play aí para você ver.

**3:02:06** · Beleza, vamos ver.

**3:02:10** · Acho que agora falta ele alimentar, né, essa área aqui, atualizar tudo para ficar belezura. PS quando abro sem conectar V, tem conectar V, ó, tem tudo lá. Quando conecto o Vult, tudo some. Então aqui, ó, ele encontrou. Quer rodar aqui, ó. Isso aqui já L já é a IA acessando via modo autônomo. Cloud manentra em GA.

**3:03:01** · Por que importa para você? Você está construindo o Tino usando o cloud code como backend de skills e subagentes.

**3:03:06** · Manejo audientes resolve nativamente orquestração e tr state. Então olha aqui, ele trouxe uma novidade, botou uma nova, uma nota 9.4, trouxe um motivo do porque que essa novidade faz sentido para mim e colocou aqui como foca, tá? E colocou aqui um insight, você está construindo tino, tal, tal tal tal, tal, tal, tal, tá?

**3:03:27** · Eh, cloud agents SDK 1.0 estável SDK, side beta, hooks, custom tools, permission estabilizados. Você marcou isso como foco de esto, de estudo atual. Considerar versel workflow de kit chega em GA.

**3:03:43** · Workflows duráveis com pavos resum retrice stage alternativas ao BQ MQ tentou no Tomic. Ó, ele pegou o projeto do Tomic. Cara, seu Valt registra tentativa frustrada com Bull MK no Tomix CRM em março. Olha isso aqui. Pegou memória de outro projeto no cara. Isso aqui vai ficar nossa mano cara. A gente com obsidian soluções com obsidian assim de cloud code usando o obsidian como memória. \[ \_\_ \] merda, cara. O obsidian ele vai.

**3:04:13** · Isso aqui é surreal. Surreal. Ele pegou coisa de outro projeto, viu que tentativas, mano. Ele literalmente pegou uma coisa que eu tinha tentado fazer no Tomic há muito tempo atrás, ó lá em março, e trouxe uma novidade. Olha aqui, ele pegou o contexto de uma novidade muito antiga minha lá atrás do Tomic. E com base nisso, ele falou assim, ó, lançou uma coisa que faz sentido, mano.

**3:04:41** · Isso aqui é muito além de só trazer novidades, cara. É um oráculo mesmo, é um mentor, é um é um parceiro, cara. Tipo assim, mano, tá aqui, ó. Você tá procurando solução para isso, tá aqui. Nossa, eu já sei, já vou muito além disso aqui, cara. Começar a criar um oráculo do obsidian.

**3:04:59** · Tipo assim, ó, eu vi ali que você tá pesquisando sobre tal coisa, tá aqui esse insite, ó, ó. Tá aqui. Resolvedor de problema. Resolvedor de problema. Resolvedor de problema. Você você enfrentou tal problema, tá aqui a solução. Você tá precisando disso. Tá aqui a solução. É aqui, ó. É um garçom. Garç de soluções context engineering spec 1 v1 é publicada do lang chain.

**3:05:25** · Ó, já mudou as notas porque agora eu conectei o VT, né?

**3:05:30** · Provavelmente ele tá, ele tá trabalhando aqui. Mudou as notas.

**3:05:35** · Ignorar por hora.

**3:05:38** · Vale item. Deixa eu ver que que tá fazendo. Tá, funcionou. Agora deixa buscar novidades reais. Ah, tá. É porque ali era mock. Era real, mas era mock. Agora deixa eu conectar o VT.

**3:05:52** · Vamos ver aqui.

**3:05:59** · Não, ainda não foi. O o que tá com VD conectado. Ele não tá pegando, ele tá pegando só Tá. Não tem funcionando. Funcionando. Conecta um VT pra você ver. Tá funcionando não, cara. Tô te falando. Tá insistindo que tá funcionando. Não tá. Ele funciona sem. Ó lá, reconectar. Permitir em todos os acessos. Ó lá. Quando eu permito, ele somem.

**3:06:44** · Cara, já abri aqui o dev server com meu VT conectado, ele não carrega. Tá bacana, mas tem bug. PS é PS tem a pasta tino. Sim. E outra, o V tem toda uma estrutura de pastas e ele tá pegando o contexto dela. Beleza. E agora é corrigir os bugzinos que vai dando.

**3:07:46** · Beleza, agora deixa ele corrigir aqui. Só que se a gente desconectar, acho que é aqui, não tem como desconectar. A gente tem que colocar aqui, ó, tino setup também.

**3:08:18** · Interessante. Já tem a skill do Tino, né?

**3:08:22** · Aqui a gente tinha feito do do Andre Carpate, aquela atividade com eu tinha mencionado para pro mago aqui no chat. Ele tá fazendo, eu dei o exemplo, eu vou, na verdade, dar um clear aqui, ó. Vou continuar com isso não. Eu vou acionar aqui, ó. Tinol. Acho que não carrega o tino aqui ainda. Deixa eu ver aqui, ó. Dá um reload.

**3:08:51** · Reload plugins.

**3:08:54** · Tino setup. É, o Tino ainda não carrega. Temos skills do projeto Tino no PC, mas ele não carrega aqui. Eh, corrija isso, por favor. De forma 100% autônoma. O Tino só tá carregando dentro da própria pasta do tino. Vamos corrigir isso aqui, ó. Aqui carrega o no setup.

**3:09:30** · Tem tino refresh, tino dipino profile r um sig complet refresh do tinc fontes aqui. Novidade, tá? Então tino refresh ele vai ser o responsável por trazer as notícias, né? fazer o refresh de notícias e tudo mais. O barraino setup, ele tem que tá acessível em qualquer projeto, tem que tá acessível global global no PC. Então temos que alterar isso aqui, ó. O barratino só funciona aqui no diretório diretório do Tino.

**3:10:07** · Tem que funcionar global no PC do usuário em qualquer projeto. Não tá funcionando ainda. Não está funcionando ainda quando temos o Obsidian V. Mas eu já vou resolver isso agora. PET absoluto é barra users barrael meu gaco barra documents barra obsidian

**3:11:14** · C inter beleza sem links. Aí vem as correçõezinhas, né, cara? Aí agora a gente tem que ir falando. E até agora não tem nenhum comando muito técnico, tá? Só falei que a skill não tá funcionando ali dentro. Ó, trouxe aqui as correções, já testei aqui e com Obsidian V carregado, ele não abre nada.

**3:12:07** · Yes. Proceed.

**3:12:37** · Lá. Ele sem o Obsidian V conectado, ele carrega normalzinho com o V conectado. Não, PS. Será que ele quer que eu conecte na pasta?

**3:13:02** · Vou gravar um áudio que eu já peguei. O que que ele pode estar fazendo, cara? arquitetura é o seguinte, quando eu conecto o Obsidian V, ele tem que ler eh o Obsidian completo, justamente para poder usar como referência os documentos que tem dentro dele e tals. Será que quando eu seleciono o obsidian volt raiz e dentro dele tem a pasta t, ele não identifica nada porque ele tá usando somente a pasta tino do obsidian para

**3:13:29** · usar como referência, porque aí não faz sentido, porque o propósito ele é justamente pegar arquivos que já existem, que já foram acumulados ao longo de muito tempo e etc para ele poder usar como referência. Se ele depende de uma pasta tino nova que vai ser criada no momento para isso, não faz sentido nenhum essa solução. Ele tem que usar o obszíndia da pessoa que já existe, já é alimentado com as referências para poder fazer as avaliações e tudo mais. Então tem algum erro aí nessa parte, cara? Porque realmente quando eu conecto o obsidian, ele não tá lendo nada, ele simplesmente reseta tudo lá e apaga tudo no painel.

**3:14:01** · Agora, se eu não tenho obsidian ele mostra tudo normal. Pronto, agora ele vai funcionar. A

**3:15:00** · Eu quero rodar um comandinho aqui só pra gente finalizar, que é o comando dele rodando o refresh, tá? Eh, pra gente poder mostrar ele sendo carregado e a paradinha funcionando.

**3:15:27** · Agora sim, entendi o ponto central. Tem duas coisas misturadas. arquitetural das sóis ele ali. Ah, não, não, porque ali o VT inteiro é lido pelo Tinor Fred não pelo besto. Teu caso, você conectou, mas nunca rodou o Tin Fred apontando para ele. Então, novidades está vazio de parece que apagou tudo. Tá, entendi.

**3:15:50** · Tá boa, boa. Então é falta de configuração minha, mas ele tinha que ter me orientado, né?

**3:15:55** · Tive que ter me orientado. Response time out. Tá. Beleza. Vamos finalizar esse projeto aqui também. Beleza. Aqui vai aparecer agora o time no setup. Vamos ver.

**3:16:12** · Reload plugins.

**3:16:15** · Tino setup. Agora apareceu. Tino setup.

**3:16:19** · Agora vamos rodar o Tino Setup no meu obsidian. Como que a gente vai usar o Tino Setup? Você vai abrir no seu terminal a pasta do seu obsidian, que é onde ele vai usar como banco de dados para conhecer sobre você. Cara, alimenta o obsídian de vocês, tá?

**3:16:37** · Vamos colocar aqui.

**3:16:39** · Alimentem esse obsidian de vocês com informações. Vamos rodar aqui o Tin setup. Carregar agora foram 74, DD7.

**3:17:19** · Tá rodando.

**3:17:30** · Agora ele tá rodando o refresh.

**3:17:39** · É, o tem que ter uma skill que lê os docs do meu obsidian para definir o perfil de forma autônoma. Tem dado suficiente para isso lá. Já tá ficando fino, viu?

**3:18:03** · Tá ficando fino. Agora vai. Agora vamos rodar aqui um clear. Reload plugins. Clear de novo. E agora sim a gente roda o tino setup dentro da nos do nosso obsidian. Vou conduzir a inicialização do tino. Primeiro, preciso confirmar o caminho do Valt.

**3:18:52** · Hum.

**3:18:54** · Isso mesmo.

**3:19:01** · Me confirma das opções. É, agora vai rodar o scanner, vai fazer o setup. Vamos ver. Tá rodando, ó. Agora já trouxe, hein? Agora trouxe. Só que como ele não tem nada no meu perfil, ele bota tudo como nota seis.

**3:19:30** · Mas já trouxe notícia para caramba, hein?

**3:19:35** · Trouxe notícia para caramba. Ó, framework lapt laptop 13 pro. Ó, artigo, traz o link do artigo, ó. Artículo URL. \[ \_\_ \] trouxe coisa para \[ \_\_ \] Nossa, irmão. Agora colocar uma rotininha do cloud para rodar isso aqui.

**3:19:58** · Eu vou usar essa solução para mim, hein?

**3:20:01** · Meteorí recência baseada em meteorístico. Tal tal tal. Tá, precisa trazer texto real da IA aqui ainda. Está melhorando, tá indo.

**3:20:24** · E a solução da Fluindo. Você viu, ó?

**3:20:26** · trouxe as novidades, linkou tudo. Enquanto isso, vamos vendo. Ele tá trabalhando ali, ó. Esse por importa para você precisa vir com texto da IA, né? Deixa eu ver se o favoritar funciona. Funciona. Certeiro errou. Ah, aqui, ó. Certeiro errou. Boa. Abrir fonte.

**3:20:57** · Ah, ó, ele abre a fonte já. No cara, aí é top, hein?

**3:21:04** · Call.com.

**3:21:09** · Vamos ver aqui. C. Openource edition call.com.

**3:21:19** · News top.

**3:21:22** · Meta capture. Employ mouse movimentas.

**3:21:25** · Maus movimentos.

**3:21:27** · Ô, cara, muita novidade no cara, tô gostando. Olha, abrir fonte. Olha isso, irmão. Ele traz as fontes real. Vamos ver a data. Olha a data, 21 de abril, cara. Novidade quentinha. Vamos ver, vamos ver, vamos ver. A meta começará a captar capturar os movimentos de mouse e teclas digitadas pelos funcionários já para usar como dados. Mano, isso aqui para você criar conteúdo, hein? Nossa, jogar isso aqui no Grof OS para criar conteúdo autônomo.

**3:22:03** · \[ \_\_ \] merda.

**3:22:06** · Eu vou ficar com essa solução para mim.

**3:22:09** · Olha, enciclopédia britânica.

**3:22:14** · Que que é isso aqui da enciclopédia? A estrutura de Hum. Hum. Ó, encontrou uma novidade aqui, ó. A estrou uma enciclopédia britânica.

**3:22:30** · Contribuitors request blocked.

**3:22:37** · Ah, mas encontrou, ó, toda enciclopédia britânica, mapa aí completa dela, ó. trouxe aqui o hack da da Versel Versel Bratch ou Alt supply train attack trouxe aqui, ó. Realmente uma notícia recente que tá circulando direto aqui. Muito bom, cara. Agora é só ir atualizar o nosso perfil ali. E nós temos o tino rodando.

**3:23:14** · E vamos rodar isso aqui, tá?

**3:23:20** · Agora que que eu vou fazer? Eu vou abrir entre um outro arquivo. Vamos colocar aqui CD eh documentos. Vou colocar aqui, ó. E será que o Tá aqui, ócational team? Beleza, tá aqui dentro. Vamos abre o cloud dentro do educacional team. Eu vou fazer o seguinte.

**3:23:46** · Content factory.

**3:23:49** · Content factory.

**3:23:55** · Beleza, criei esse projeto da aula aqui. Esse é o git hub que quero entregar. Vou pegar aqui meu GitHub. E vou inventar um link aqui inicialmente porque ainda não tá no GitHub, mas eu já vou colocar CRM. Vou colocar aqui, ó, Tino AI. Para quem está ao vivo na aula, vou liberar acesso a esse GitHub. Crie o material grátis.

**3:24:43** · Então aqui eu vou usar o meu contentory, que é um criador de conteúdos da nossa página automática do da da do Automatic Labs, para vocês pegarem acesso ao GitHub. Enquanto eu vou fazendo o nosso processo, já tá ficando pronto, tá? Já tá ficando tudo pronto aqui para uma próxima aula. Isso aqui já vai est no grau.

**3:25:07** · 70 novidades ranqueadas. Olha, cara, como ficou, cara. Olha, cara. Nossa, irmão. Olí, ó. Agora o bagulho ficou doido. Você está em, mano, um painel de novidades automáticas. Tome, tome notícias do mundo. Tome o que que tá acontecendo no mercado. Tome fontes para conteúdo para você. Os 39 guerreiros que ficaram na live até o final vão receber isso aqui. Lindeza, lindeza. Ó, você está em dia. 17 novidades merecem ter foco hoje de 71 analisadas.

**3:25:42** · Irmão, todo dia você vai lá, dá um chino refresh, pronto. Só isso. Só isso. Focar hoje cloud manager engent. Tá aqui, ó. Nota 10 para mim. Trelis AI is riding. Vamos, vamos colocar aqui um tradutão.

**3:26:00** · Tradução.

**3:26:02** · Está contratando engenheiros para construir agente de autoaperfeiçoamento. É, vamos ver se traz motivo. Mete orígico, tá? O M ainda tá origístico. Vamos colocar aqui e que ele ainda não tá gerando. Eu vou corrigir isso depois, tá? Eu vou deixar isso aqui, vou corrigir isso depois. Vou deixar essa print aqui. Vou pedir fazer o seguinte. Agora crie o projeto no GitHub. Escreva o Redm com tutorial.

**3:26:37** · Tutorial para galera baixar para galera clonar e configurar. Crie uma página HTML com tutorial de uso dentro do próprio Tino EI. A pasta vai chamar Tino AI no GitHub. Faça tudo de forma 100% autônoma.

**3:27:06** · Pronto, vai subir pro GitHub o projeto agora para que vocês possam baixar e vocês vão poder ter isso aí aqui, ó. Vocês vão poder ter isso aqui no PC de vocês. Olha aqui, cara. Trouxe novidades reais. Ah, Rafa, pegou coisa aí, moque? Pegou coisa falsa. Sei se vocês não estão pensando isso, mas eu preciso quebrar as objeções. Se puder vir. Vamos abrir a fonte aqui, ó. Cliquei aqui em abrir fonte. Pegou aqui, ó. Tralizi, direto.

**3:27:37** · Vamos ver a data de postagem. Ã, aqui, ó, não tem como ver a data de post dessa aqui, mas enfim. É uma vaga para receber de 100 a 225.000. Cara, buscou uma vaga para nós aqui, ó. Quem quiser se inscrever para essa vaga, 100 a 120 a ó por ano.

**3:28:01** · Tá aí, ó.

**3:28:04** · Eh, mostrar HN da Emons. Mudamos de foco de agente construção de limpeza. Vamos ver. Agent work. Olha, trouxe um frame. Nossa, cara, olha isso aqui, cara. Isso aqui. Nossa, que maravilha irmão. Há quase dois anos estamos desenvolvendo o Charlie, um agente de codificação autônomo baseado em nuvem e focado principalmente em desenvolvimentos em Type Script. Durante esse período a explosão de crescimento, desenvolvimento e a gente superou até mesmo nossas previsões inicialmente muito otimistas.

**3:28:37** · Trouxe aqui um artigo para você ler. Pô, cara, tá aqui uma coisa útil para você, irmão. Olha isso aqui, cara. Olha isso aqui, irmão. Nossa, eu tô de cara, bicho. A solução ficou top, hein? Mundo revela o futuro. Aproveite a evolução para criar a gente previsão do futuro.

**3:28:53** · Cara, você ficar sempre antenado com coisa que realmente faz sentido para você. Olha, isso aqui, ele já trouxe nota com base no que no que faz sentido ou não para mim, ó. Violação de segurança da Versel, tá? Ó, tem muita coisa para otimizar. Por exemplo, eu acho que essa violação de segurança da Versel seria útil porque o o Tomic usa Versel. Então, seria interessante ele já ver que eu tenho projeto do Tomic no meu PC e que esse projeto usa Versel e que isso seria relevante para mim porque eu posso ser rafetado.

**3:29:25** · Então isso aqui seria teria que ser nota 10. Então tem que ter alguma melhoria nesse prompt, alguma coisa dele. Mas tá bom, tá bom. Tá, colocou aqui bastante coisa, ó. Mundo revela otimização, otimização de elos fracos para raciocínio, integração de gra. Mano, tem muita coisa aqui que eu mesmo vou consumir. E olha, é notícia fresquinha, mano. Tudo de hoje. Olha aqui, ó. 17 de abril, revisado dia 20 de abril de 2026.

**3:30:01** · Artigo no archive, que é um dos melhores sites de artigos que existe. Olha isso aqui, cara.

**3:30:07** · Mano, nossa, isso aqui para você rodar com Iá, para você colocar para cá, para lá fazer, mano. Dá para você fazer muita coisa com isso aqui, muita coisa mesmo, tá? É, é aproveitar isso aqui e utilizar isso aqui para eh seria top. Aí tem, mano, isso aqui foi uma coisa que eu fiz durante a aula com poucos prompts, né, sem o meu multiterminal. Agora eu já tenho várias melhorias que eu vou colocar. Eu vou instalar um método de rotina nele para ele trabalhar de forma automática de três em 3 horas. 4 e 4 horas ele se atualiza.

**3:30:39** · Vou colocar ele para melhorar um pouco essa parada de notas, de ler mais o que que eu pegar mais contexto do meu computador em geral, dos projetos que eu tenho, para ele poder eh assumir melhor as notícias.

**3:30:53** · Vou colocar um mecanismo onde se eu clicar aqui, ó, aprenda com esse artigo, ele vai alimentar meu obsidian. Por exemplo, eu posso chegar aqui, ó, favorito, por exemplo, favorito, otimização de elos fracos, raciocínio, coloco em favorito e mando aqui uma um comando para ele alimentar meu obsidian com isso. Pronto. Então, tipo assim, ele vai pegar essa fonte de notícia e vai alimentar meu obsidian com essa fonte, mas uma dessas coisas que eu vou colocar, tudo isso vai ser atualizado de forma autônoma lá no GitHub.

**3:31:23** · E quem que digita um aí, quem vai querer contribuir com esse projeto, ó, criou uma pasta de tutorial, cara. Olha aqui, criou já o tutorial do Tino, irmão. Ó, Clone, primeiro uso, Tino Setup, Tino refresh, dashboard conectar VT. Como o ranking funciona? Olha isso aqui, cara. Irmão, isso aqui é a solução nível parado de pegar eh 1000 estrelas, 2000 estrelas no GitHub, tá? Olha isso aqui.

**3:31:59** · Fact, mano. Eu vou publicar essa página na web. Eu vou deixar esse aqui vai ser o o o projeto do Tino. Vai ser publicado na web. Eu vou publicar na web essa página aqui com esse tutorial de uso e tals. Um curador de novidade que roda 100% da sua máquina, lê seu VT obsidian e te mostra o que realmente importa pro teu momento hoje. Ainda tá para trazer mais coisa. Treina seu obsidian, cria conhecimento, treina sua IA, atualiza sua IA para tá, nossa, tem muita coisa que dá para fazer com esse Tino aqui ainda, tá?

**3:32:26** · Imagina só, cara, ele tá sempre antenado no mundo, se atualizando, sabendo o que que tá no momento, os os novos, as novas descobertas, pesquisas, protocolos que foram desenvolvido e sempre manter até o seu próprio cloud code atualizado. O seu cloud code pode utilizar o que foi colocado no seu obsidiano.

**3:32:45** · E, tipo assim, você vai desenvolver uma coisa nova, ele vê que tem uma arquitetura nova que pode ser muito melhor pro seu software. Mano, isso aqui é literalmente um oráculo para te manter no futuro. Sempre atualizado, cara.

**3:32:57** · Nossa, irmão.

**3:33:00** · Cara, tá lindo isso aqui. Lindo, lindo, lindo. Tá, agora vamos ver aqui, ó.

**3:33:05** · Vamos voltar.

**3:33:07** · A gente tem aqui a parte do tutorial.

**3:33:11** · Configuração. Beleza. Configuração.

**3:33:13** · Comando refresh. Tá. Tá. E falta melhorar tutorial novo. Beleza, Git Clone. Ótimo. Agora falta melhorar isso que ele tá com mete aurístico. Não quero meturco, eu quero m real. Ele tá com um moque no porque importa para você.

**3:33:55** · Quero dados reais.

**3:34:00** · Já vou até colocar aqui algumas tarefas para eu executar. colocar aqui eh melhorar a avaliação dos artigos. categorizar melhor eh possibilidade de enviar comandos para aprendizado no Obsidian com o que veio das novidades.

**3:34:46** · Cloud Code.

**3:34:48** · Usa isso para usa isso para se melhorar.

**3:34:57** · Pronto. Tá aqui, ó. Tem muita coisa que dá pra gente fazer para melhorar ainda, hein. Aí, ó. Tino AI já tá no ar, ó. Já tá no GitHub. Tino AI. Beleza?

**3:35:08** · Tá aqui.

**3:35:11** · Aí para vocês pegarem o conteinho mais fácil, vou fazer você. É muito longo. Use o material como referência. Isso mesmo, só ele três.

**3:35:40** · Isso mesmo. Pronto, ele já vai criar a página aqui, cara. Para contribuir tem no próprio GitHub, tá?

**3:36:03** · Contribuindo porquest são bem-vindos. Fluxo sugerido. Abraço de primeiro. Se não for, se for algo não trivial, quero discutir o desenho antes de você investir tempo. Fork mais branch, tá? Pede para te explicar o que que é isso aqui, ó. Pede para te explicar. Quer contribuir, coloca aqui, ó. Aí você pode contribuir com esse projeto.

**3:36:26** · Para você contribuir, você tem que clonar o projeto, né? Eh, pedir um forque dessa desse projeto, abrir um fork, forcar esse projeto no seu GitHub, tá? Para você forcar esse projeto, você vai aqui em fork, tá?

**3:36:44** · E aí você pode criar um fork, ó. Então, como criar um fork para poder contribuir? dentro do GitHub vai ter esse botão fork e aí vai ter aqui, ó, onde você quer selecionar o fork. Você cria aqui, ó, create a fork. E aí com esse fork você consegue e contribuir e fazer por requests. Beleza? Vou fazer depois uma aula melhor sobre isso.

**3:37:13** · E aqui tem todo, olha aqui, cara, criou o documento completo, o GitHub, explicando como é que funciona, como clonar. O que o instal SH faz? Tudo. Primeiro uso. Leiam aqui, ó. Leiam aqui. Já criou tudo. Olha aqui, cara. Subiu no GitHub.

**3:37:27** · Tá publicado.

**3:37:29** · Painelzinho funcional, tutorial bonitão. Eu achei bonitão, tá? Gostei. De 0 a5 eu daria cinco em design. Como tino funciona. Pré-requisitos, instalação em quatro passos. Cara, muito bom.

**3:37:46** · O painelzinho aqui funcional mesmo, tá muito bacana, tem muita coisa para melhorar, obviamente, e tá excelente. Beleza, meus magos?

**3:37:59** · Essa foi a aula de hoje, tá? Vou colocar o material do Tudo isso vai pra comunidade. Se você ah, se você é da nossa comunidade paga, todo esse material vai lá para dentro. O material da aula passada já tá lá dentro. E essa gravação fica no ar por 24 horas, beleza? Quer continuar tendo acesso a isso, acesso aos projetos, se você perdeu, eh, e tudo mais, meu mago, entra pra nossa comunidade que todos esses projetos vão ficar acumulados lá.

**3:38:27** · Por exemplo, você pode não, você pode ter pego o de hoje, mas você pode esquecer o de amanhã, o depois, daqui um mês. Vai ter vários projetos como esses.

**3:38:34** · Então, se quer continuar tendo acesso a todos os projetos que vão sendo acumulados, entra paraa nossa comunidade paga, onde lá dentro a gente vai ter todos esses obsidians, ó, esses notions, esses githubs, projetos para você contribuir e tudo mais, projeto de comunidade que eh eh você vai poder fazer parte disso, né? ter acesso aos cursos, gravações e tudo mais. O link tá aqui na descrição, beleza?

**3:39:00** · Colocar aqui, ó. Ah, tem mais um link do Notion da aula.

**3:39:05** · Depois disso, confirmo.

**3:39:10** · OK. Tá. Então, cara, chega mais com nós aí. Chega mais. Cheguei agora. Fala, Rafa. Quem é Davi tá ali, você tem acesso a essas aulas do cloud mais obsidian ou materiais relacionados? As aulas, sim. Tá. os materiais e tudo mais. A gente tem a extensão que a gente lançou de Open Code Comunitário, um projeto específico, fora dessa da galera do do se você é do Vitalista tem acesso às aos cursos, aulas e tudo mais. Mas esse projeto Open Code Comunitário que a gente cria código, compartilha para vocês poderem contribuir e tudo mais, ele é um projeto à parte, tá?

**3:39:41** · E aí você pode pegar, chamar a Gabi no WhatsApp aqui que a gente tá com uma promoção. Até te mandar o link aqui, ó, se você quiser chamar ela, tá? 5531 97353.

**3:39:56** · E aí você pode ter acesso a todos esses projetos. Já criamos um painel com James, criamos o Tino Ai aqui hoje, tá?

**3:40:03** · Estamos criando bastante coisa top e o bichinho tá insano, tá? Tem Grof OS, tem muita coisa. Time de marketing. Esse aqui, pesquisador de novidades. Mano, eu tô apaixonado com esse projetinho aqui, viu? Apaixonado. Bichinho ficou top. Tá.

**3:40:21** · Então é isso.

**3:40:26** · Tino. Pronto.

**3:40:30** · Tino. Ai, tá no ar. Tá pronto, rapaziada. Vamos nessa, tá? Acho que finalizamos.

**3:40:38** · Já tá bem longo o conteúdo de hoje. Já deu aí dá quase 4 horas, tá?

**3:40:44** · Eh, o material tá aqui, ó. Deixa eu pegar. Ah, cara, ten que pedir para ele publicar aqui ainda. O material vai tá aqui. Beleza. Vou mandar aí o link aí no chat.

**3:41:02** · O link tá aí no chat. Todo o material da aula de hoje tá nesse link aqui do chat, tá? Se você abrir e der página 404, é porque a IA tá publicando ainda, mas ela vai publicar nesse link. Só salva o link, tá? Tá dando aí, ó, 4, vai dar que o conteúdo não existe, mas fica tranquilo que já já ele vai aparecer lá.

**3:41:19** · Então, pega esse link aí que eu mandei aqui no chat, tá fixado aí para vocês, vocês vão ter acesso ao GitHub, ao código, tudo aí dentro, tá? Aí a já tá programando, já tá criando tudo aqui e vai est disponível pr vocês, beleza?

**3:41:36** · Cara, tô cansado para caramba. Vocês vê que eu fico até mais lento, né?

**3:41:41** · Na aula de amanhã, eu vou ensinar para vocês sobre skills, MCPs, plugins. Nós vamos explorar outras paradas assim mais profundamente. Então vem amanhã também, tá? Amanhã nós vamos avançar sobre skill, MCP, plugins para você turbinar seu cloud code, como deixar seu cloud code mais turbinado, como você deixar seu cloud code mais econômico, mais veloz, enfim, como você turbinar seu cloud code. Esse é o tema de amanhã, beleza? E aí a gente vai usar esses projetos na prática aí como referência, beleza? Então, top.

**3:42:17** · E só antes da gente finalizar, vamos abrir aqui a página só para vocês verem, ó. Cara, aqui a IA tá ajudando em muita coisa, ó. Desbloqueando o conteúdo. Eu já tenho 45 moedinhas. Tá aqui, ó.

**3:42:29** · Criou o material já para vocês. Pegou o meu o material do meu Notion, criou todo o material, já entregue, já com sisteminha de moeda, tá?

**3:42:44** · E aqui agora vocês podem pegar o repo do Tino, o Notion. Eu vou pegar o contato de vocês com essa transmissão aqui, vocês ganham moedinha e vocês têm acesso ao marketplace com diversos conteúdos de aulas passadas, tá? Ó, desbloqueado, desbloqueado, 15 moedas. E aí você pode desbloquear esses conteúdos aqui, tá?

**3:43:07** · Free content marketplace.

## 🌉 Conexões

- [[wiki/concepts/segundo-cerebro]] — Conceito de segundo cérebro no Obsidian
- [[wiki/concepts/llm-wiki-pattern]] — Padrão LLM Wiki para construção de knowledge base
- [[wiki/concepts/karpathy-llm-wiki]] — Andrew Karpathy e o método de construir wiki com LLMs
- [[Inteligência Artificial]] — IA aplicada a workflows e automações

**3:43:15** · E aí vai. Beleza, estamos junto.