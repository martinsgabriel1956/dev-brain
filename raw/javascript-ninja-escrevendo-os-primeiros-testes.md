# Escrevendo os primeiros testes

Olá, voltamos com um curso JavaScript Ninja, jogando na meia final do Brasil. Agora nós estamos aprendendo a escrever testes em JavaScript. Estavam lá na última aula, então, no último vídeo, você viu que você precisa tempo, antes de começar a escrever os teus testes, antes de começar a escrever o teu módulo, você precisa ter bem definido o que você precisa e o que você quer com o teu módulo.

Então, só para você ter uma noção da estrutura de diretórios que eu criei. Esse `test` não é obrigatório da Mocha por padrão, como a gente vai utilizar ele pra desenvolver os nossos testes, ou para rodar melhor dos nossos testes. A única coisa que você precisa é que os teus testes estejam dentro do diretório `test`. Mas também não é obrigatório, mas é interessante manter um comando e um padrão, deixar um diretório `test`, que é o de verificar todos os teus testes. Então, estavam lá.

## O primeiro teste: o módulo deveria ser uma função

Feito isso, que é o primeiro teste que eu preciso fazer: eu preciso saber se esse meu módulo, esse meu módulo `sum`, ele vai me retornar uma função, que a função que iniciou os meus testes. Então vou colocar aqui o primeiro, a descrição do meu primeiro teste: o módulo deveria ter uma função.

Normalmente, isso aqui vai escrever em inglês. Quando você tiver, quando você tiver pelo menos três espécies, isso aqui normalmente você escreve em inglês, porque o módulo que vai utilizar para fazer testes, ele vai em inglês, que é o módulo `expect` e o módulo `should`; já já vai ver como é que funciona ele, está? Então, basicamente, o módulo `sum` deveria [ser] uma função, que ele escreveria, começa com um `should`, que deveria: "should... Mode lhe subi no chão", estava sendo uma função. Então o módulo `sum` deveria ser uma função em módulos.

Então a gente precisa incluir o módulo nos nossos testes. A gente vai incluir ele, está? Vamos chamar de edição. Como fazer um `require` aqui. Vou voltar um diretório, pegar na pasta `src`, `sum.js`. Isso aqui vai incluir esse arquivo `sum.js`; é esse cara que vai ter que suportar uma função pra gente. Então eu estou dizendo que o módulo `sum` deveria ser uma função, e a função que vai ser executada.

Como que eu utilizo, que eu criei os meus, os meus primeiros testes? Primeiro eu preciso verificar se esse teste é verdadeiro ou se esse teste é falso. Como é que eu vou fazer para verificar se esse teste é verdadeiro ou falso?

## Chai e as asserções

A gente precisa utilizar... a gente vai precisar utilizar um cara que vai ser um módulo chamado Chai. Existem vários módulos para fazer o teste, mas a gente vai utilizar um módulo chamado Chai, que é o módulo que a gente vai utilizar para fazer as nossas asserções. Está? O que são as asserções? As asserções é algo que vai acelerar, ou algo que vai garantir, que aquilo, aquilo que você está escrevendo, é verdadeiro, ou é real. Então, o módulo que a gente vai utilizar para fazer os nossos asserts, o módulo Chai.

Para tê-lo, Chai, aqui no nosso, no nosso módulo, precisa criar o nosso `package.json`. Então eu vou criar ele com um objeto ali. Basicamente, eu queria um backup e basicamente criar um arquivo `package.json`, ele, me colocar isso aqui, colocar a chave na linha de trabalho, fechado. Só isso. Porque para a gente poder instalá-los no nosso módulo, que ele: `npm install --save-dev chai`.

