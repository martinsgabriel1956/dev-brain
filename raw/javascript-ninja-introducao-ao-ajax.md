# Introdução ao Ajax: o objeto XMLHttpRequest e a aba Network

Olá, voltamos com um curso JavaScript Ninja, eu sou o Fernando Daciuk.

E agora nós vamos começar o assunto, logo, que Ajax. Vamos falar sobre Ajax. Enfim, que Ajax? Na verdade, Ajax é aquele negócio de limpar, aquele ar de fazer limpeza também, né?

Só que, no nosso caso, nós vamos falar sobre Asynchronous JavaScript and XML, ou seja, ele tinha assíncrona e XML, que ele escrevia: assíncrono e XML. Era isso que ele tinha: assíncrono. Eu nem tinha... sabe o que é... mentira, sabe o que, eu já disse, que é assíncrono. E você tem duas formas de trabalhar com JavaScript: de forma síncrona e de forma assíncrona. Assíncrona, quando você não deixa uma operação que demanda muito consumo de recurso bloquear todo tipo de principal; que você faz, efetua essa ação em uma tela secundária, para que você possa manter a tela principal liberada para o usuário. Então, utilizando... ou utilizando o quê? É utilizando eventos, utilizando temporizadores, setTimeout.

Agora a gente vê o que esses caras fazem, com que eu já vi esse tipo de trabalho de forma assíncrona. E o XML, na verdade, ali foi dado como simplesmente... como o nome ficou como o nome porque iniciou a ideia... do Ajax se iniciou com o XML. Mas você consegue, na verdade, utilizar qualquer tipo de conteúdo com Ajax.

## Para que serve o Ajax

Mas como assim? Para quem quiser ver Ajax, que quer que ele vá fazer? O Ajax, na verdade, ele vai servir para quê? Para você fazer requisições de preferência na mesma URI, ou seja, do mesmo... na mesma URL que você está, está na mesma... no mesmo domínio que você está. E essas requisições vão trazer informações sem que você precise recarregar toda a tela para trazer informações.

Então, a ideia do Ajax era fazer com que você faça uma requisição assíncrona no teu servidor, ou em outro servidor que permita você fazer essa requisição, e te traga uma resposta. E essa resposta pode ser um XML. Essa resposta pode ser um documento de texto, pode ser um HTML, pode ser um JSON, isso pode ser qualquer coisa. Essa resposta pode ser qualquer coisa.

A gente vai ver como utilizar, e então como trabalhar, ou buscar informações de um arquivo externo, em moeda externa e externa, dentro do nosso... do nosso domínio, mas que não está na mesma página. Como trazer informações e colocá-las dentro da nossa página atual. Então vamos lá.

## Os três passos

Basicamente, o objeto de Ajax que [a gente] vai utilizar é o objeto chamado XMLHttpRequest. Com ele, esse objeto, ele é um objeto do window, que precisa ser instanciado para fazer a requisição Ajax. É mais fácil mostrar na prática como você... na prática para vocês, como é que funciona.

Basicamente, a gente tem três passos para fazer funcionar uma requisição Ajax. A primeira coisa: instancia o objeto que você vai utilizar, new XMLHttpRequest. Como ele é um... ele é um método... ele é um objeto de window, você não precisa passar o window ponto de... basta... você pode utilizar o window, porque ele é objeto global. Ele não precisa ter o window. Você pode utilizar como o window, pode utilizar sem, use como você quiser. Eles são sempre... que não faz sentido instanciar o objeto window, chamar de lado, sendo que você pode chamar de[...].

Então, new XMLHttpRequest, com a primeira coisa: instancia seu objeto.

Segunda coisa é abrir uma conexão com o Ajax, ali. E aquela variável aqui, que instanciou ali atrás, da var ajax igual o XMLHttpRequest, com a instância, a gente vai abrir uma conexão e vai dizer o tipo de protocolo e a URL que deverá acessar. Então, por exemplo, protocolo: eu posso usar... eu posso [usar] GET, eu posso usar POST, eu posso usar PUT, eu posso dar DELETE, eu posso usar objetos expostos à rede. Qualquer protocolo HTTP é válido, contanto que o teu navegador, o navegador que você esteja usando, suporte, e o servidor com o qual você esteja enviando essa requisição suporte. Você pode mandar qualquer protocolo. Preferencialmente, os que vão funcionar para qualquer tipo de navegador, para qualquer tipo de sistema, para qualquer tipo de servidor, vai ser um dos protocolos GET e POST.

Esses dois protocolos: o GET serve para obter informações, que você vai enviar um GET para algum lugar e vai receber uma informação de lá. E a URL que você vai passar para obter essa informação. Esse é o segundo passo. Então, primeiro passo; segundo passo é abrir a conexão.

O terceiro passo é enviar os dados que você precisa para o servidor, se tiverem dados. Se não tiver, você não vai enviar dados nenhum. Então, basicamente, esses três passos. A gente vai utilizar uma vez na prática funcionando.

## As requisições na aba Network

Então a gente tem aqui... eu tenho aqui um index.html, que está incluindo aqui o meu arquivo main.js. Eu vou abrir aqui meu arquivo main, pode até estar em branco, só tenho a minha IIFE. E eu uso aqui, e a gente vai fazer uma requisição. A gente vai entender como funciona essa requisição Ajax. Então vai iniciar um servidor. Vou carregar aqui minha página principal.

Se você vir aqui, eu estou na minha Network, tua, minha Net[work] [do] navegador. Você vai ver o seguinte: você vai ver que não sabia, nem sabia. Você vai ter que carregar aqui. Eu sabia que você vai ter algumas requisições que o teu browser faz quando precisar baixar trabalho.

