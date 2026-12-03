# Testes: introdução ao TDD

Olá, voltamos com o curso JavaScript Ninja, o meu nome é Fernando Daciuk. Que no último vídeo, na última aula, você viu alguns conceitos sobre API REST. Você aprendeu a criar uma API REST e trabalhar do lado do servidor. Você aprendeu a trabalhar, a consumir API REST do lado do front.

E a gente já viu alguns métodos, ou alguns verbos, que nós chamamos para não confundir com os métodos de objeto, que são os verbos GET e POST, que basicamente são os que você vai precisar utilizar quando você for fazer uma requisição. E quando você precisar fazer um request para um servidor, basicamente os métodos que você vai utilizar vai ser o [GET] para buscar informações e o método POST para enviar informações para o servidor e salvar informações usando o servidor.

A API REST, ela é muito maior do que isso, ela tem muito mais coisas do que isso. E eu recomendo bastante que você estude sobre APIs, sobre outros métodos de API REST que você pode utilizar. Por exemplo, tem o método PUT, para fazer a atualização também, da mesma forma como o método POST; ele funciona apenas de uma forma pouco diferente. Tem um método DELETE, que [é] quando você precisar apagar um item da tua aplicação, da tua aplicação web.

Então há uma API REST em vários conceitos. A gente viu a parte mais básica, é como criar o REST utilizando o Node, como consumir API REST utilizando o objeto XMLHttpRequest. E agora a gente vai entrar num assunto novo. Então, estude bastante sobre essa parte de APIs web, que vai ser bastante importante. Pronto, o aprendizado vai ser bastante importante também para o teu dia a dia.

A partir de JavaScript que a gente precisava ver, a partir daqui, a partir do que a gente já viu, você consegue seguir tranquilamente sozinho. Se você tiver dúvidas, você sabe que pode entrar em contato comigo. Eu vou tentar ajudar você naquilo que você precisar.

## TDD

E agora nós vamos entrar em testes. A gente vai conversar um pouco sobre testes, vamos entender alguns conceitos. Não vamos entrar no fundo, falar muito a fundo sobre se tal; a gente vai entrar, vamos falar sobre alguns conceitos de testes. Eu vou mostrar para vocês como fazer, como iniciar com testes em JavaScript, desde testes, ou até de testes mais simples, até fazer testes de interface mesmo, mesmo testes no front-end.

O primeiro conceito a gente vai aprender sobre TDD, que significa Test Driven Development, ou seja, um desenvolvimento dirigido por testes, de Desenvolvimento Guiado por Testes. Ou seja, o que significa isso? Significa que tudo aquilo que você for desenvolver, tudo aquilo que você for programar, vai ser guiado por um tipo de teste. Todo o código que você escrever... Você não vai escrever nenhum tipo de código sem ele ter um teste por trás dele.

Basicamente, a ideia do TDD é que você escreva, antes de você escrever ter um código, que você escreva. Pudesse editar. Saiu falando, não vai resolver muita coisa; eu vou mostrar, então, na prática para vocês como isso vai funcionar. Como a gente vai trabalhar com testes, e como a gente vai fazer, é como a gente vai escrever primeiros testes antes mesmo de escrever o nosso código.

Então vamos lá começar vendo na prática como tudo isso vai funcionar.

## Estrutura de diretórios: src e test

Eu tenho aqui no meu terminal um diretório de testes, que lembrou que ele não tem nada nesse meu diretório. Eu vou... como a gente vai começar criando alguns arquivos aqui para começar com os nossos testes. Primeiro eu preciso mostrar para vocês as ferramentas que a gente vai utilizar para testar, que a gente vai utilizar para escrever os nossos testes. E aí vocês vão entender basicamente como é que tudo isso vai funcionar, porque eles vão começar fazendo alguns testes simples, mostrando como é que tudo, que é a ideia de como tudo funciona.

Então, primeiro, eu vou começar criando dois diretórios, `src` e `test`, que vai ser o meu diretório `src`, o meu diretório de testes. Então agora eu tenho dois diretórios: o diretório `src` e um diretório de teste.

Eu vou criar um arquivo no meu diretório `src`, que vai ser um arquivo `sum.js`, que vai fazer basicamente o exemplo de uma calculadora. Um exemplo simples, mas um exemplo que talvez vai deixar e ficar uma forma fácil para você entender como aplicar testes, e depois evoluindo para os exemplos um pouco mais complexos.

A gente vai criar o nosso arquivo de testes, que vai ser o `sum.test.js`, dentro do diretório `test`. Então está aqui o nosso, nosso arquivo criado. Então você pode ver que a gente tem a nossa fábrica, que tem um diretório `src`. Aqui você já tem um diretório `test`; tem o `src` e o `test`, dois diretórios, e dois arquivos, ok.

Feito isso, vindo aqui para o nosso editor. Quando a gente abrir esse cara, [a] gente pode dar uso aqui. A gente vai abrir o nosso arquivo de teste e a gente vai abrir o nosso arquivo de soma.

## Mocha

A gente vai começar criando alguns testes em Node. A gente vai utilizar o Node para criar os nossos testes, para rodar na linha de comando, para formar espaços. Depois eu vou mostrar como fazer teste de front-end e dentro de interface, ok, e mostrar algumas ferramentas também que você pode utilizar para fazer esse tipo de teste, ELISA.

