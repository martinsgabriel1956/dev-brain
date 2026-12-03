# TDD style: o assert do Node e as asserções do Chai

Voltamos com o curso JavaScript Ninja, meu nome [é] Fernando Daciuk. Nós estamos começando um pouquinho sobre testes, né. Então a gente já viu como é que funciona o formato do BDD, certo? Agora a gente vai ver um pouquinho como é que funciona o formato TDD, como escrever um teste no formato TDD, só pra você entender a diferença, está no ar.

## assert.equal

Nós temos aqui o nosso módulo `sum`, temos os nossos testes já escritos para o módulo `sum`, ok. Executando aqui o Mocha, o que acontece? Ele vai executar os nossos testes. Ele vai passar todos os testes. Temos todos os testes aqui passados.

Que ele vai fazer: vamos criar, então, um método, agora um novo teste, só pra gente ver como é que funciona o formato do `assert`. Vou colocar aqui o título só como `assert`, pra você poder visualizar. Mas a ideia base é você utilizar o mesmo formato que você utiliza para os outros testes: dentro do `it`, fica o seu teste. Então, o que você vai fazer? Você vai invocar a Walk Talk e falar nele.

Esse método `assert`, ele é padrão do Node, está? Aí depois a gente vai ver algumas outras coisas sobre `assert` no Chai, que o Chai também, ele tem uma interface para utilizar o `assert`, da mesma forma que ele tem o `expect`. Ele tem o `expect` e o `should`, que eu vou mostrar para vocês também, legal?

Mas primeiro ele vai ver o módulo `assert`, que é padrão do Node. Usando o `assert`, que eu aceite, tenho a sorte de ter uns métodos do tipo `assert.equal`, e qual ele vai testar valores. E você primeiro vai passar o valor que você dá, sua, da sua, nada menos do que deveria. Você deveria vir, no caso, você vai executar a função que você precisa. Em todo caso, `sum` [de] 20 e 30.

O segundo parâmetro é o resultado. Então, aquilo que você espera da asserção: se assim for verdadeira, ela tem que trazer esse segundo resultado. [O terceiro] era um parâmetro, que é a mensagem. Deixar [em] inglês aqui: `message`. Ok.

Feito isso, então, o que a gente fez? A gente criou uma asserção. O primeiro parâmetro da asserção é o valor que você vai chamar, a função que você vai chamar, um método, fazer uma chamada, ou qualquer coisa que se vai chamar, a tal função. O segundo parâmetro é o valor que você espera ter, o valor esperado. E o terceiro parâmetro é uma mensagem que vai aparecer aqui.

Executando aqui um Mocha, que vai acontecer? Ele passou o nosso teste. O `assert`, porque 20 [e] 30 [é] 50. [Se] você utilizar, por exemplo, 60, isso aqui ele quebrou o nosso teste, porque ele vai somar 20 com 30 e não vai trazer esse 60. Então ele vai dizer que ele esperava... assertion `message`. Olha só, ele dá uma mensagem aqui, porque ele vai dizendo que é a asserção `message`. Ele esperava que eu tenho verdinho 60, só que, na verdade, o valor que veio foi 50, porque 20 mais 30 é igual a 50.

Então, na verdade, o nosso teste que deu errado, não é o nosso módulo. Nesse caso, o que eu fiz: ele quebrar só pra você ver como é que, como ele funciona, é que ele quebra. Da mesma forma, se você faz ele passar, ele vai passar da mesma forma. Então agora eu tenho seis testes passando. E o último teste não serve pra nada, eu vou remover ele. Ele é só um teste, só para te mostrar como funciona o formato TDD.

## BDD como evolução do TDD

Aí, o que acontece? No BDD, ele basicamente é uma evolução do TDD, ele. É uma forma de você dizer... é como se você dissesse isso aqui: `expect` que `sum`, passados parâmetros 20, 30, e 50. Está basicamente aqui dizendo o que você espera: que o resultado dessa invocação da função `sum`, passando os valores dos parâmetros ali, 20 e 30, seja igual a 50. Então, o BDD, que segundo o formato aqui, ele é basicamente uma evolução do TDD. Tem um formato que fica mais... que facilita a leitura pra você, facilita a leitura para a gente.

## assert.strictEqual

