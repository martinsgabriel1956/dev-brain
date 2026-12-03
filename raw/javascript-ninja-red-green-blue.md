# Entendendo o ciclo Red, Green, Blue

Olá, voltamos com um curso JavaScript Ninja, Fernando aqui, que nós estamos aprendendo um pouco sobre testes. Está? Basicamente, como eu falei no último vídeo, a premissa principal de testes é você utilizar as formas Red, Green e o Blue, Refactor.

Então, o Red vai ser o teste que você vai escrever, que vai quebrar, o Red. E o verde é um teste que vai passar. Você vê que até no Mocha, quando a gente utiliza ele aqui com um teste que passe, você vê que o resultado é verdinho. Exatamente por isso, porque o resultado é o verde que você está fazendo. E o Refactor é ele que vai manter tudo funcionando da forma como deveria estar funcionando.

## Segundo teste: a soma de 1 e 9

Ou seja, nós temos um método passando. O que é o método? O módulo `sum` deveria ser uma função. Então isso passou. Por aqui, nós escrevemos e dissemos que esse nosso método era uma função. O próximo passo é escrever um outro método, do que o outro, outro `describe`.

Então, qual seria outro teste, que é basicamente o teste que eu devo escrever aqui, [que] quebre aqui essa função, no caso, né? Ela vai receber... ela vai receber dois parâmetros. Ela vai receber dois parâmetros e ela deve retornar a soma desses dois parâmetros. Então, se eu passar 1 e 9, por exemplo, ele deve retornar a soma desses valores. Teve uma edição britânica, tendo, por exemplo, 10 pés. Então, quando eu passar 1 e 9, o `sum` deveria retornar 10, está?

Então vamos lá: baby steps. Então eu espero que, quando eu chamar, o executar, ele faça um e nove [por] parâmetro, ele, espero que isso seja igual: `to.equal(10)`. Olha que legal. Então eu espero que, executando a função de soma, `expect`... eu espero ter o valor que eu espero. Espero que essa ação seja igual a 10.

Feito isso, o que eu vou fazer? `mocha` novamente, o Mocha. Que ele vai fazer: ele vai dizer que eu tenho um teste que passou e eu tenho um teste que falhou. O teste [que] falhou, que ficou em vermelho, é esse último que eu escrevi. Exatamente porque eu não tenho nenhum retorno desse aqui. Ele vai dizendo que você achou errada: espero que `undefined` seja igual a isso. Ou seja, eu ando falando, porque é o valor que ele está retornando agora. A função não está retornando nada. Por isso, você lembra que uma função em JavaScript, quando ela não tem retorno, ela retorna `undefined`. Então aqui ele está dizendo que esperava que ele fale de seus jogadores. Você que, na verdade, espera que o `undefined` seja igual a 10.

## Green com o mínimo: return 10

Que eles vão fazer? A gente fez a parte Red. Agora ele vai fazer o Green. Você, a gente precisa fazer isso passar com o mínimo de código possível, utilizando baby steps. Como funciona? Bom, eu tive a minha função. Quando eu conheci Bill 2, eu vou retornar 10.

"Mas essa função não deveria somar?", você me pergunta. "Essa função deveria somar os dois valores ali; por que você está retornando direto?" Bom, o que [eu] disse no meu teste aqui? Mas deve estar dizendo que, se eu entrar com um e nove, ele deve retornar dez. Só que agora preciso escrever com um mínimo de código possível. Não vou escrever nem uma hora; pensei, eu sei que eu posso entrar na densidade. Então você vai escrever baby steps, retornando simplesmente dez para a função, que é exatamente o que você está esperando aqui. Isso vai passar. Vai passar? Executa um `mocha`. Que acontece agora? Dois testes que passaram.

Isso significa que eu terminei uma implementação? Não, significa que você ainda precisa fazer mais testes. Você precisa fazer mais testes. Quanto mais testes você tiver na aplicação, melhor ela vai estar documentada, porque você pode perceber que está aqui como você encara uma documentação: a adição deveria retornar uma função, deveria retornar 10 quando eu passar um e nove. E agora, com um e nove passando, agora ele pode escrever um outro teste.

## Terceiro teste: 2 e 3 deveria retornar 5

Vamos lá, vamos escrever um teste diferente, dizendo que são cinco, o PS 2 e 3. Então, quando eu passar 2 [e] 3 [por] parâmetro, ele deveria retornar cinco. Eu sei que vai acontecer: `expect` `sum` 2... passo 2 [e] 3 [por] parâmetro... `.should`... Então espero que, assim que eu executar a função `sum` e passar dois [e] três, preparei muito, para ela, eu espero que o resultado seja cinco.

Se eu executar o Mocha, [o que vai] acontecer? Aquele teste vai quebrar, porque a minha função, ele só está retornando dez. Ou seja, o valor esperado era 5, só com o valor retornado é 10: "eu espero que seja igual a cinco". Como é que a gente faz, quando ele esteve aqui, para que ele venha a funcionar?

