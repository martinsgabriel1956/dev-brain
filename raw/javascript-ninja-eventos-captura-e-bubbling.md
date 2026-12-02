# Eventos: o terceiro parâmetro do addEventListener (useCapture) e a função on

Olá, voltamos com o curso JavaScript Ninja, eu sou o Fernando Daciuk. Que bom. Mas vamos conversar um pouquinho agora mais sobre eventos, da qual eu já mostrei pra vocês aquela página de eventos também. Agora vai ver como funcionam alguns eventos.

## A marcação: div, link e span

Então tenho aqui algumas coisas que tinha vi, o primeiro dar até aqui, minha indicação. Tenho até aqui um script, que eu vou adicionar, esse meu script, na minha página aqui, para que ele possa ficar funcionando, e que eu vou começar a escrever o meu código JavaScript. Lembrando sempre: a IIFE e o use strict no início do teu código. Beleza.

Vou mostrar um exemplo pra vocês de algo que tinha mostrado, pra você conseguir ter uma visualização. Vou criar uma div aqui com data-js div. Dentro dessa div, eu vou criar um link com data-js, esse link. Vou colocar um... link, dentro do link, que eu vou colocar um span, com data-js span. Isso é o texto dele. Ok, quebrei aqui.

E agora na renderização. Então tenho lá minha marcação HTML, que é a div com data-js, decidido a ronda até, já tem esse link, e dentro do link, com data-js, aqui adicionado o meu script. Ele não encontrou meu script por aqui, está errado aqui, tem diretor... diretório js, js/main. E agora carregou o meu script, está aqui o meu main.js. Ok.

## Um listener de click no link

Bom, como a gente faz para adicionar um script? [A gente] já viu que [a] gente consegue fazer um document... legal, com atributo de data-js, pra poder pegá-la. Vou criar aqui uma variável, que vou passar o data-js esse link, e vou atrelar um evento. Esse cara, addEventListener, vou passar o nome do evento aqui. A função de callback vai ser executado. O que eu posso passar: um evento aqui. Eu vou colocar event.preventDefault, para prevenir ação padrão da Net. "Clicou lá". Beleza.

Tudo o que eu fiz: eu peguei o elemento, o document.querySelector, data-js esse link. Eu tenho um atributo data-js aqui, com o link. Eu peguei o texto do meu link, adicionei o addEventListener. Esse início de evento: quando eu fizer um click, ele vai executar essa função de callback, como a gente já viu. Nada muito diferente do que já viu até agora. No passado, falso.

Feito isso, basicamente, que acontece quando eu atualizar aqui e clicar no link? [O] que vai acontecer: ele vai dizer que eu cliquei no a. Se eu clicar em qualquer outra parte do a, clicar no a, ele vai dizer que eu cliquei no a. Só digo que, o que acontece, nós vamos entender o que significa esse falso aqui.

## Um listener na div: o evento propaga

Eu vou criar, então, eu vou colocar um clique na minha div. Publicidade e clique na minha div, para que eu possa clicar na div. Então: var div = document.querySelector, div. Posso falar diretamente o evento aqui, com um comício, né? Se eu quiser, posso quebrar aqui, passar o quê. Passado o que, eu posso fazer tudo colado aqui. Não é legal, porque não fica legal a visualização, mas só para você poder ver o que estou fazendo.

Leite, leite, com tudo que acontece. De verdade, nem precisa colocar aqui o evento, portanto vou utilizar isso que eu fiz como eleitor. Tive aí qualquer ideia de evento. Só vou dar um tapa e tentar aqui para você ver aqui: isso aqui em esse evento que faz parte desse elemento. Então peguei minha [div], em que iria o addEventListener do click, quando eu clicado, para aparecer, e vou passar aqui como falso.

O que acontece quando eu venho aqui clicar na div? E dizer: "Aqui, clicando aqui". Quando eu clicar no a, ele vai dizer que clicou no a, e depois aqui. Por quê? Porque o a está dentro da div. Então, quando eu clico lá, eu cliquei no a, o evento propagou para o... no a.

## O terceiro parâmetro: useCapture