Ele tem também alguns outros métodos que você pode utilizar. Por exemplo, se utilizar esse método e passar o 50 [como string], como executar o Mocha, ele vai passar o teste. Por que ele vai passar? Porque ele testa igualdade com igual igual. Ele não tem esse tipo. Então, 20 mais 30, ainda que utilize o 50 como string, ele vai retornar pra mim esse valor dizendo que é igual a 50.

Mas se eu mantiver aqui e utilizar o método `strictEqual`... que o `strict`, o que o `strict` faz? Ele faz a igualdade utilizando três sinais de igual. Você lembra que, em três sinais de igual, [Java]Script, é para você testar tanto o valor do resultado como o tipo daquele resultado. Então a gente vai validar se o valor vai ser 50, [e se] o tipo dele vai ser o mesmo tipo passado, que deveria ser um número. Como a gente está passando aqui 20 mais de 30, deveria ser 50 número, e eu estou, estou na minha asserção, por mês. Isso aqui deveria quebrar. Não se pode executar aqui um Mocha.

Então ele vai quebrar o nosso código, vai dizendo que a asserção recente quebrou na linha 29, `sum`... um que essa linha aqui. Olha só: ele vai dizer que quebrou porque não esperava que fosse 50 que ele está usando, esse `strict`. Agora, se não remover esse time daqui e deixar somente como o número, executado novamente, Mocha, aí ele vai passar.

Então, só pra você ter uma ideia mais ou menos da diferença do que é o TDD, o que é o BDD, pra você não ficar perdido. Então, é basicamente o BDD... entender ele vai fazer, ele vai fazer isso, se você utilizar a mesma coisa de você utilizar `assert` [`sum`] 20, 30, 50. Basicamente esse mesmo formato que você vai utilizar de asserção, tanto no formato do TDD mesmo, que o formato de asserção padrão, como no formato BDD, esse formato aqui, ok. A gente não precisa colocar aqui. Pra você poder visualizar: na verdade, isso tem cinco testes passando aqui. Nosso módulo, cinco testes que passam. O nosso módulo está testado, está bonitinho.

## A documentação do assert do Node

E agora vou mostrar pra vocês duas documentações de onde tiro esses métodos. Eu sou louco: eu tiro três vezes esses métodos, sei o que queria, depois que eu tirei esses métodos. A gente vai mudar toda a documentação do Mocha, do Chai, e desse método, desse módulo `assert` que a gente viu agora, está? Lá.

Se a gente vier aqui, eu já tenho aberto aqui o monte, o melhor do meu browser, e eu tenho aqui na página até... `nodejs.org/api/assert.html`. Então, basicamente, na documentação do Node, você tem todos os módulos que você precisa. Se você vir aqui, documentação aqui em blogs, você pode ver até as versões que tem: a versão 4.4.2... 3, que é a versão LTS do Node; tem a versão 1.5... 2.0, que é uma versão mais estável, está? Aí, então, você pode procurar pelo `assert`.

Você vai ter aqui essa página do `assert`, que você vai ver que ele tinha alguns módulos. Ele tem o `assert.deepEqual`, que ele testa com igual igual. Basicamente, ele serve para testar quando você tem um objeto, ou alguma coisa assim; esse objeto, ele tem várias camadas, vários níveis, aí. Então você consegue testar, fazer um teste profundo, no `deepEqual`. O `deepStrictEqual`, que ele vai testar... vai testar profundamente esse cara, só que de forma estrita, usando três iguais.

Tem alguns outros métodos. Tem o `doesNotThrow`, para ver se ele não vai dar um throw e um erro, se ele não vai estourar o erro na tela, no caso. Não... o `assert`, qualquer, ele utilizou o `assert` que foi eu. Quando você quer que eu fale, quando você quer que aconteça um erro, você pode utilizar `throws`. Então você vê aqui que tem vários, vários métodos que você pode utilizar no formato TDD.

## A documentação do Chai: expect e should

O Chai: o site do Chai, já está `chaijs.com`. E você pode vir aqui, API, e eu comentei, acho que aqui você vai ter todos os métodos do Chai que a gente [vai] utilizar. Basicamente, o que eu mostrei pra vocês foi o método `expect` e `should`, que basicamente é utilizar... ele utiliza o formato BDD. Então, BDD, o estilo, ou o estilo do BDD, para `expect` e `should`, que pode ser utilizado. A referência da API.