Então agora eu preciso passar por parâmetro aqui os valores: [`num1` e] `num2`, eu vou somar [`num1`] mais `num2`. Essa é a menor quantidade de código que eu posso escrever pra que esses testes passem, a menor quantidade que eu preciso escrever para que esse teste passe. Estou fazendo o retorno de um dos dois. Isso aqui, você vai executar um Mocha, ele vai passar. Por que ele passou?

Quais são os meus testes, suas melhores séries? Então é verificar, primeiramente, [se o `sum`] é uma função. Beleza, ele retorna uma função. A ele... lembrando também que os próximos testes que você escrever não podem, não devem quebrar os anteriores. Os anteriores devem continuar passando normalmente. Então, o teste anterior era: se eu passasse um e nove, deveria retornar 10. Ou seja, agora está retornando 10 normalmente. Ele já está somando 2 e 3, deve retornar cinco.

## Quarto teste: erro se receber só um parâmetro

Quais são as outras premissas do nosso código? Aqui: os dois parâmetros passados estão sendo número, certo? E eu preciso desses dois parâmetros passados. Então eu vou escrever um teste para testar, para ver se o meu código, se o meu módulo, está preparado para receber dois parâmetros ou não.

Eu vou: na adição, [deveria] retornar um erro e se receber [só um] parâmetro. Então, deveria retornar o erro se ele receber só um parâmetro. Eu escrevi aqui minha função, que vai ser minha função de callback. Eu vou fazer, então, meu teste. Então eu vou passar aqui o `sum`; vou passar só um por parâmetro. Eu espero que ele seja um `Error`, ou seja, espero que isso aqui retorne para mim um erro. Como eu faço aqui retornar?

Da primeira coisa, então, que ele teste fez: a parte [de] escrever outro teste. Como executar um Mocha? Ele deve... não deveria passar. O que aconteceu aqui? Manter a mesma orientação que te contei antes. Sei que ele errou; ele deveria executar um `mocha`, ok.

Então, eu espero que não seja um erro. Por que? Porque ele não está retornando o erro agora, porque eles estão passando um único parâmetro e ele está somando um parâmetro com o outro. Então, o que eu preciso fazer? Eu preciso escrever o mínimo de código possível para retornar o erro se os dois parâmetros não foi passado.

Então vamos lá: isso, `!num1 || !num2`, ou seja, se algum desses dois não for passado, ele, nenhum, eu vou colocar aqui: "Passe 2 números por parâmetro". Então `new Error`... eu e o objeto no JavaScript. Você pode utilizar, está, utilizando `new`, passando uma frase pra ele, que você consegue pegar o erro. Então aqui, na verdade, eu estou esperando que isso aqui me retorne o erro.

Agora, executando o [`mocha`], ok. Isso aqui vai passar, porque ele está retornando o erro corretamente. Se você der um `console.log` aqui dentro, `sum(1)`, por exemplo, só pra você poder visualizar o que ele retorne: ele só retorna um erro do tipo "Passe dois números por parâmetro", da linha. Retorna a mensagem de erro pra você, só para você conseguir visualizar.

## Quinto teste: erro se o parâmetro não for número

Então, beleza. Agora a gente já está retornando o erro. Tem mais alguma coisa que [a] gente precisa testar nesse nosso código? Tem mais alguma coisa que a gente precisa fazer para que o nosso código funcione? Tem: a gente precisa que esses dois números passados por parâmetro, eles sejam, de fato, números. Eu garanto que eles sejam, de fato, um número? Se eles não forem números, ele não deve fazer a soma correta.

Então, eles são... [deveria re]tornar um erro e... está aí. Então: deveria retornar um erro se o parâmetro não for um número. Exato. Então eu espero que seja uma caução, passando, por exemplo, `'a'` e o `'b'`, por exemplo, por parâmetro ali, se `to.be.an`... Ou seja, eu espero que, se eu passar `'a'`, `'b'`, vai ser um erro.

Executando o Mocha, quebrou o nosso teste, dizendo que esperava que `'ab'` fosse um erro, porque ele nunca pensou aqueles dois valores pra gente. Eu passei dois valores que ele tinha com o nosso módulo. O modelo está fazendo: se algum dos dois números não for passado... ele vai somar, né? Quando eu passei duas strings, então ele vai concatenar. Ele concatenou. Mas ele deveria retornar um erro, porque eu não quero que ele some isso. Então ele deve retornar um erro.

Como é que ele vai fazer? Agora ele precisa fazer a implementação para não deixar o nosso módulo... não aceitar erros passarem, [não] vamos passar pra frente isto, serem somados no caso de terem um caractere, nada, né. A gente precisa, pra isso, retornar o erro. A gente vai fazer isso no próximo vídeo.
