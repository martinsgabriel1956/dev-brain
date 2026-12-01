# O objeto RegExp()

Voltamos com o curso JavaScript Ninja. Eu sou o Fernando Daciuk. E agora nós vamos falar sobre o construtor RegExp, ou seja, construtor de RegExp. Ok.

## O construtor e a forma literal

Basicamente, o construtor regular expression, expressões regulares. Ele funciona mais ou menos exatamente como os outros construtores. Então, quando você tem lá, quando você quer criar uma nova regex, você pode criar uma variável chamada regex, que você atribui a ela new RegExp, dado que esta expressão regular é a expressão regular. Você vai passar aqui como string, no caso, a expressão regular que você quer fazer o casamento.

Então, por exemplo, no exemplo do meu nome, eu quero, por exemplo, fazer regex. Olha só como aquele cria, e cria no formato da regex literal.

Quando você utiliza o formato construtor, o mesmo quando você cria uma string no String: Fernando, você passa lá. Ele vai criar para você que o String Fernando, passando a lei, passando os caracteres aqui, e o valor primitivo dele é o valor principal desse string, que é o mesmo que você criar isso aí: Fernando. Mas quando você cria com um construtor, você automaticamente cria um novo objeto.

É uma forma mais rápida: você cria sempre do formato literal. Como você criar objetos no formato literal, que você pode criar um objeto. Assim, você pode criar um new Object com um único objeto, que vai retornar exatamente a mesma coisa. Da mesma forma funciona como objeto de expressões regulares, ou regex. Ou... se você quiser chamar assim. Tudo que é objeto de expressões regulares, então instrui que esse nosso objeto regex é a nossa expressão regular.

E a gente pode fazer um casamento normal com as nossas strings. Então você tem uma string lá, Fernando, eu quero tentar fazer um match. Esse é um método de string. Eu quero fazer um match com a regex. Ele vai trazer o match pra mim, ele, está. Então é basicamente o mesmo esquema de você fazer regex igual barra nando barra, está exatamente a mesma coisa. Se você tenta fazer um match aqui, ele vai trazer o mesmo resultado.

## Escapando a barra dentro da string

A diferença é que com o objeto a gente tem algumas diferenças. Por exemplo, digamos que você tenha feito um, dois, três, nando. Está. Colocar uma variável no chão com o valor fez o 2 3 ano, você chamar o name. Eu tenho a string, em beleza. Aí o que acontece? Eu tenho nele... Eu tenho minha regex.

Digamos que eu queria pegar somente os números desse cara. Que, se eu for utilizado, por exemplo, o objeto RegExp, eu não vou utilizar as duas barras, ter duas barras e um formato literal, que eu vou utilizar uma string. E aqui eu vou colocar new RegExp. Só que, se eu quiser fazer o casamento somente com os números, por exemplo, eu não vou poder fazer dessa forma, porque era só o que acontece. Se eu fizer dessa forma, ele vai casar simplesmente com o d. Ele vai achar que eu estou fazendo um literal do d, que estou apenas escapando literal.

Então o que acontece dentro da regex é que você precisa escapar o caractere de barra, que é o caractere de escape. Então o que acontece: para eu fazer uma regex com números, eu tenho que colocar duas barras invertidas. E isso vai escapar para mim o primeiro dê, para que eu, para que isso aqui faça parte da minha regex. Porque logo te vai ver que dentro de string a gente também consegue escapar. A gente também consegue fazer o esquema de escape, que é você ignorar um caractere especial para que ele se torne literal.

A gente viu lá na regex que, quando você quer colocar um d, por exemplo, uma regex, quando você quer colocar o d, você coloca simplesmente a letra d. E pronto, ele vira estrelinha que esconder. Quando você coloca barra d, ele vai representar números. Então, se eu colocar o name ponto match e passar aqui new RegExp barra d, ele vai casar com o primeiro número que ele encontrou. Se eu colocar, se eu colocar um g, ele vai casar com todos os números que ele encontrar na string. Enganei-me. Só que se eu colocar aqui, por exemplo, se eu colocar só d, ele vai casar com a letra d.

Então a barra vai servir para escapar alguns caracteres. Por exemplo, eu quero que case com o ponto, por exemplo. O ponto, eu, na verdade, ele vai significar qualquer caractere. Se eu casar com ele, vai casar... se eu não escolheu o formato global, colocar flag, ele vai casar com todos os caracteres da string, certo. Só que, se eu quiser tentar casar com um ponto mesmo, que eu preciso fazer? Que colocar a barra invertida. Isso vai escapar o caractere de ponto, que vai dizer: eu quero o ponto literal. E ele vai retornar null, eu não tenho um ponto literal.

