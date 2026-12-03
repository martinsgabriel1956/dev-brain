# API REST com Express

Olá, voltamos com um curso de JavaScript Ninja, meu nome [é] Fernando Daciuk. E agora nós vamos ver como é que a gente monta a nossa API.

Bom, a gente viu na última aula, então, no último vídeo, você viu uma definição do que eu quero e achei piada. Um detalhe que eu não mostrei foi como instalar o nodemon. Nunca falei sobre ele, né, não? Como é que você instala?

## Instalando o nodemon e o Express

Se você tiver no Windows, eu realmente você vai utilizar `npm install nodemon -g` para instalar globalmente. No vídeo montado com o mouse instalado, ele já instalou esse npm pra gente. Então, você já vai ter o npm instalado. Você consegue estar no G1. Se você estiver usando Linux, provavelmente vai precisar utilizar o sudo, porque ele vai precisar de permissão de administrador para instalá-lo, de demo pra você.

Ok, tendo o nodemon instalado, a gente já pode começar a criar nossa aplicação. Então você já pode mudar de ideia e deixá-lo ouvindo ali até o início, que a cada alteração que você fizer, olha só, ele vai executar novamente, sabendo que ele derrubou o servidor. Ele limpa, derruba e sobe novamente o servidor. Ele faz o restart das alterações e faz mal estar aqui no servidor; depois as suas alterações sobem novamente o servidor, está?

Então, como a gente vai fazer o que precisa pra começar, que precisa de alguns módulos, vou me derrubar o servidor aqui apertando Ctrl+C. Você derrubou o servidor.

Então, vamos lá: o cliente vai precisar, pra utilizar o Express, primeiramente o Express. Então a gente vai instalar ele no local com `npm install --save express`. O `--save` que deu aqui ataque nosso `package.json` estar em branco. Só coloca o objeto em branco no teu `package.json` optar por ele funcionar corretamente, porque isso não vai dar problema na hora de instalar os pacotes. Deixa só um objeto em branco assim, por enquanto.

Você pode executar o `npm install --save express`, usando `--save`, bem, porque o `--save` é para ele poder salvar no `package.json` a informação da dependência. Avisa que ele criou automaticamente o que já, já criou uma informação de... e criou, de, colocou a versão do Express aqui.

Ok, instalado o Express, agora vai começar a utilizar ele. Podemos já `nodemon index.js` e beleza.

## Primeira rota com app.get

Agora, no nosso ponto JS aqui, na nossa frente, se vê que ele criou uma pastinha chamada `node_modules`, que é onde ficam todos os módulos quando você instala através do npm, e tem aqui o módulo Express.

Então, vamos lá. Aqui, `index.js`, dentro de chip e Pichai, vai fazer o que eu sei. É importante colocar no Node também? O Node não tem problema de criar variáveis globais, então a gente não precisa utilizar IIFE, onde está, no Node, de não existir. Existe até o escopo global, só que para alguma coisa ficar no escopo global você precisa forçar. Então, da forma como escreve código normalmente, não precisa utilizar. Aí é só editar no front sem que você precise utilizar.

Então, vamos lá: a gente vai criar aqui uma variável `express`, que vai receber esse processo. E qual é o método? É uma função do Node, que já que demitiu uma vez que ele possui aqui mesmo, que funcionou do lado do servidor. Você vai utilizar o `require`, que ele vai fazer, ele vai requisitar uma... ele vai requisitar o arquivo.

Basicamente, quando você utiliza um nome que `express`, sem passar nada na frente, só no momento `express`, o que ele não vai fazer: ele vai procurá-la na pasta `node_modules`, se tem um diretório chamado `express`, e dentro do diretório que para ele existe um arquivo `index.js`, e esse arquivo aqui, na verdade, que está sendo incluído quando a gente chama o Express, só para você entender o que vai ser feito. Espécie.