Ele disse que, depois, disse que eu que era. O que acontece aqui é o seguinte: esse falso aqui, no Rio, no final da função, ele vai dizer o quê? Ele vai dizer como vai ser a captura de eventos. Se eu colocar como falso, que é o padrão dele... se você não passar esse falso ali, ele assume como padrão o que é falso. Tá, mas em alguns navegadores, nas versões mais antigas, se você não passar, ele vai dar um erro dizendo que falta um parâmetro, mas o correto é ele assumir como o falso padrão.

O que significa esse falso? Ele, no final, significa a forma como o evento vai ser capturado. Então, por exemplo, quando nós passamos como falso, significa que... o nome desse parâmetro se chama useCapture. Se você procurar na MDN por eventos, procurar pelo addEventListener, você vai ver que ele tem esse parâmetro. O primeiro parâmetro, então, é o elemento que vai ser passado, no caso aqui. O elemento aqui vai exibir o método addEventListener. O primeiro parâmetro é o tipo de evento, o segundo parâmetro é porque só foi descoberto, e o terceiro parâmetro é o useCapture.

O useCapture, o que ele vai fazer [é] o seguinte: se você tiver como true, ele vai começar a receber os eventos a partir do pai, até chegar no filho, ou até chegar no elemento que você clicou. Quando nós colocamos como falso, ele faz o caminho contrário: ele começa a aplicar primeiro no elemento que você clicou e vai propagando pra cima, até que você... até que ele chegue no elemento pai. Obviamente, se tiver a lista de eventos atrelados a esses elementos.

## A função on

Então, por exemplo, eu tenho um link gerado pelo lado da div, e o link atrelado ao a. Eu vou fazer o bem feito dele aqui, rapidinho, só pra você... só pra você poder visualizar aqui, fica mais fácil [a] visualização. Eu vou querer uma função chamada on, que ela vai receber o elemento, o tipo de evento e a função de callback. Isso vai retornar o document.querySelector. Esse alerta já vai pegar o elemento, vai atribuir o addEventListener com um evento, no caso o click que eu vou passar aqui, a função de callback e falso.

E que no final, que acontece: eu criei uma função aqui que basicamente vai substituir todo esse nosso código repetido, como aquilo que utilizam. Você pode utilizar sim, ou usei como uma... pode ser o nome que se quiser, pode ser até addEvent, pode ser o nome que você quiser.

Vou passar o elemento aqui, então: só time do elemento, que é o a, por exemplo, o que eu vou passar aqui. A função do futsal que está no addEventListener, eu vou remover daqui. Como apagar o código que está com o addEventListener: apagar, pagar esse código aqui que estava lá, e vou colocar aqui a função de... para esse cara.

Vou fazer a mesma coisa, ou para evitar... vou atribuir o clique. Vou passar a função, uma vez que não vou utilizado o veículo, de outra coisa que eu não vou utilizar. Vou passar aqui a função, porque é aí que acontece: criei uma função on. Vou aplicar, aplicar aqui, executar a função on, vou passar o elemento, o evento, que aqui é click, certo, e a função de callback que vai ser executada quando o evento foi disparado.

Basicamente, que é uma abstração para [o] nosso addEventListener. Clique aqui para não precisar ficar digitando isso aqui toda vez, que para todo elemento. Então só uma função on: elemento aqui, faço o evento, passa a função de... Então, até aqui, clicando lá e clicando aqui, certo? Se você executar aqui, o vice continua funcionando. Opa.

E quando eu digo "cliquei no a", lá, e depois quando eu digo... porque tem um evento atrelado também à div. O evento... não vi um evento no a. Eu vou colocar também o evento no span, para quando clicar no span também mostrar um alert. Tá aí: on, data-js span, o evento click, porque a função vai ser... quando preciso do evento aqui. Aqui também não. Por isso eu preciso colocar o link, que eu preciso fazer o preventDefault. Porque eu não preciso, que vou fazer o alert: "Clicou no span".