Você tem alguns, alguns métodos aqui, algumas propriedades que você pode utilizar para fazer, para fazer, no caso, de fazer aquela concatenação de métodos. É possível fazer um método encadeado, onde eu posso fazer o encadeamento, que é usar o `to`, `be`, `been`, `is`, `that`, `which`, `and`, `has`, `have`, `with`, `at`, `of`, `same`... eu sei. Você pode usar qualquer um desses caras, que eles não vão resolver nada. Eles não retornam basicamente nada. Eles servem só para você fazer isso aqui que a gente fez: isso `to.be`, que é o `a`, na verdade, que responde. Vocês: se eu utilizar só o `a` aqui e vou dar um... ele só, loucura, ele vai funcionar da mesma forma, porque eu fiquei de... o ponto que eu vi aqui, me vi só para facilitar a leitura. Só esse `expect`, `sum`, `to.be`... é igual.

Você espera que o `sum` seja igual àquele valor, ou não seja aquele valor, ou não para um erro. Esses métodos, ele serve só, só como TI mesmo, só pra ver, como o próprio disse, pra você poder fazer o encadeamento com outras propriedades que retornam valores, que são o `not`, está aqui. Quando você quer pegar um valor, então, aí: eu espero que o `foo`... dê um zoom aqui pra você poder visualizar: `expect(foo).to.not.equal('bar')`, espera que essa variável não tenha esse valor. Não vai, `expect`, define que essa função `to.not.throw(Error)`, daquela, não... para o erro. Eu espero que o `foo`... `to.have.property('foo')`, ou seja, de que ele tenha uma propriedade de `foo`. Ele tem a propriedade, o objeto aqui, e foi expulso, mas ele espera que tenha uma propriedade chamada `foo`. Então ele disse que vê que tem, e, como posso continuar: `not`, que em `equal`, vai estar, ele não seja igual a `'baz'`, [a] propriedade de elevação. Ok.

Melhor assim: é legal para você conhecer esses caras, pra você conhecer a documentação deles, pra você dar uma lida também mais a fundo e entender esses outros métodos, que basicamente é pra você fazer [a]sserção e [a]sserção. Eu quero [que] alguma coisa não seja igual: eu utilizo o `not`. Se eu quero utilizar, uma faz uma verificação profunda, eu utilizo `deep`, por exemplo: `expect(foo).to.deep.equal`. Então o `foo` vai ser um objeto; ele espera que ele seja igual a esse objeto aqui. Aí: `expect(foo)`, que tem uma propriedade, que é o objeto que tem uma propriedade, que o objeto tem uma propriedade, mas seja igual que o `x`. Aí `to.have.deep.property('foo.bar.baz')`, aí foi um ponto a ponto `baz`, ou seja, acessando esse objeto aqui, o valor dele seja quem? O uso, o `x`.

Então você pode ver que assim você consegue testar objetos, você consegue testar propriedades, valores que você não quer que dispare, que tenha qualquer um desses valores, o `any`, por exemplo, `to.have.any.keys`... aí qualquer uma dessas chaves. Quando um objeto `all`, está tendo todas essas chaves. Então você pode... o `a`, no caso, que ele utilizou, `a`... pra ver se é uma string, é um objeto, `undefined`. Então você pode utilizar todos esses métodos aqui para fazer todas as asserções. Você vê que o método puxar, ele, ele é bastante, ele é bastante poderoso, que tem bastante coisa que dá pra gente fazer aqui. Ele tem bastante propriedades.

## O assert do Chai

E uma outra parte do método, uma outra, uma outra, uma outra parte do método do descalabro, no caso do Chai, é utilizar também o `assert`, que é o mesmo formato que a gente tem lá do Node, né, pra você utilizar o formato de TDD, e utilizar o formato de asserção. Aí, então, você utilizar a expressão que você quer, e a mensagem. Então, se o `foo` for diferente, `'bar'`... ele mostra mais... `foo`, `'bar'`... ele mostra que o... a nossa mensagem tinha reis e reis, então uma rede em branco também sou reis.

Então você vê que ele tem vários métodos também, procede que você pode utilizar com Chai. Então, o Chai é uma ferramenta bastante poderosa para escrever as asserções de teste, e é bastante interessante para você dar uma olhada nela, pra você ver como funciona melhor essa parte de testes, ok.

No próximo vídeo vai continuar vendo algumas outras coisas sobre o teste. Vamos ver sobre a documentação do Mocha e vamos entrar em code coverage, ok. No próximo vídeo, então, nós continuamos. Um abraço.