Então, basicamente, a barra, a barra invertida, ela serve pra escapar. E quando você cria o novo objeto RegExp... new RegExp, sempre que você for utilizar a barra invertida literalmente, você precisa escapar ela. Então, por exemplo, barra d precisa ter aquela barra invertida, senão ele vai ficar só d. Então ele vai... e aqui parece que você está escapando, fazer um escape dentro desse string. Então, para você fazer uso, de fato, da barra, você tem que utilizar duas vezes a barra invertida pra você fazer uso da barra mesmo.

E se você quiser escapar o ponto? Me deu uma coisa errada. Por exemplo, você tem um ponto, a querer fazer um ponto. Como você faz para escapar ao ponto? Se colocar a barra, ele vai fazer só o ponto, que ele vai achar que você está simplesmente escapando esse até o ponto dentro dele. Mas, na verdade, você quer escapar... A barra não caracteriza o ponto. Então, para fazer com que a regex funcione, muito rápido, o cara tá aí, o ponto. Aí você coloca duas barras, que ele vai colocar a primeira barra ali literalmente, porque isso aqui é uma string. Então você precisa fazer escape na primeira barra, que na realidade está fazendo escape do ponto. O escape de escape.

Mais ou menos dá para você entender mais ou menos como é que funciona o objeto de RegExp, o construtor. E esse construtor, como ele é um tipo em JavaScript de expressões regulares, é um tipo de dado em JavaScript. Ele tem e usa métodos. Ele é um objeto. Ele tem alguns métodos que ele pode utilizar também.

## O método test

Um dos métodos que ele tem é o método test, onde você vai utilizar a regex ponto test. Vai testar por que é mais ou menos como... A única diferença é que ele vai verificar se aquele cara existe.

Então, por exemplo, eu tenho minha regex. Vou fazer aqui uma regex literal, por exemplo, um d. Quero buscar por caracteres dígito, e vou fazer um test na string name, que é o nome Fernando. Ele vai retornar true, porque eu tenho um números lá. Olha só, tem um número aqui. Ele vai retornar true. Se eu fizer, por exemplo, a busca pela letra z, ele vai retornar false, porque eu não tenho a letra z na string Fernando.

Então o test, basicamente, é o método da regex. Não é um método de string. Ele é o método de RegExp. Então se você criar a regex, por exemplo, a new RegExp, e tentar casá-la com a letra z, o RegExp, ele tem um método, o test, que ele testa. Mas se eu colocar o Fernando z, ele... ou... Questionou se ele vai retornar, porque eu tenho as letras ele.

Então, se você entender a diferença: esse é um método que você tem uma regex. Você tem o método da regex, e se vai testar por algo muito diferente da string. Quando você tem lá string Fernando z, você vai testar uma medida que se você não pode usar o test, porque o test não existe. Não adianta você fazer isso aqui, por exemplo, que não vai adicionar, porque o test não é uma função. Ou seja, o test não é um método de string, é o método da [regex]. Beleza.

## O método exec

Ou outro método da regex que nós temos é o método exec. Como funciona o método exec? Basicamente, ele funciona da seguinte forma. Digamos que você tenha lá uma regex, porque ela é uma regex que vai buscar por números. E vou criar uma variável chamada de name, que vai receber 1 2 3. Então tenho a minha regex e o meu...

Basicamente, o que acontece com o método exec da regex: esse método é que ele faz uma busca. Ele que faz, digamos assim, que ele faz o casamento a cada vez que era executado. Então, na primeira vez que é executado, ele pega a primeira referência. Na segunda vez, ele pega a segunda referência, e por aí vai, até que ele não tenha mais referência e retorne null. Está, vou te mostrar mais ou menos como é que funciona.

Então eu tenho lá minha regex ponto exec, que ele vai buscar o número 1, porque o name, que é o primeiro item da regex, que você vai chamar ele novamente. Ele chamou aqui. Eu vou fazer o seguinte: eu vou atribuir uma variável result, para que o mais fácil de visualizar, quem gere as contas é que nem... você chamar resultados. Olha só, ele trouxe. Se ele executar de novo aqui os outros projetos pontuais e que nem... ele deveria trazer dois. É uma coisa errada acontecendo aqui.