Porque eu coloquei `--save-dev`? Você lembra que na última noite, na última aula, eu mostrei que você deve utilizar o `--save`... o `--save-dev`, ele vai salvar o teu módulo no `package.json`. Olha só, ele vai tirar uma entrada `dependencies` e vai colocar o teu módulo. Como nós vamos utilizar testes somente [como] o módulo de desenvolvimento, então, ao invés de utilizar o `--save`, você utilizou `--save-dev`, que ele vai salvar um módulo só que isso só aqui como `devDependencies`, ou seja, dependência somente de desenvolvimento. Você não usa em produção. Na produção, você só executou um módulo, está, mais para desenvolvimento. Você utiliza, você utiliza essas ferramentas de teste, no caso, o Chai é a ferramenta que [a] gente vai utilizar para fazer as nossas asserções.

E aqui no nosso arquivo de teste, a gente vai incluir ele. A gente vai [pegar] com ele como `expect`. A gente vai ver: `require('chai').expect`, porque ele vai pegar esse `expect` de um módulo. Eu vou mostrar para você que deve discutir essas loucura que você já vai entender isso aqui. Só para você saber que o Chai é o cara que vai servir para fazer as nossas asserções.

## TDD e BDD

Somente nós vamos utilizar um formato conhecido como BDD, ou Behavior Driven Development, que é basicamente Desenvolvimento Guiado por Comportamento. Então, basicamente, o que é ele? É basicamente o TDD, está, escrito de uma forma bonitinha. Eu vou mostrar pra você ver a diferença do TDD, ele, no TDD. Já já da primeira eu vou mostrar funcionando, e depois eu vou mostrar as diferenças de BDD e TDD, BDD e TDD. Basicamente é a mesma coisa, tá? O BDD é só uma forma um pouco diferente [de] você escrever os testes. Eu vou mostrar pra vocês.

Então, a gente vai escolher o TDD, ou BDD, por padrão, e já vamos poder fazer as nossas asserções, e você já vai entender mais ou menos como ele funciona. Então vamos lá que eu vou fazer.

## expect(sum).to.be.a('function')

Aqui eu escrevo o `it`, a função que vai executar o meu teste, e agora vou escrever a asserção que vai garantir que o meu teste funciona. Então eu vou usar aqui o `expect`, que exporta uma função pra mim. Então: eu espero que o `sum`... `sum` `to.be.a('function')`. Isso significa isso aqui: eu estou dizendo que eu espero que o `sum`... eu estou esperando que o `sum`, que é essa, esse meu módulo aqui, está `to.be`, ou seja, que ele seja ser uma função. Então espero que, eu espero que o `sum` seja uma função. É isso que se mete que esse modelo aqui é: espera.

Daqui a pouco vou mostrar da onde que eu tiro também, sei, esses parâmetros aqui, está? Você vê o que é um formato. Ele deu o formato de ideia basicamente aqui, você que ele de forma fácil a leitura.

Sei que posso escrever basicamente usando ideia de que eu iria, basicamente algo assim: `assert`, e fazer do The Lancet. Aí você escreveria assando no, ou algo assim, em cada opção. Pior são gafanhotos. Basicamente alguma coisa assim que você descreveria a tua frase. No caso, eu não está fazendo muita coisa já, mas só para você ter uma ideia do que seria o formato TDD.

Aquilo que você faria: um `assert` com um módulo específico de `assert` que suporte essa função `assert` da Sony, que aqui não tem nenhum `assert`. Eu estou colocando como exemplo. O primeiro parâmetro, novamente, a função; o segundo parâmetro é o que você vai, e o que você vai testar. Ou o primeiro parâmetro é o que você está testando, o que você espera, e o segundo parâmetro é um valor que você passou, ou algo assim. Eu vou mostrar exemplos mais claros sobre isso. Eu, [a] gente tinha [que] testar TDD para você entender como funciona. Então, é uma má gestão, complicando demais, apaixonante. Vou tentar deixar mais fácil.

A gente vai utilizar a internet: eu espero que `sum` seja uma função. Fazendo isso, eu vou fazer o quê? Eu vou executar um `mocha`, simplesmente executar um `mocha`. Como eu tenho a minha pasta `test` aqui, ele automaticamente vai executar o teste que está dentro desse diretório. O módulo, como ele está pegando aqui, o `sum`, ele vai esperar que isso aqui seja verdadeiro.

