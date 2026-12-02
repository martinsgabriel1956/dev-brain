# Mais eventos por elemento: listeners cumulativos, onclick, removeEventListener e eventos de formulário

Olá. Estamos com um curso de JavaScript Ninja, eu sou o Fernando Daciuk, que nós estamos falando sobre eventos.

## Listeners são cumulativos

Bom, a gente viu, então, [n]o último vídeo, que a gente consegue utilizar algumas vezes. Só que uma coisa interessante: ele já havia escrito aqui como addEventListener, ele é o método, né? Você consegue atribui mais de um evento para o mesmo elemento.

Então, por exemplo, posso remover os eventos do span e da div, só para facilitar a visualização. Vou repetir aqui o código do elemento, do evento do link, ou seja, vou criar um novo evento aqui. Então: "Novo evento, clique no botão". Que acontece? Eu criei um evento aqui, listener no evento para o a, que ele vai receber um click, certo? Ele vai clicar [a] primeira vez e vai alertar "clicou no a". E depois estou colocando no segundo addEvent, evento nele, dizendo "Novo evento, clicando aqui".

O que você acha que vai acontecer? Você acha que esse evento aqui vai disparar de novo, vai disparar dois alerts? Ou você acha que esse de baixo aqui sobrescreveu o de...? Quem será que vai acontecer? Vamos ver o que acontece. Se eu clicar aqui no link, ele: "clicou no a", ok. E "Novo evento, clique no a".

Então, olha só: você percebe que os eventos de House... eventos, no caso utilizando o addEventListener, eles são cumulativos. Então você consegue criar vários eventos para o mesmo elemento, e todos esses eventos vão ser disparados, a todos esses eventos vão ser disparados. Então você pode ver que esses eventos são cumulativos.

## A propriedade onclick sobrescreve

O que acontece? Eu vou comentar esse código aqui, porque qualquer tipo de atividade... de novo, não é legal deixar o código comentado assim no teu projeto, tá? Se você tiver usando um projeto real, não deixe código comentado muito o projeto. Beleza? Se você for comentar, apague ele de uma vez. Nesse caso, daqui a pouco vai voltar com ele, por isso que vou deixar de comentar aqui. Mas assim é.

Antigamente você podia comentar aqui todo o código. Ou melhor, vou extrair aqui para um lugar separado, só para removê-lo aqui, carro um código comentado. Tá aí, para depois [a] gente volta com tudo. Que acontece? Antigamente você podia atrelar eventos dessa forma. Comentei o outro alert.

Para colocar, já está definido, cria um link. Aí eu poderia fazer isso daqui a pouco, vão querer passar a função na C. A minha função de clique do evento, ou crie por lá, está. Eu poderia fazer isso aqui da mesma forma, como a... de um jeito diferente. Só pra você poder visualizar aqui. Isso aqui vai funcionar. Vamos ver, cliquem lá. Olha só: "clicando aqui, é diferente". Eu dei ok. O que aconteceu aqui? Eu... o vídeo que faltam. Teoricamente, ele deveria... ele cancela a ação aqui. O que acontece?

Antigamente você poderia fazer isso aqui. Você conseguiu colocar o listener de evento direto com a propriedade onclick, que ela era um blogueiro, um sério, no caso, que você podia aceitar um evento de crédito por lá. Só que isso aqui tinha um problema. Qual o problema? Quando você precisava atrelar um outro evento no a. O que acontece quando você precisa atrelar um segundo evento? "Clicando aqui". "Segundo evento de click".

Você vê que eu só copiei aqui. Quando eu clicar no link, ele vai ativar o segundo evento de click, mas ele não ativou o primeiro, porque isso aqui sobrescreve o todo. Sobre isso, quero ver como eu estou fazendo a atribuição: eu estou sobrescrevendo o evento. Então isso aqui é o problema de utilizar dessa forma, como antigamente se utilizava aqui. Você não consegue colocar dois eventos no mesmo elemento.

Tá, diferente dessa forma [que] a gente utilizou aqui, onde a gente pode atribuir e colocar um listener no evento, que é o método. E esse método vai fazer uma fila no nosso evento, que, quando a gente clicar no nosso elemento, ele faz... ele executa o primeiro clique, ele executa o primeiro método. O primeiro evento é esse, e então o segundo ele. Ele consegue enfileirar os eventos dentro de uma função, porque é um método. Eu não estou atribuindo, para fazer uma atribuição; estou simplesmente executando um método.

## removeEventListener e a função off

Então isso é para você ver que você consegue fazer, adicionar o evento. Uma outra coisa legal que você pode, que é interessante saber também, que você pode se tornar um evento e remover o evento. Então, como quem tinha moda no evento: basicamente da mesma forma como então adiciona, só que no lugar do add a gente vai utilizar o remove.

