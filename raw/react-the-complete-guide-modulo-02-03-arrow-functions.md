# Trabalhando com arrow functions

Você aprendeu sobre let e const; outra coisa, outra construção que você vai ver muito neste curso, são as arrow functions. Essa é uma sintaxe diferente para criar funções JavaScript. Uma função JavaScript normal, claro, se parece com isto, com a palavra-chave function. Você também pode conhecer uma sintaxe em que você tem var myFunc igual a function.

Agora, uma arrow function se parece com isto. Aqui estou guardando-a numa constante e então, do lado direito do sinal de igual, essa é a sintaxe da arrow function: uma lista de argumentos, aqui nenhum, mas poderia conter alguns argumentos, e então uma seta, ou seja, um sinal de igual e um sinal de maior que, e então o corpo da função. A sintaxe da arrow function é um pouco mais curta do que a sintaxe normal, já que omite a palavra-chave function, e ela também, e esse é o grande benefício, resolve muitos dos problemas que você costumava ter com a palavra-chave this em JavaScript.

Se você já trabalhou um pouco com JavaScript, provavelmente sabe que a palavra-chave this nem sempre se refere àquilo a que você esperaria que ela se referisse enquanto escrevia seu código. Quando você usa this dentro de uma arrow function, ela sempre mantém seu contexto e não o muda de forma surpreendente em tempo de execução.

## Na prática, no JSBin

Então, vamos agora para o jsbin ver essa sintaxe de arrow function na prática. De volta ao jsbin, vamos criar uma função normal, printMyName, assim. Agora, aqui podemos, claro, exibir console.log de name e passar name como argumento. Agora, se eu chamar printMyName assim e apertar Ctrl+Enter, recebemos undefined, porque não passamos nada para ela. Fazemos o mesmo com Max passado como argumento, recebemos Max.

Agora, o equivalente em arrow function é guardá-la como uma constante chamada printMyName. Ela também poderia ser criada com let, se você planeja reatribuir esta variável. printMyName como uma constante. E agora não esqueça de adicionar esta seta entre a lista de argumentos e o corpo da função. Se você agora limpar e rodar isto de novo, ainda vai ver Max. Então aqui ela se comporta exatamente do mesmo jeito. Agora, a questão da palavra-chave this é algo que você vai ver ao longo do curso. Ela se torna importante assim que você adiciona funções a objetos, claro.

## Variações na lista de argumentos

Antes de tudo, deixa eu te mostrar algumas alternativas a esta sintaxe, porém, quanto à lista de argumentos, para ser preciso. Se você recebe só um argumento, como fazemos aqui, você também pode usar um atalho de omitir os parênteses em volta dele. Isso só vale para exatamente um argumento, porém, não para mais e não para menos. Aqui você ainda vai ter o mesmo resultado.

Se você tivesse uma função que não recebe argumentos, isto não é sintaxe válida. Você precisa passar um par de parênteses vazio, assim. Se executarmos isto agora, também ainda vemos Max. Então isto funciona. Se você tem mais de um argumento, você também precisa de parênteses. Então name e age assim não vai funcionar. Você vai precisar envolver isso em parênteses. E agora você poderia exibir name e age e passar os dois como argumentos aqui. Então essas são duas sintaxes diferentes que você pode ver quanto aos argumentos.

## Variação no corpo da função

Também existe uma alternativa quanto ao corpo da função, ou seja, do lado direito da seta. Obviamente, muitas funções só retornam algo. Então digamos que aqui queremos na verdade multiplicar algo, e recebemos um número como argumento. Agora queremos retornar number * 2. Obviamente, o que podemos fazer é dar console.log no resultado de multiply, ou seja, no que é retornado por multiply, e passar dois aqui. Se eu agora limpar isto e rodar, devemos ver quatro, e vemos.

Se você tem esse caso em que tudo o que você faz no corpo da sua função é retornar, e não tem nenhum outro código ali, você pode omitir as chaves e escrever isto numa linha, e então você também tem que omitir a palavra-chave return. Esta é uma versão bem curta de escrever esta função. Ela fica um pouco mais curta se aproveitarmos o atalho de remover os parênteses em volta do argumento único. E agora o que isto faz é que ainda retorna o resultado deste código; aqui só omitimos a palavra-chave return, e a temos omitida. E temos uma forma bem concisa e curta de escrever uma função que recebe um ou mais argumentos e retorna algo. Então aqui, limpar e rodar isto ainda resulta em 4.

Então essa é toda a sintaxe que você pode ver, e a arrow function, em geral, é algo que você vai ver muito. Você viu as várias sintaxes. Você não tem que lembrar de todas elas agora. Só esteja ciente de que existem sintaxes diferentes e, se então as usarmos, elas vão voltar rapidamente à sua mente e você vai saber por que usamos uma dada sintaxe.