A gente vai criar o nosso `app`, que é o que `express` executado, basicamente executável. `express` que está aqui, para fazer `.get`. O método GET significa: quando eu receber uma requisição GET, não é aquele que eu passo aqui, então, na barra, que é a raiz, que ele vai executar essa função de callback. Essa função de callback, que recebe dois parâmetros, que ela: request e o response. Request: quais são os dados que vêm lá do front. Quando você requisitou essa URL, e o response, a resposta que você vai devolver para o servidor.

Normalmente, isso aqui fica abreviado para `req` e `res`, só para não precisar escrever isso, request e response. Já comentei várias vezes que não é legal abreviar o nome de variáveis, mas como no Node é padrão esses nomes, `req` e `res`, abrir, fica fácil entender o que eles estão: sempre request e response. Eles vão estar sempre baseados em alguma rota. Então, essa rota, a URL do servidor que a gente vai utilizar, vai sempre ter uma resposta.

É basicamente como a gente vai fazer para mandar uma resposta lá. Então, digamos que cada vez que acessa a URL barra através do método GET. O método GET, método GET... novamente, ele é acessado através da web, e ele é tudo que você acessa através da web, e ele... ele manda uma requisição para o servidor. Quando você acessa, por exemplo, a google.com.br, o Google está recebendo uma requisição GET. Então, sempre que você cria, sempre que você acessa uma URL através da rede do browser, você está enviando uma requisição.

Por isso que a gente vai utilizar o `app.get` barra. Ou seja, quando você acessar a raiz da nossa aplicação, então quem te vai fazer: respondo sempre que `response.`, que a gente vai mandar uma resposta boa. Muita gente vai só responder o volume, que eu poderia responder com um nome, por exemplo. Ele vai criar o HTML lá da minha, meu HTML, que vai ser carregado para minha... Ok. É basicamente isso aqui que ele vai fazer.

Então, subi do servidor. Aí, o que eu preciso fazer: eu preciso ouvi em alguma porta. Então, `.listen(3000)`. Eu vou ouvir na porta 3 mil. Então, esse servidor, e sempre que eu acessar o localhost, eu estou local, né, localhost 3 mil, 2 pontos 3 mil. Você só pode ter 3 mil que você sai do servidor aqui. E quando você sair isso, ele deve responder com esse órgão onde está. Vão ver como é que isso aqui vai funcionar.

Se eu colocar aqui no browser localhost 3 mil... Olha só, ele trouxe para a gente aqui o nome. E se você vir aqui na aba Network, você vai ver que é feita uma requisição GET. Olha só, no document, tá? Só pra você ver aqui, aqui na aba Net[work] foi feito no localhost, você tem uma requisição GET. O status dessa requisição é 200, ou seja, essa requisição, eu consegui fazer a requisição com sucesso. O tipo da requisição é um documento, que mostra o tamanho e o tempo que ele demorou pra carregar, mas basicamente era só o que eu tinha falado sobre o método GET, sobre o verbo GET: quando, antigo, quando você acessa a URL, essa URL, ele é acessado através do método GET.

Olha que legal, você consegue utilizar dessa forma. E se eu fizer, por exemplo, `app.get` barra users? Aí eu consigo acessar também. Aí o copo responde do ponto seguinte: se eu passar users aqui, significa o quê? Que quando ele executar o código... Olha só, no nosso servidor foi atualizado aqui já, tá.

Se você não estiver usando muitas vezes uma só noite no dia em que aconteceu o teste, vai funcionar da mesma forma, para que a diferença que você tem que dar um Ctrl+C para parar de rodar de novo um `node index`, quando já está à espera de subir o servidor novamente. Executou aqui. Ele vai mostrar aqui barra. Se você colocar aqui barra users, ele vai mostrar o users, que algo que eu fiz aqui e aguardar essa nova rota que eu criei.

Aí, se eu colocar uma rota que não existe, por exemplo, você vai dizer que não existe a rota a você, e ele vai retornar para o status 404, o que significa não encontrado. Status significa not found, não encontrado. Então significa que ele não encontrou esse método... URL, no caso, para barrar você, entendeu?