A grande sacada aqui é o seguinte: eu vou chamar local função chamada off, eu vou colocar ali. O que é que acontece com a função aí: você precisa passar o mesmo elemento que está recebendo o evento, e exatamente a mesma função de callback. Como é que você faz para passar a mesma função de callback?

Se você passar com uma função anônima, que eu criei aqui um evento, chamado usando a função off, e passar isso aqui, é que vai acontecer? Será que ele vai cancelar o evento? Clicar no link aqui. Opa, "clicando lá", novamente "clique lá". Ou seja, ele não funcionou o off. Por quê?

Porque uma função, a gente saber que uma função, ela é o objeto, escrito que a gente aprendeu isso é uma função, ela é um objeto em JavaScript. Eu não consigo removê-lo, disse ele, se eu não passar o mesmo objeto. Eu preciso que seja o mesmo objeto. Que eu vou fazer: então eu vou extrair essa função aqui para uma função externa. Vou chamar de handleClick. Aí eu vou passar aqui Click, eu vou passar ela aqui também no off.

Então você está vendo que eu estou fazendo o quê? Então o que eu estou fazendo aqui: eu estou atrelando um evento de clique para essa função handleClick, para dizer que clicou lá. Eu vou ter que tirar o off daqui para você visualizar [que] isso aqui funciona. Então, clique aqui: "clicou no a", e "Novo evento, clique aqui". Então ele está funcionando.

Se eu colocar o off agora, eu queria usar o off agora, ele vai fazer: ele vai atrelar um evento, e depois ele vai remover esse evento. Porque estão fazendo a mesma função. Lembra que o objeto é passado como referência quando você passa um objeto, no caso de uma função sem executar. Ela é a mesma função que estou passando, por meses, para minhas duas funções. Para o off, handleClick, é exatamente o mesmo objeto, tá igual. Ou seja, eu removi o evento click baseado nessa função aqui.

Isso significa que ele vai fazer o quê? Quando eu utilizar aqui, ele vai fazer só o alert novamente, e "clique lá". Ele não vai dar o primeiro alert, porque eles estão removendo o listener aqui. Se eu não passar a função de callback... faço aqui, André Figueiredo, por exemplo, não sei se a função de callback... ou melhor, nem pense que dá fazendo fazer. Mas se ela não passar funções de callback, que acontece? Ele vai simplesmente ignorar o meu elemento ali. Então, quando você passa essa função, descobre que aquilo se está dizendo que você quer remover o clique dessa função.

Eu posso colocá-lo em qualquer lugar, porque o addEventListener, o método, assim como... então o que eu posso: atrelar os dois eventos e depois remover um deles. Olha só, eu fui só o segundo. Eu posso mostrar isso aqui numa função e remover li em algum outro momento. Então posso criar uma função aqui: handleClick2 vai ser essa função aqui. E passar essa handleClick aqui.

Então, aqui, estou... porque é importante a gente passar aqui nos eventos uma função assim externa, é uma função pura, em vez de passar direto uma função, ao invés de passar direto uma função anônima, né? Porque você consegue fazer esse tipo de coisa: você consegue atrelar o evento, você consegue remover um evento do elemento. Então aqui eu vou remover o primeiro, a primeira lei, que dizia ele, como a handleClick aqui.

E agora, se eu quiser, posso dar um opinião ligando o 22, que ele vai fazer: ele vai simplesmente atrelar lá somente o primeiro evento lá, e o outro ele vai atrelar, e depois vai atrelar, e vai remover. Porque isso é importante? Em alguns casos, onde você precisa atrelar o evento a ter uma função e tirar futuramente, para não deixar pra lá daquele evento, ou fazer qualquer tipo de coisa que precise, que necessite remover o evento, você consegue utilizar o recurso a lista, com o removeEventListener, e funciona exatamente da mesma forma que o addEventListener.

E se, por acaso, você utilizar essa forma aqui, digamos que você utilize, só para você... para você conseguir visualizar, chamar aquilo como querySelector, data-js link. Eu vou colocar aqui o removeEventListener. Vou passar aqui só um clique. Ou seja, ele vai remover o evento que liquida esse elemento aqui. Que acontece se eu fizer isso? Se ele passar aqui e tentar clicar no link, ele vai funcionar da mesma forma, e não vai remover nenhum tipo de evento, nem o evento que vai tiver aqui.

Então você percebe que ele só funciona se você realmente passar o objeto da função que você quer remover. Então eu posso passar lá handleClick2 e o falso aqui, e daí ele vai fazer somente um clique no... somente a ação do primeiro... do primeiro clique, tá, aqui, para você conseguir ter a visualização do que acontece. Beleza. Bom...

## Eventos de formulário: input, keyup, keydown e change