Vou fazer um teste aqui no direto, para facilitar a visualização. Então, basicamente, o que acontece: a variável aqui é que vai ser minha barra. Dê uma olhada no name, que vai ser 1 2 3 Nando. E vou dar um console.log em regex ponto exec name 3 vezes. Você que conhecer aqui.

Então o que acontece é o seguinte: cada vez que ele executa, como quem está executando sempre pela primeira vez, ele vai trazer somente o primeiro resultado. Mas o que acontece quando você usa, por um exemplo, para ficar fácil visualização, a gente pode utilizar ele aqui no while, que acontece no while.

Então posso dizer que... posso criar uma variável chamada result, que você vai ficar em branco aqui, está. Eu posso dizer: enquanto o result recebendo regex ponto exec name... enquanto o resultado recebeu hoje nem, esse resultado foi diferente. Aí que eu vou fazer console.log result, está. Aí eu vou mostrar o resultado. Isso aqui vai fazer o regex até que ele seja diferente. Enquanto ele foi diferente, ele vai entrar aqui; quando ele for igual, ele vai parar de entrar. Então isso aqui deveria mostrar um, ou dois, três.

Como vê que isso funciona... porque eu consegui fazer um loop infinito no meu navegador. Consegui bloquear aqui. Aqui aconteceu para mim ter dado esse problema, algo que acontece basicamente. O problema foi porque eu esqueci de colocar o parâmetro global.

Então, por exemplo, vou colocar new RegExp aqui numa variável regex novamente. Vou colocar aqui com o parâmetro global, ver a minha regex. Vou criar aqui o que vai ser feito um, dois, três, que vou fazer regex ponto exec. Nem por isso vai casar com o primeiro. Na próxima execução, ele vai casar com 1/2. Ela não estava dando certo porque eu não tinha colocado o g que ele estava. Então, quando eu não coloco o g, que ele faz? Ele pega sempre o primeiro resultado normal. Eu estava fazendo errado. Desculpa, estava lá colocando a flag g.

Cada vez que você executou é que ele vai trazer o próximo resultado, até que todos os resultados sejam trazidos. Ele vai retornando, e quando ele retorna, para a próxima vez que você chama, ele vai executar novamente do início da string.

## lastIndex

Acrescentei algumas propriedades. Uma das propriedades que ele tem é o lastIndex. Se você ver qual é o lastIndex dele, você pode ver que ele tá vendo aqui na China: 4. Quando você executa a regex, você chama novamente lastIndex, que você vê que ele mudou pra 5. De cada vez, ele vai incrementando o índice até que ele não tenha mais índices pra incrementar. 6. Ele retornou null, e quando ele retorna null, ele volta pra zero.

Você chama novamente. Ele continua mostrando o índice que ele tá, que ele encontrou, o último que ele encontrou, aquele é aquele número, por exemplo. Então o número 1 aqui quer dizer que ele está no 24. Ele encontrou aqui. Se eu chamar o name, por exemplo, só para você visualizar aqui: o número 1. 0, 1, 2, 3, e o quarto aparece a letra. No caso, ele é o índice contando a partir de [zero]. Então 1, 2, 3, 4 aparece uma vez que eu chamar o exec, que é o 2, e o chinês é o 5. Quando eu chamei aqui o 3, o lastIndex que está em seu 6. Quando é chamado novamente, que foi null, ele vai retornar por 26 0 e vai começar a procurar novamente.

Então, basicamente, o exec, que você consegue executar várias vezes, aí sim, é pra fazer com que ela traga o resultado que você precisa.

## exec no while

Pois é, porque eu queria mostrar: eu, basicamente, achando que regex d vou trazer só números. Name: C 1 2 3 Nando. Vai em: O último banco, quando você utiliza o while, você vai ver que result, enquanto o resultado foi diferente. No resultado recebi a regex de jeito nenhum dizer que nem, enquanto essa atribuição aqui foi diferente no... que ele vai fazer? Porque ele vai dar um console.log no resultado, por exemplo, que está a mostrar para a gente o resultado. Você executar isso aqui no browser.

Ele vai trazer 3 vezes a ONU. Não vai travar, porque eu estou usando global. Então ele vai passar três vezes por esse cara e vai trazer pra gente, então, o resultado sempre da nossa regex, que está aí. Então, enquanto ele foi true, ou seja, enquanto ele tiver passando, enquanto houver match, ele vai passar aqui dentro, e você consegue fazer o que você quiser fazer aqui no while. Beleza. Então, basicamente, é assim que funciona esse método exec disso.

## Caracteres especiais em strings