Como faço? Então, vou deixar o nodemon rodando isso para não precisar ficar atualizando todo o momento. Como faço para voltar a funcionar? Eu vou lá e crio GET barra a voz, request, a response, `res.send` a arroz, ou qualquer coisa que eu quiser enviar, só para saber que eu estou na rota você. Eu vou mandar, então, um arroz pro meu servidor.

Quando eu atualizar aqui... Olha só que ele perdeu o servidor. O `rs` atualizou o servidor para você. Se ele não conseguir atualizar, se ele deu como eu aqui, se eu por acaso não é de modo algum, eu utilizo o `rs`, que ele já atualiza; não precisa derrubar um Ctrl+C fazendo uso de um mundo novo, pode fazer também. Mas só utilizo, rodando `rs`, ele já está no servidor.

Feito isso, ele só arrota arroz, e já está disponível pra gente. Eu consigo utilizar o tempo inteiro. Então, é basicamente funciona uma requisição GET. Quando você faz GET para um servidor, está mais ou menos dessa forma aqui que funciona, assim que o servidor, ele responde uma rota, uma rota GET, está olhando, por exemplo.

## Requisição Ajax do front para a API

Por exemplo, o GET, agora, como é que funcionaria, como aquilo que funciona utilizando, utilizando, por exemplo, a nossa aplicação de end utilizando AJAX? Como é que poderia fazer essa requisição?

Bom, a gente pode abrir aqui o `index.html`. Vou colocar aqui um fragmento só para você saber quem está no front, quem vai adicionar o script `src`, `main.js`. Está na parte dianteira na minha JS, e beleza. Aqui no meu `main.js`, eu vou criar aí é que eu estou no front daqui. Então preciso da IIFE.

Eu vou fazer uma requisição aí já estava XMLHttp... Ajax. Ponto. Então vou abrir a requisição GET para o localhost 3 mil. Certo, aí o usuário deve retornar ao YouTube pra gente do Ajax. Ponto. Então vou mandar os dados. E daí eu vou ficar até que ponto isso lecionando... Tem gente aqui falando, e eu falo isso porque eu estou criando um evento, certo, aqui, e ali é certo que é um evento que vai, que vai vir aqui; ele tem uma resposta de encerramento, se eu precisar.

E aqui dentro eu vou verificar `ajax.readyState`. Então, se `ajax.readyState` igual a quatro e `ajax.status` foram ignorados antes. Se ele for ok, certo, então vou dar um `console.log(ajax.responseText)`.

Então, fiz a minha requisição, já que se aqui usei o método GET, pode requisitar do localhost 3 mil o users, e vou fazer... Vou fazer a busca lá. Vou aguardar o `readyState` quando eu indiquei para o quatro, e quando o status for igual a 200, vou mostrando o console, então, a resposta, está? Isso aqui deveria funcionar para nossa requisição.

Agora eu preciso subir servidor aqui. Vamos subir no servidor diferente. Vou botar aqui de ladinho. Então, tenho aqui um diretório de front-end, que tem o meu index e a pastinha, já está. Eu vou subir do servidor local volto de barra com 9 mil. Então, vou abrir no browser, em abril, no browser. Então, dê aqui front, pra você saber que a minha API, só que a minha aplicação é frontalmente aqui, minha aplicação de back-end, no caso, que está na porta 3 mil, e front-end estava 9 mil.

Você olha só o que aconteceu: ele deu o dizendo que o XMLHttpRequest não pode carregar dados do localhost 3 mil barra users por aqui. Cross origin requests somente são suportados pelo protocolo HTTP, data. Ele está... Ele está dizendo aqui que eu tenho um problema de CORS, que a gente vai ver daqui a pouco como é que trata isso. Esse problema se chama CORS.

É esse o problema, que ele significa: quando você está tentando fazer a requisição de uma origem, por exemplo, eu estou em localhost na porta 9 mil, eu estou tentando acessar uma outra URL, que é o localhost na porta 3 mil. Então, no próximo o vídeo vai ver como é que resolve esse problema de CORS na parte B. Aqui precisa ser resolvido no back-end, e back-end que vai dizer: ah, esse cara pode fazer a requisição pra mim ou não. No próximo vídeo, íntimo vai ver como é que funciona isso.