Por hoje deu tempo. Eu vou mostrar mais algumas coisas para vocês, para que vocês possam treinar essa semana. Uma das coisas que eu quero mostrar para vocês é sobre eventos e elementos de formulário.

Eu voltei aqui um input. Vou colocar aqui text, data-js input, só para tê pois aqui. Vou remover as minhas funções aqui. Vou deixar só a função [on] e função off, que vão ser os meus organizadores do evento aqui. O meu input: o que acontece no input? Com HTML5, a gente tem um evento chamado input. Também vou passar que o elemento input, o evento input, eu vou passar a função de callback. Que acontece?

Você lembra que o this, dentro da função de callback do evento, ele representa o próprio elemento. Então o this aqui também [está] representando o próprio evento input. Eu posso usar o this.value para receber o valor cada vez que disparar esse evento input. Que é o evento input? Basicamente, o evento input é quando você começa a digitar no formulário. Então ele vai mostrar para mim no console o valor [do] input a cada vez que eu digitar. Vou ver se aqui funciona.

Se eu começar a digitar aqui, olha só, no console ele mostrando aqui os valores, ele vai mostrando os valores atualizados ali. Então eu posso digitar qualquer coisa aqui, que ele vai mostrando pra mim o valor digitado. Todo dia tem o F. Agora tio. Ele tem o FB, e então ele vai mostrar para mim sempre o value do campo. Esse é um evento que tem por inputs.

A gente tem também um evento chamado [keyup], que é o que ele quer porque até, quando você pressiona a tecla, solta. Então você pressiona uma tecla, soltou, aí ele vai mostrar o valor exato. Se você pressionar várias vezes e soltar... Mas quando você pressiona, fica pressionado e só depois solta, aí ele vai mostrar no final. Esse é o keyup, tá.

Temos um evento [keydown], que... que são eventos de teclado, já que ele é o quê? Quando você... quando você pensar numa tecla, quando você abaixa a tecla, quando você clica nela, ele já mostra. Aquele evento estava sendo assaltado, e só estou segurando o idiota aqui. Ele está mostrando várias vezes.

Então a diferença do carro é porque é o keyup: up é pra cima. Então, quando você aperta a tecla e a tecla volta, a tecla sobe, e o keyup, aí você vai entrar na função de callback e vai fazer o que tem que fazer aqui. E no final, é quando você clica, quando você simplesmente aperta a tecla. Quando você aperta a tecla, ele vai entrando. Essa função de callback, que vai executar o que tiver que fazer ali. Tá, são alguns eventos daqui do formulário. A gente vai ver mais coisas legais sobre eventos, tá, aqui só para você entender o funcionamento disso.

Vou criar aqui um select. Eu não vou colocar nele... vou colocar algumas opções aqui: 2, 0 e 3. Vou chamar select de Black Mesa. Eu vou atribuir um evento nele. Que acontece? Eu tenho aqui o meu select, agora com os valores 1, 2 e 3. Se eu vim aqui criar um evento para esse select, vou criar um evento lá: pro data-js select, o evento, que o evento tem é quando eu mudo o valor do que está a mudar.

Então, quando eu mudar o valor do select, o que vai acontecer é que ele vai mostrar o valor que ele atualizou no select. O this.value. Você executar aqui. Olha só, tenho valor. Mudei pro 2, só lhe mostrando um console no. Mudei pro 3, ele mostrou o três. Em que ele faz muito fixação de valores, que eu posso fazer aqui.

Eu posso fazer, por exemplo: document.querySelector, data-js input, .value vai receber this.value. Ou seja, o input vai receber o valor... o input vai ser o valor que foi selecionado no meu campo. Então o que ele quer é que você leve 2: ele preencheu com 2. Ou 3, ele preencheu com 3. Cliquei não, ele preencheu como está. Então, basicamente, é isso que acontece.

## Desafio da semana 25

Assim, quem consegue utilizar alguns eventos. Vai querer mostrar mais esses eventos para vocês, para que vocês possam treinar essa semana. Essa questão de eventos: dá uma olhada naquela página da internet onde tem os eventos. Pegue alguns eventos lá, dá uma maturidade legal com eles, para que vocês possam entender bem como funciona essa parte ali de eventos do JS, que atrela eventos a outros elementos. E faço bastante, bastante, peço para que você possa entender bem essa parte de eventos. Ligados? Que beleza.

Bom, desafio da semana 25 já está lançado. Essa aula foi um pouco mais longa, mas foi importante para que você pudesse entender a questão dos eventos do JavaScript, como utilizar de forma correta, como fazer e de forma correta, e essa semana espero que você treine bastante. O desafio já estava lançado, da modalidade no ano que vem tem coisas legais para fazer. Beleza? Um grande abraço e até semana que vem.