Então, o que eu fiz na tela: em três eventos, um para cada elemento na tela: pro a, um para div e um pro span, certo? Criei aqui uma função que vai abstrair, se, esse listener de evento, que vai atribuir a cada elemento aqui. Atualize a minha página, clique: clicando à div. Vai ficar só nessa. Se clicar no link, ele vai dizer que clicou no a, e clicou lá. Se eu clicar no span, ele vai dizer que clicou no span, clicou no a, porque tem um listener lá, e clicou lá. Tá.

Então você vê que ele faz o uso dele. Ele faz o contrário. Está falso, e não faz a forma da de captura, a foto de captura de cima para baixo. Ele faz do elemento que você clicou e vai subindo, vai subir no nível. Então você vê aquilo que, ele... cliquei no span, que ele fez. Ele disse que, com isso, clicou no a, e clicando aqui. Olha só, vão ficar de novo aqui para você ver o Mickey. Opa. Ele diz que, quando há igualdade, você clicar no link, clicou no a, de qualidade, e se eu clicar na div, ele...

## Com true: do pai para o filho

Se eu inverter esse cara aqui, colocar como [true], ele vai fazer o efeito contrário. Se clicar na div, ele vai dizer que... quando eu digo, se eu clicar no link, ele vai dar o primeiro clique na div, e depois vai dizer que eu cliquei no a. E se eu clicar no span, primeiro no pai, que é o que tem o evento do elemento mais acima, que tem um evento na div. Ele dispara depois no a, que é o elemento mais acima, logo depois [da] div, e depois que ele vai dizer que... que ele quer disputar normalmente.

Dificilmente você vai usar isso daqui como true. Basicamente, quase sempre, cem por cento do tempo, dificilmente você vai usar o computador. Que você vai usar como falso, e sempre listado como padrão, como falso. Você vai utilizar como falso e na maior parte do tempo. Então você pode deixar como falso, sem problemas.

Novamente, quando você quer clicar alguma coisa, você quer clicar no próprio elemento, a não ser que, por algum motivo, você queira ficar fora daquele elemento e não queira que o clique venha nele. Aí você pode utilizar. Você pode passar esse terceiro parâmetro aqui do addEventListener como true. Está fora isso, você vai utilizar sempre como falso, e aqui já foi.

## Abstrair o código repetido numa função

Aprendemos também como fazer uma abstração, uma forma de abstrair uma função para quem não precisa ficar repetindo o código toda vez. Isso: tem um código muito grande que você tem que repetir a todo momento, o que você faz? Você consegue pega todo o código que você tem, que é... que repete, o código que repete, extrair para uma função, como eu fiz aqui. E nessa função você consegue passar parâmetros para ela, para poder receber.

Então, lembra que a gente sabe, quando a gente estava vendo sobre a programação funcional, a gente viu que ele consegue passar funções por parâmetro. Então o que eu passei: uma função literal para a função... literal, que é a função de callback, e passo ela temporariamente pro listener, sem executar, para que, quando ocorreu o evento nesse elemento, essa função de callback, ela vai executar.

Então você vê que eu deixei uma função genérica bem simples aqui, né, para que a gente possa utilizar ela como qualquer tipo de elemento. Então fica bem fácil, bem simples de executar, fica bem simples de visualizar. Se você já conhece jQuery e já trabalhou com o jQuery, você percebe que é uma função bem parecida com que a gente utiliza no jQuery para atrelar eventos.

Você vem aqui, fazer isso é JavaScript puro. Não é difícil, olha só, é bem simples, você tem que utilizou somente algumas linhas de código. Está claro que, quando ele faz uma abstração um pouco maior, funciona em outros browsers e tal. Mas, como a nossa ideia é aprender JavaScript puro e aprender o padrão JavaScript, o JavaScript funciona nos mais modernos, o ES5, ECMAScript.

Então a gente vai ver somente o addEventListener nisso. A gente não vai ver toda a função que ele faz, todos os caminhos que ele faz. A gente vai ver algumas outras coisinhas também depois, ainda sobre eventos, para aprender algumas coisas a mais e entender como algumas coisas vão funcionar dentro do JavaScript. Beleza? Como, por esse vídeo, era isso. Um abraço e até o próximo.