Então você vê que ele faz uma requisição GET. TI era só um método: ele usa o método GET para fazer a requisição do localhost. Então o Request Method: GET, o Status Code: 200 OK. Esse Status Code, na verdade, [é] um código de um protocolo HTTP. Protocolo HTTP tem vários códigos. Os mais conhecidos, no caso, provavelmente você conheça: o 200, que [é] OK; o 404, não encontrado; o 500, quando tem algum [erro no] servidor; 403 Forbidden, ou Now, não autorizado. Então, esses códigos são enviados a partir do servidor que está fazendo, assim, essa requisição.

Então, quando você faz um Request aqui no localhost, você está fazendo um método GET para ele, ou seja, você quer obter informações do localhost. O GET serve para isso: para obter informações. Novamente, quando você passa a dizer que não é ele, você manda dados por GET. Então, se eu quiser acessar o localhost 9000, você... só, ele vai batê-la no localhost 9000 para fazer o método GET, vai trazer pra mim o resultado. O resultado é o meu documento HTML, que tem... pode acessar o local de 2001. Basicamente isso que acontece aqui: eu tenho resposta.

Se ele queria alguns com o que eu tenho aqui: aqui são os headers, que são algumas informações de rede que não são importantes pra gente agora.

Ele vai trazer um main também, como ele... main.js. Porque dentro do localhost ele chama o main. Então isso aqui cria também uma requisição GET, que vai fazer com que o main seja incluído. E, pra ser incluído, ele precisa ser baixado na nossa página. Então o browser vai fazer o quê? Vai baixar o arquivo JS através de uma requisição GET, e se ele encontra o arquivo, ele vai trazer o status de 200 aqui, OK.

Se, por exemplo, tiver esse título, corra alguma coisa aqui que não existe, o que vai acontecer? Se vai encarregar minha parte dele, ele vai tentar buscar alguém dois, vai fazer um método GET, só que ele vai retornar um erro. O status pode ser 404, que significa... 404 significa que o arquivo não foi encontrado: "Failed to load resource". Ou seja, o 404 diz que não foi encontrado aquele cara, ao status dizendo que eu não recebi, porque ele está falando do... Fernando, que está falando tudo isso? Vai servir para alguma coisa no nosso aprendizado de Ajax? Com certeza. Você precisa saber o status que ele está retornando para saber se está ou não com sucesso, ou se retornou com o erro, se deu algum problema no meio da requisição.

Basicamente, o que você precisa saber, de guerra de bolsista, que ele está fazendo o método GET para buscar essas informações. Então, quando você chama isso, ele faz um request lá no servidor para tentar buscar aquele arquivo, e se ele encontrar, ele vai trazer aquele conteúdo e vai executá-lo.

## A primeira requisição Ajax

Ok, então vamos lá. Vamos ver como é que funciona o Ajax de verdade. Então, a primeira coisa que a gente precisa fazer: instanciar o objeto. Eu vou dar o nome de ajax mesmo: new XMLHttpRequest, com o XML todo maiúsculo, o H do Http maiúsculo e o R do Request maiúsculo. A coisa que eu criei, o new, sim, um novo objeto para poder fazer requisição.

Vou fazer um ajax.open, que abra uma requisição aqui do tipo GET. Um método que eu vou mandar, venceu o GET. URL que eu vou mandar: eu não tenho lengalenga. Então digamos que eu vou mandar para a raiz, a barra, para provar isso no meu local. Eu vou colocar aqui uma barra.

E depois eu vou fazer um ajax.send, que ele vai submeter. Como eu não tenho dado nenhum pra enviar, eu posso mandar simplesmente em branco. Eu posso mandar o null normalmente pra requisições GET. A gente vai utilizar essa forma.

Está, olha só que isso aqui vai fazer. Se você carregar a página, que você vai ver aqui: aqui no console não mostra nada, mas na Net... porque ele fez uma nova requisição. E aqui ele mostra o tipo. Então, aqui, o tipo da primeira requisição que ele fez, no localhost, foi o tipo document, ou seja, documento que foi baixado. A segunda requisição foi a requisição de script, que chamou o main.js, ou seja, o main.js, ele veio através de um script. No qual você... essa terceira requisição aqui para o localhost, onde ele veio a resposta, a essa aqui, esse pode ser o próprio objeto HTML, o meu próprio texto HTML. E você vê que ele fez essa requisição através de... mas com o estatuto dos eleitos, mas o tipo da requisição foi xhr, que significa XMLHttpRequest. Ou seja, esse... esse segundo... essa segunda chamada ao localhost foi chamada por barra. Ela veio a partir de um objeto XMLHttpRequest.

Olha só, é assim que funciona, sei lá, Ajax. Basicamente, você chama para o pacote uma qualquer coisa. Se eu quisesse chamar o arquivo, que eu poderia chamar, eu só precisaria passar aqui JS, até de barra main, que é exatamente o mesmo caminho que eu chamaria aqui. Posso chamar aqui JS barra main ou JS, e isso vai fazer uma requisição. Olha só: mas aqui está o xhr para esse meu... nem podia dar essa. Você já baixou duas vezes o main.js: a primeira através de um script, a segunda através de um objeto X.

Então, é basicamente assim que funciona requisições HTTP. Isso aqui era só pra você ter uma ideia de como funciona a requisição. E agora, no próximo vídeo, vai ver como manipular esses dados, como obter esses dados, como é que se trata esses dados de resposta que a gente tem desse objeto. Ok? Ok, se eu queria mostrar por enquanto. No próximo vídeo nós vamos continuar vendo sobre Ajax. Beleza? Um abraço. Aquela.