## Red: o teste falha

O que acontece? Se você vê que o teste falhou. Isso aqui ficou melhor, olha só: ele aparece bem aqui, e aqui embaixo aparece, então, o teste. Ele disse que nenhum teste passou e um teste falhou. E o teste que falhou foi o meu primeiro teste, que eu tinha escrito, né. Ele deu um erro de asserção. Ele estava dizendo que esperava que o objeto seja uma função. Do `expect`, simplesmente um objeto em branco seja uma função, porque a gente não tem isso. Eu, a gente fazendo um `require`, mas a gente não tem esse cara exportado.

O que a gente precisa fazer? A gente vai utilizar algo que a gente utiliza em TDD, chamado baby steps, que é você fazer com que o teste passe com o mínimo de código possível. Então, a base do teste é você falou o seguinte: você escreveu um teste que falhe, exatamente como a gente fez, para uma funcionalidade que você precisa. No caso de eu preciso que seja uma função. Então eu vou escrever um teste esperando que meu `sum` seja uma função. Mas eu não tenho `sum` como uma função ainda. Não tem problema: eu escrevo [o] teste dizendo que eu espero que ele seja uma função. Eu vou escrever um mínimo de código possível para que esse cara me retorne uma função.

## Green: module.exports com o mínimo de código

Como faço para exportar um módulo no Node? Eu utilizo o `module.exports`, e eu vou simplesmente exportar uma função utilizando o `module.exports`. Lembrando: sempre utilizar o `'use strict'` no começo dos arquivos. Por enquanto, a minha função não está fazendo nada. Eu simplesmente disse no meu teste que eu esperava que o retorno disso aqui fosse uma função. Eu [estou] exportando uma função aqui desse meu método. Ok?

Se eu vou dar um `mocha` novamente, aquilo que vai acontecer agora... olha só que loucura: ele vai passar. Ele disse que meu teste passou. Ou seja, isso significa que eu escrevi um teste esperando que o `sum` me retornasse uma função, e o teste primeiramente falhou, porque eu não tinha nada.

## Red, Green, Refactor

Essa [é a] ideia principal do teste: é o teste, ele tem basicamente três partes, que o Red, o Green e o Refactor, no caso, está, onde podemos chamar de Blue. Ele tem três pontos, onde e quando o teste falha. Então, a primeira coisa que você precisa fazer é fazer o Red: escrever um teste que venha a falhar. Segundo passo: com um baby step, ou seja, escrevendo o mínimo de código possível, fazer com que aquele código venha a passar.

Então o teste precisava ser uma função. O que eu preciso é que esse meu método retorne uma função. Eu escrevi um método que retorna uma função. Entrei no método Green, e agora o Refactor. Que é Refactor? Refactor é um... o Refactor que se segue: você reescreve o teu código de forma a remover a duplicação, ou melhorar o teu código, mas o que você não escreve a funcionalidade nova, está, independente do tamanho do refactor.

No nosso caso aqui, nós não vamos fazer refactor ainda, porque nós não temos nada pra refatorar. Nós só temos isso, pois só estamos exportando uma função aqui. A única coisa que [a] gente pode fazer, talvez, seria criar um fundo de solução para separar, só isso, pois `sum` aqui. Basicamente isso, só pra gente ter essa função separada de um reflexo andar.

Só que os testes... se você rodar aqui `mocha`, os testes têm que continuar passando. Eles não podem falhar, eles não podem quebrar. O teste tem que continuar passando.

Então, essa é a ideia básica de você escrever um teste utilizando o TDD, ou o BDD: você escreve um teste que quebre; aí você, com um baby steps, deixe passar com o mínimo de código possível, faz que ele deve passar; e depois, quando ele ter passado, você vai refatorar para deixar aquele código melhor, e escrever novas funcionalidades. Fez isso, o próximo passo é voltar do início: fazer, escrever, desce agora para uma outra funcionalidade do nosso módulo, que quebre. Só que isso [a] gente vai fazer no próximo vídeo, porque, por isso, o nosso tempo já acabou.
