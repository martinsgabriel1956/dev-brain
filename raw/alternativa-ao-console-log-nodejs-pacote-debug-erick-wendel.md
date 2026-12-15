# Alternativa ao console.log no Node.js: o pacote debug

Oi, e aí, beleza? Eu sou Erick Wendel e o vídeo de hoje é uma série de dicas para evitar que você deixa o seu console todo poluído com um monte de informações desnecessárias. Para mim usar console.log.

Já se perguntou o motivo de não tem nenhum console.log de módulos externos? Como é que [o] Express ou qualquer outra biblioteca no Node.js... será que essa galera não usa logs para debugar as aplicações, ou será que eles fazem de outra forma?

A função console.log, além de poluir todo o seu sistema conforme o sistema vai crescendo, é também uma função bloqueante. Isso significa que cada console que você chamar vai ser impresso de forma síncrona. Isso pode acarretar em funções mais lentas e demorar mais para responder aos seus clientes, só frente pelo óbvio, principalmente quando você usa a ferramenta de terceiro para formatar o seu código e imprimir de uma forma mais bonita no seu terminal.

Ô, Erick, então agora ferrou, hein? Como é que eu vou visualizar os logs do console?

Galera, tenho muito [a] agradecer a todo o apoio de vocês. Nós conquistamos os primeiros mil inscritos em apenas um mês de canal, uma marca simplesmente incrível. Então eu peço que você continue compartilhando esses vídeos em seus grupos de programação, seja no Telegram, no Facebook ou até para seus amigos no WhatsApp. Aí, se você é novo aqui no canal, bora se inscrever, que tem muito conteúdo chegando aí.

O outro assunto: eu quero a sua sugestão de conteúdo para os próximos vídeos. Então comenta aqui embaixo que você quer ver nas próximas aulas, até os próximos vídeos. Pode ser técnico, pode ser de carreira ou até curiosidades. Manda ver.

Antes de continuar a nossa linha de raciocínio, é importante frisar que esse vídeo não é sobre estratégia de log. Meu foco [é] te mostrar uma alternativa de console.log que vem sido usado em todos os pacotes npm.

## Vendo os logs internos do Express com DEBUG

Então, beleza. Eu tô partindo numa pasta vazia para te mostrar. Todos os exemplos estão dentro dessa pasta vazia. Vamos primeiro criar uma pasta, vou chamar de express api, e dentro dela vou inicializar um projeto Node.js. Em seguida eu vou instalar o Express como dependência para nós visualizarmos esses logs. Como já... E dentro dele eu vou colocar o esforço js, e agora eu só vou criar uma rota vazia para gente ver se funciona.

Bacana. Conhecer mente vamos lá fazer o require do Express. Primeiro, crio uma rota vazia e nós só vamos retornar um hello world aí para ele. Feito isso, vamos dar o listen e vamos ver agora o que que têm nessa, nesse endpoint.

Beleza, rodei Node.js e aparentemente tá funcionando. Legal. Eu coloquei até aqui uma query string para visualizar se o nome assim certinho. Então, beleza. Porque coloquei essa query string? [Para a] gente usar ela para todos os dias depois. Eu quero logar conforme for chegando esse sequências com esse parâmetro.

Ah, beleza. Então, o que que acontece se eu colocar DEBUG e essa flag e rodar da mesma forma, mas setar uma variável de ambiente? Olha que legal: ele apareceu todos os logs internos do Express e logs internos do Node.js. E se eu rodar, olha que lindo: ele já logou para mim tudo que veio na rota e já logou para mim quais são os dados que ele está trafegando dentro do Express, somente setando uma variável.

Então eles não usam console.log, mas eles usam biblioteca chamada debug, que [a gente] já vai dar uma olhada. Mas é isso que é usado para poder fazer o logging na hora certa.

Beleza, o que que eu vou fazer? Vamos dar uma olhada no package-lock. Você dá uma Control F no debug, a gente pode ver que ele é uma dependência que foi instalado no Express. Então eu não precisei instalar esse pacote, ele já veio no Express como default. Se você quiser instalar numa aplicação Node vazia, seja um programa de linha de comando, você precisa instalar o debug para poder funcionar.

## Criando logs customizados com namespaces

Ah, beleza. Se a gente olhar lá, olha que legal, tem aqui todos os pacotes e tudo necessário. Então, que eu vou fazer? Primeiro de tudo, eu vou dar um require nele e eu vou criar um log customizado. Aí eu vou chamar ele de api:main.

E, em seguida, eu vou fazer aqui um middleware e vou fazer com que cada requisição que chegar eu logue o que tem no body ou no query, e aí eu mando continuar o processo. Então, bacana. Vou usar o log aqui, só vou falar que foi o request chegado numa data definida, e aí, depois de tudo, eu só chamo next para ele continuar o processo.