Então, vamos lá. Primeiramente, então, a gente vai começar criando o nosso, nosso teste. E basicamente as ferramentas que ele vai precisar para utilizar, por enquanto, vai ser só o Mocha. Então você precisa estar lá... Você provavelmente vai ter o Node instalado na máquina, né. Se você não tiver, instale o Node, e automaticamente ele vai estar lá, o npm pra você. Então você precisa ter o Node e npm, e com isso você instala também o Mocha.

E o Mocha é uma ferramenta que ela vai servir para executar os nossos testes. Ok? Para você instalar o Mocha, [com] `sudo`, ele: `npm install -g mocha`. Fazendo isso, você vai estar lá: Mocha, Mocha vai ser uma ferramenta de testes que a gente vai utilizar pra executar os nossos testes. Você vai entender um pouquinho como tudo isso funciona. Basicamente, o comando `mocha`, ele vai executar os nossos testes, como se aquilo funciona.

Até então, meu diretório de teste, meu diretório... nem sei o que que eu vou fazer. Ok.

## A interface do Mocha: describe e it

A interface do Mocha... a gente vai começar sempre com o uso da interface do Mocha. Basicamente é o seguinte: ele tem uma função chamada `describe`. Quais são as funções que ele vai utilizar? A função `describe` é a função... é basicamente a qual você vai escrever sobre o seu, o seu técnico, que está fazendo.

Então, nós vamos fazer testes com uma ferramenta de soma. Só vou colocar aqui o nome do nosso método que eu vou criar. Eu ainda não tenho, ele ainda não existe.

Cada teste seu, ele vai ser feito dentro da função `it`. Então a gente vai ser um teste. Se eu colocar outro tipo de teste, se eu colocar outro tipo, outro teste, cada `it`, a gente vai ser um teste diferente. Eu vou mostrar o que são esses testes. Então, o teste é basicamente você testar o código mesmo, e testar a funcionalidade do código, e ver como o código funciona.

Então, basicamente, como você vai dizer que, no momento do teste, você vai usar dois parâmetros, basicamente como `describe`. Qual o primeiro parâmetro? Vai ser descrevendo o seu teste. E o segundo parâmetro vai ser a função de callback que vai ser executada quando esse teste for executado. Eu já vou mostrar quando é que esses testes são executados.

Então você vai criar, primeiramente, uma interface com um `describe` habilitado. Você cria uma função `describe`, ele passa ali. O primeiro parâmetro, a descrição do teste, do módulo que vai está sendo, que você está sendo testado. E uma função; dentro dessa função de callback é onde vai ficar todos os outros testes baseados nesse módulo. Está? Então, todos os testes baseados no nosso módulo `sum` vão ficar dentro dessa função aqui, e cada `it` vai ser um teste. Está lá. Primeiro teste que a gente vai fazer.

## Definindo o módulo antes dos testes

Então, basicamente, eu vou ter uma função de teste. Então eu preciso que, eu preciso ter uma função. Eu preciso ter uma função de teste, uma função que vai fazer soma para mim. Uma função que vai servir de calculadora, em que vai, que vai, que vai fazer a soma.

Antes de a gente começar com os nossos testes, a gente precisa ter em mente algumas coisas: que você nunca vai começar a fazer, escrever testes aleatoriamente. Você precisa primeiro tempo definindo qual vai ser o seu módulo, como vai ser o seu módulo, como ele deve ser escrito.

Basicamente, a nossa, nossa função `sum`, o que ela tem que fazer? Basicamente, o que, no nosso módulo, vai ser uma função que vai receber dois parâmetros para retornar a soma desses dois parâmetros. Basicamente isso: vai ser uma função que vai somar dois números. E algumas, algumas restrições que precisa ter. Primeiro: esses dois parâmetros precisam ser, os dois precisam ser número. O resultado precisa ser o resultado da soma dos dois números. Se um dos mesmo... se um dos valores não for o número, eu preciso retornar uma mensagem de erro, ao invés de retornar a soma desses caras, que não vão ser dois números.

Então, basicamente, essas são as três regrinhas básicas de um `it`. Da primeira coisa: somar dois números. Segundo: receber dois números por parâmetro. E se não for o número, se algum desses, sob esses argumentos, não for o número, eu vou retornar, então, o erro, dizendo que esses números, dizendo que os parâmetros não são números, eu não pude somar, não pude fazer soube de forma correta. Tá bom?

É só para você ter uma ideia. Então, quando você, sempre que você for iniciar testes, você precisa saber exatamente o que o módulo vai fazer. Os testes, eles vão servir basicamente como uma documentação, e daqui a pouco vou mostrar para vocês como isso vai, isso vai acontecer.

No próximo vídeo nós vamos ver... nós vamos começar, então, a escrever o nosso módulo, nós vamos começar a escrever e implementar os nossos testes para mostrar como é que funciona o Desenvolvimento Guiado por Testes. Mas a primeira coisa que você precisa saber é: o seu módulo precisa estar definido. Você precisa saber... não precisa talvez você saber o que todo módulo vai fazer, mas você precisa ter pelo menos uma ideia base dele.

A nossa ideia base é uma função que recebe dois números por parâmetro, retorna a soma desses dois números. Se algum desses números, ou se algum desses parâmetros, não for o número, retorno o erro. Está? Basicamente isso.

Próximo vídeo, então, nós vamos ver como implementar os nossos testes e como implementar o nosso, a nossa função `sum`, ok. O próximo vídeo nós vamos continuar, então.