Outra coisa que eu quero mostrar é que caracteres especiais de internet podem ser usados, e isso também. Então você já deve ter visto, quando eu utilizei o barra n, o barra n, nos exercícios, desafios, que o barril, barra n, ele é uma quebra de linha. Só que ele precisa estar na string. Só que acontece: barra [n], ele vai quebrar uma linha e depois ele vai imprimir o que precisa imprimir.

Então, por exemplo, digamos que você queira imprimi-las: resultado, por exemplo. Aí o resultado quebra uma linha e mostra o resultado lá. Ele vai imprimi-la, resultado, vai quebrar uma linha e vai trazer o resultado aqui pra você. Quero o resultado, que eu não quero quebraria. Se você colocar direto aqui, ele vai dar um espacinho. Aí eu quero dar três espaços. Você consegue utilizar o barra s para ali se passar... porque você tem que quebrá-lo, porque senão ele vai simplesmente transformar esse carinho.

Ou melhor, desculpe: o barra s você não consegue utilizar dentro da string, até porque ele vai dar o bebe. Aqui eu quero colocar dois tabs, por exemplo. Então você consegue utilizar alguns caracteres, dois deles. Basicamente, você consegue utilizar o barra t. Aí você vai apresentar um tab. Ou você consegue, e você consegue utilizar o barra n, que ele vai fazer quebra de linha. Tudo tem que estar dentro deste. O cara dar três quebras de linha ali. Então você utiliza três barra n. Ele vai quebrar a linha três vezes antes de mostrar o resultado ali, só para você ver que você consegue utilizar alguns caracteres especiais.

## Escapando aspas

E você também consegue escapar aspas, instruindo isso com uma barra invertida. Então, como é que funciona isso aqui? Nós estamos utilizando essa barra aqui, essa aspa simples. Mas digamos que você queira utilizar aspas simples dentro daí, sim, quando você vai escrever uma palavra inglesa. Você escrever Julius Baer.

Quando você faz isso, você está fechando isso... tinha que começar com essa barra aqui, no caso, com essa, essa aspa aqui, no caso o apóstrofo. Você está simplesmente fechando string. Isso aqui vai gerar o erro, dizendo que essa não é uma variável, só faltando fechamento aqui. Então ele vai dar alguns erros. Está dizendo que você, você não pode fazer isso aqui, porque você está fechando isso e não está concatenar, não está fazendo nada, e está abrindo o novo.

Então, como é que você faz pra mostrar essa string? Que você escapa. Você utiliza a barra. E dentro de uma string com aspas simples, você consegue botar outra aspa simples utilizando a barra invertida. Olha só: aí você consegue utilizar a barra invertida pra mostrar a string. Da mesma forma com aspas duplas: você está usando as aspas duplas e você quer mostrar que entre aspas duplas. Se você fizer isso, ele vai gerar aquele mesmo erro. Mas se você colocar a barra aí, ele vai escapar e vai colocar as duas aspas duplas para você.

Então o ideal mesmo é você utilizar simples, e dentro você vai utilizar as aspas duplas quando necessário. Isso você pode fazer. Ele vai mostrar as aspas duplas normal. Mas se você precisar usar aspas simples dentro de uma string que já tem aspas simples, você consegue escapar.

## Desafio da semana 19

Era basicamente isso que eu queria mostrar pra vocês, e o desafio da semana de 19 já está lançado. Desculpem as falhas essa semana, mas esse desafio 19, nós vamos treinar agora esses métodos de regex, pra quê. Na semana que vem, de e-commerce em outro assunto. Já a gente vai entrar em alguns outros assuntos. Em breve vamos começar a falar de teste, de design pattern em JavaScript. Semana que vem vai conversar sobre mais alguns assuntos legais.

O desafio da semana 19 está lançado. Se você tiver alguma dúvida, já sabe: pode mandar um e-mail, pode criar mais de um ano de intercâmbio, pode mandar dúvida mesmo no seu site. Aqui eu vou responder pra você com o maior prazer, até que você consiga alcançar o nível de conhecimento em JavaScript, até que você consiga se virar sozinho com a linguagem. Isso só realmente vai depender de você, vai depender do teu esforço, vai depender do quanto você estuda para alcançar esse nível. Mas eu estou disposto a ajudar, estou aqui para te ajudar. Eu vou fazer isso para você.

Então vamos lá, vamos continuar, e na semana que vem vai continuar falando sobre mais alguns assuntos legais. Beleza. Então, para esta semana, um grande abraço. Até semana que vem.