Então, beleza. Se eu rodar de novo, não tem diferença no comando agora, mas se eu vou dar um request, olha que lindo: nosso api:main, então, ele já apareceu lá, até [com] uma cor diferenciada.

Então, bacana. Vamos tentar criar um submódulo agora. Vou criar um módulo chamado math, vou copiar e colar aquela primeira linha lá do index.js e eu vou trocar o nome dele para api:math, né, só para a gente entender o porquê que ele definida desse padrão. E, em seguida, eu vou dar um module.exports e vou criar aqui uma função de soma pra somar todos os parâmetros que vierem aqui no meu projeto. Eu não vou dar uma console.log nele. Em seguida, eu vou querer uma reduce para ele somar todos os params que vierem.

Ô, beleza. Eu vou querer aqui dois parâmetros, só para a gente ver como se funciona, então são parafusando donos, e eu vou importar esse módulo que a gente acabou de criar. Então eu vou chamar o result, passa os dois valores. Em seguida, eu só vou dar um return nele para a gente falar que é o valor e o resultado que a gente chamou. E aí eu queria console.log, tava aqui embaixo, eu removi também. Então vamos deixar tudo partir do log que a gente está usando do debug, tá?

## Filtrando por namespace

Ó, chamei o DEBUG com asterisco, significa aqui para mostrar tudo. Ele trouxe lá. Se eu dar um curl, olha que legal: o api:main e o api:math estão exibindo os valores conforme eu queria.

Só que eu vou ter o filtro. Eu vou chamar de DEBUG api asterisco: ele vai mostrar só que tiver na API. E aí, o melhor: se eu quiser ver somente o módulo específico, eu defino só o nome do módulo específico, e aí sim, ele só vai mostrar para mim do math propriamente dita.

Só uma pausa rapidinho no conteúdo: mais um artigo meu saiu lá no freeCodeCamp, que é um dos maiores portais de tutoriais do mundo. Eu vou deixar o link aqui embaixo se quiser dar uma olhada. Tem um conteúdo bem parecido com o vídeo que eu publiquei aqui no canal, mas tem bastante gente falando sono, então não deixa de dar uma conferida. Ah, e se você está curtindo esse conteúdo, não deixa de comentar aqui que tipo de conteúdo você quer ver mais aqui dentro no canal, e não esquece também de deixar o seu like.

## Por que não substituir o console.log global

Eu também escrevi sobre esse conteúdo lá no LinkedIn e muita gente comentou a falando que era bacana, não tinha visto ainda, e algumas pessoas falando: cara, mas e se a gente substituísse o console.log, né, alterar o comportamento do log padrão para ele usar o debug?

Bom, a implementação fica até que bacana, que agora tem um lugar centralizado e ninguém se comprometer performance usando console.log. Geralmente não é legal você substitui comportamento global de aplicações, porque o seu time talvez não fique sabendo dessa alteração. Então, provavelmente, se alguém for chamar o console.log, realmente esperar que fosse somente o console, pode se perder um pouco. Ou pior: você tá substituindo uma função global, e se tiver algum problema de performance nessa função global, você compromete todas suas aplicações dependentes dela.

## Logs em produção: Pino e Winston

O mais correto [é] você usar ferramentas de log para o tipo de log que você queira deixar realmente em produção. O console.log é feito para te ajudar em ambiente de desenvolvimento, mostrar onde tem os seus problemas e até te ajudar encontrar esses problemas.

Então tem alguns pacotes que eu recomendo você usar para casos que você necessite usar logs em produção. O mais veloz da atualidade, que realmente tratando todos os problemas de performance, é o Pino.js. Mas também tem o Winston.js, que te provém uma quantidade imensa de plugin onde você pode fazer a novidade ou no Elasticsearch ou em serviços externos e muito mais.

## Desafio: teste de carga com e sem console.log

E, para fechar, ninguém impede de usar console.log. Se você quiser usar, você pode continuar usando. Mas eu quero fazer um desafio: pega uma aplicação sua que tá rodando e tem várias funções console.log e roda um teste de carga com 300 usuários simultâneos. Depois que você fizer isso, analisa os resultados, remove os consoles.log e faz um mesmo teste com a mesma quantidade de usuários. Você vai ver que o tempo de resposta vai mudar de forma considerável, dependendo da quantidade [de] coisa que você tá logando no seu terminal.

Aí, se você não sabe como fazer isso, eu tenho um vídeo que eu vou deixar o card aqui em cima ensinando quais as ferramentas e como usar essas ferramentas para medir a performance.

Espero que esse conteúdo tenha superado as suas expectativas. Se você chegou até aqui [e] não se inscreveu no canal, se inscreve aqui no canal, que a gente tem conteúdo semanal, tem muita coisa boa chegando. Eu sou Erick Wendel, eu vou ficando por aqui e até o próximo vídeo.
