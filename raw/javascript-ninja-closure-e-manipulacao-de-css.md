# Closure e manipulação de CSS com style e classList

Olá. Voltamos com o curso JavaScript Ninja, eu sou o Fernando Daciuk, que... é, bom, nós já resolvemos. Já fizemos a resolução do desafio da semana 29, mostrei algumas coisas sobre o module pattern, e agora vamos continuar falando sobre o module pattern.

É interessante a gente continuar falando sobre, até para entender os outros padrões de módulo que a gente pode ter, os 12 padrões de código que a gente pode ter dentro do JavaScript.

Então a gente vai falar um pouco mais sobre o module pattern, mas para falar sobre o module pattern ele precisa entender bem o conceito de closure dentro do JavaScript.

## Closure

Como é que funciona, então, um conceito de... que a gente já viu em vídeos anteriores: como é que funciona o escopo do JavaScript, que o JavaScript tem escopo léxico dentro da linguagem. Ele tem, por padrão, a questão do escopo: cada função tem um escopo próprio, e a gente pode dizer que cada função do JavaScript cria uma closure, que é uma coisa... a closure não é função. Uma closure, na verdade, não é o escopo; é como se a gente pode dizer que closure significa escopo fechado.

Basicamente, o que acontece com aquilo que vamos ver na prática aqui, mais ou menos como é que funciona. Então eu tenho uma IIFE, que se aqui tem um JavaScript, você não pode exemplificar alguns exemplos de como está. Então aqui, digamos que temos que criar uma variável global. Vou criar dentro da minha IIFE aqui. Mas vou criar aqui nesse escopo, porque eu vou criar uma variável scope aqui. Vou colocar aqui 'global scope', que, na verdade, ele está disponível. Se eu acessar, então, estava de forma global, conteúdo de forma local.

Se eu acessar essa variável scope aqui, se eu der um console.log nessa variável scope, ele vai retornar, obviamente, para mim. Isso porque eu sei que você precisa usar o console.log fora da IIFE. O que vai acontecer? Vai dizer que esse scope não foi definido, porque esse scope só é lido dentro dessa função, porque eu utilizei o var, como foi declarado, então, dentro da função, certo?

Beleza. Enquanto você sabe onde tem, então, esse escopo global; global no caso da IIFE, e dentro de toda a função. Global no escopo global mesmo não é mais global, porque está dentro da função de escopo da função.

Agora imagine o seguinte: eu vou criar uma função checkScope, por exemplo. Então, dentro da IIFE, criei uma função checkScope aqui. Eu vou criar uma nova variável chamada scope. Eu vou colocar aqui o valor dela como 'local scope', e eu vou criar ainda dentro dela uma outra função, que eu vou... vou retornar. Vou criar aqui uma função que ela vai retornar o scope. Basicamente, isso é o retorno do checkScope. Como vai ser essa função? Foi tudo que acontece se eu for chamado.

Se por acaso chamar aqui, então, olha só: criei uma variável scope fora da função, coloquei 'global scope'; dentro do checkScope, que eu coloquei a variável scope como 'local scope', que uma outra função aqui retornando. Scope.

A gente sabe, então, que o escopo... escopo é que, se eu der um console.log, ele vai ter acesso somente ao escopo de fora. 'Global scope', certo? Se eu chamar, se ele aqui dentro da função, ele teria acesso ao 'local scope'. Mas se ele pegar o checkScope, como, por exemplo, invocar ela... invocar ela, vai entrar nessa função, fazer o... executando. Se acontece: eu vou... eu vou criar uma função, ou falando, eu vou retornar a ela executando essa função que retorna o scope. Eu estou chamando ela fora da função. O que será que isso aqui deveria retornar?

Vamos ver se ela chamar o checkScope, porque ele retorna o 'local scope'. Foi quem retorna o 'local scope', a pessoa. Apesar de ele estar chamando o checkScope, como, fora da função, da parte de fora dela aqui, ele retorna o 'local scope', porque como eles queriam você tem. Ele trabalha com closures, e as funções elas têm essa estrutura e escopo léxico. Essa estrutura, esse escopo léxico. O que acontece é: a função interna, ela consegue guardar os valores tanto da função dentro dela como os valores que estão fora.

Como eles estão criando uma variável local chamado scope, então essa variável no escopo de dentro está sobrescrevendo ali fora. Então, tudo o que tiver aqui dentro dessa função vai utilizar esse scope, porque, como eu tô retornando aqui scope, não estou criando um novo scope, estou retornando o scope, ele vai retornar qual a variável dessa que está no escopo, essa aqui dentro do checkScope. Por isso que colocamos esse que está aí.

Se eu não executar essa função, falo aqui, por exemplo, certo? Ele vai retornar trazendo somente a função para mim. Certo. É, se executar ela aqui fora, ao invés de executar aqui dentro? Porque aqui dentro, beleza, tem o escopo, tem o escopo aqui, o escopo. Mas se não executar lá fora, o que será que acontece? Será que ela pega o escopo de dentro, ou será que ela vai pegar o escopo de fora? Olha só: ele pega o 'local scope', que ele pegou com esse scope. Exatamente por essa ideia da gente trabalhar com closures em JavaScript.

Uma outra coisa legal que ele pode fazer, por exemplo, é: digamos que você vai criar uma variável do contador. Você vai criá-la. Var counter igual a zero. Eu... você, que é uma função increment, que vai retornar [counter] mais mais. Ok, vou dar um console.log aqui no increment, e ele vai tornar zero. Se eu chamar várias vezes, ele vai retornar quatro, set... só que acontece.

Se eu pegar essa função internamente aqui, digamos que eu peguei essa função increment. Se eu estiver usando counter fora dessa função, eu posso ter uma outra função aqui, por exemplo, uma fantoche. Colocar aqui, pode fazer um filme, que vai fazer com que o counter receba 50, ou mais, então nada. Isso vai fazer com que o counter tem que ser 50. É aqui que eu vou fazer: eu vou executar essa função antes de executar o incremento. Que vai acontecer? Olha só: o increment vai pegar os valores baseados nessa função. Por quê? Porque counter, que [está] fora, está compartilhando escopo com essas duas funções aqui. Eu tinha a função increment, tem uma função olho no chão, e o counter está compartilhando escopo com essas duas funções.

E esse, quando eu vou incrementar, o que irei incrementar sempre a partir do zero. Só que eu não sei se vai ter uma ou outra função de alguma outra biblioteca, que é o que você tiver utilizando no teu... ou na tua... no teu projeto, que pode talvez afetar essa variável global, essa ou outra variável que você está utilizando. Então, por isso é ruim você utilizar variáveis nesse formato global assim. [O] que você pode fazer para manter o incremento de forma correta?

Você pode fazer: criar, por exemplo, uma variável chamada increment, que recebe uma função, só que, ao invés de receber uma função, a gente vai fazer ela receber uma IIFE. Como assim, eu posso fazer isso? Pode, porque o que é que vai acontecer? Nada mais do que essa função vai executar quando... antes de atribuir o valor para increment. Aqui eu posso criar uma variável igual a zero. Você cria um counter igual a zero, retorna uma nova função, e daí sim o incremento vai se tornar uma função. Aí é que, na função, eu vou retornar counter mais mais, que isso aqui vai acontecer mantendo a definição aqui, mantendo o que era de fora.

O que será que vai acontecer? Olha só: se atualizar o código aqui, você vê aqui o increment: agora ele incrementou baseado no counter que tem aqui dentro. Que ele fez isso, por que é que funcionou agora? Porque, utilizando IIFE, eu utilizei uma função para atribuir um incremento, certo? Só que, ao atribuir para uma função, já executa ela; ainda assim, falando, ela criou um escopo, certo? Um escopo local, onde eu pude criar uma variável que não é essa variável aqui de fora, mas uma variável aqui de dentro. E esse incremento, é, como ele recebe uma função, eu posso utilizá-lo como uma falante, assim, chamado como uma função, e ele vai retornar o counter mais mais, do counter. Isso está... isso com qualquer local aqui, está escopo. Pois é: o de dentro é sempre o mais próximo.

Então essa é a ideia da closure, que você consegue ter esse escopo, desse escopo, na mão, de forma muito prática e de forma muito fácil. Então essa é uma das... uma das formas de você... Uma das coisas que você precisa saber para entender bem o funcionamento das closures. Então, lembrando que a closure lá vai dar sempre o valor de cautela.

Então eu imagino que ele queira começar aqui, por exemplo: sei que vou começar isso agora, então ele vai incrementar a partir de 100. Só que, se eu fizer a mesma coisa aqui, por exemplo, retornar uma IIFE, certo, retornar uma outra função... olha só quem está fazendo: IIFE, counter. Aí uma outra IIFE que num counter, e aqui vou criar um outro counter que recebe zero de novo. E aqui vou fazer counter mais e mais. Então ele vai incrementar a partir do zero de novo, porque é zero a variável que tem escopo mais baixo. Olha só: ele começa a incrementar de novo, a partir do zero. Se eu colocar 10 aqui, ele começa [a] incrementar a partir do 10. Ignora os outros.

Entretanto, se ficar de fora aqui, counter, esse counter, ele incrementa por aqui. É porque estou retornando, e ele está gerando um escopo. Eles estão criando, aproveitando esses escopos, gerando uma nova variável, e com isso retornando a função que vai ser... aqui vai ser chamada pelo incremento, certo?

Então é um pouquinho complicado. Teste bastante esse tipo de coisa em casa pra você entender bem como isso vai funcionar. É importante você entender isso para que a gente possa voltar a falar sobre o module pattern em breve, nas próximas aulas.

## Manipulação de CSS com style

Outra coisa que eu quero mostrar também, e finalizar aqui, é mostrar manipulação de CSS, como eu já vi esse crime de que a gente ainda não viu. Algo bastante simples, então vai ser rápido para mostrar.

Uma das formas de manipular CSS é utilizando o elemento.style. E então o elemento, na verdade, o elemento do DOM que você vai pegar, ponto style, e você consegue se utilizar aquele elemento do DOM. Como vê isso na prática?

Então digamos que você tem lá uma div. Eu vou criar um igual ao querySelector, div, certo? Vou dizer que eu posso colocar um ponto style, e aqui eu posso atribuir estilos. Parece esse estilo... Eles vão ser atribuídos de forma inline. Então, por exemplo, se eu executar aqui agora, não tem nenhum estilo, certo? Criou o elemento aqui no body, tenho medo de vinho branco aqui. Mas ela não tem nenhum estilo. O que eu posso fazer? Eu posso colocar o width 100px, Raio X, grande déficit zero. Então, basicamente, estou criando estilo inline para minha div quando executa. Olha só o que vai acontecer.

Ok, desculpe, o que acontece aqui? O que acontece é o seguinte: que ele deu erro aqui, porque eu não posso setar propriedades style do HTMLElement, como eu só posso dizer como mulher. Basicamente, que acontece: se eu pegar ele aqui no console, o console.log onde saiu, o que vai acontecer? Ele vai mostrar para a Alice todas as declarações de estilo, e eu não posso simplesmente atribuir esses caras aqui. Que eu vou fazer?

Eu vou utilizar... para utilizar esse cara, vou utilizar div.style.width. Eu vou colocá-lo assim: PX, certo? Dia, você está em um ponto rate x, div.style.background... vocês aí. Teoricamente, ele deve funcionar corretamente.

Então aqui você atribui estilos CSS, e você pode atribuir... você precisa atribuir dessa forma. Que aí, quando você tem... quando você precisa atribuir propriedade CSS que tem dois valores, por exemplo, div.style.background-color, aí você troca outra assim. Se for um sistema que está aí, você vai atribuir o backgroundColor ao invés do background-color. Colocar o red pra ficar vermelho. O que acontece aqui? Ele coloca o estilo inline no elemento. Ele mantém os estilos padrão e coloca o estilo inline, afinal ele mesmo utilizando essa técnica, está?

Só que não é uma boa prática você fazer isso aqui. Às vezes você vai precisar. Pode ser que em alguns momentos você precise fazer isso para utilizar, por exemplo, a div.style.display. Na verdade, o display none, para esconder o elemento, para o elemento eu não ser... não ser mostrado, e tal. Às vezes você vai precisar. Pode ser que seja necessário, mas não é interessante você faz esse tipo de coisa.

Se você utilizar o style pra isso, utilizar elementos assim, você pode utilizar também como um atributo da div.setAttribute. Você pode setar o style aqui, você pode voltar direto com width 5 x, 100px, background blue. Você pode setar nessa forma. Se quiser setar direto, pode usar o setAttribute, vai criar atributos e vai aceitar essa string aqui como estilo daquele cara. Você consegue utilizar essa forma também, entre essas duas formas: usando setAttribute e usando o próprio... ou o próprio... onde está o ponto, o estilo que você quer muito ficar. Beleza, está crescendo, e uma faca não é uma forma legal de você fazer. O que você pode utilizar?

## classList

Então você pode identificar classes do elemento utilizando o elemento.classList. Como é que só funciona, basicamente, classList? Funciona como um array. Se você utilizar classes aqui, você coloca lá... vou colocar aqui container. Quando você utiliza console.log div.classList, o que ele faz é que ele vai trazer para você um array com a lista de classes que tem esse elemento. Se eu colocar mais de uma classe, com quem vivi, coloquei três classes. Olha só, ele vai trazer um array com as três classes que tem nesse elemento. Está aí o que acontece.

Você consegue utilizar esse cara e colocá-la onde está eu, e você vai utilizá-lo como o melhor colocado: blue, que vai ter o background blue; uma classe red, que foi Leite; vão colocar a classe container, que vai ter um Raio 100px, Px, porque vai onde vai ser o rei quem souber cuidar de vc. Por padrão, vai ser verde, e ele vai ter 100 pixels de largura e altura. Lembrando que eu não estou colocando style aí, eu coloquei classe.

O que acontece agora: eu posso manipular as classes, aquelas listas, a lista de classes que eu tenho. Eu posso, então, fazer o seguinte: eu posso... esse elemento, utilizar o div.classList e utilizar algumas propriedades, que são remove, toggle, contains, que são esses caras. O contains, basicamente, vai verificar se existe isso, se existe uma classe naquele elemento. console.log, ele vai olhar true ou false.

Então eu vou verificar: existe a classe container? Ali diz, se ele vai retornar true. Existe a classe blue? Que diz, ele vai retornar false. Mas não posso fazer um ponto classList.add, adicionar a class blue, que ele vai fazer para adicionar blue, vai sobrescrever a classe, o estilo padrão, vai tornar-se true, porque ele tem que blue. Ok, eu posso adicionar classe red, ele vai ser... vai ter um fundo vermelho, porque a minha classe red tem o fundo vermelho, certo? É que eu posso ficar manipulando ele.

Eu posso fazer também isso: todas... toda vez que eu clicar... toda vez que eu clicar aqui, que eu posso fazer aqui, que eu vou fazer: eu vou fazer com que eu disse. Ponto lixo, que diz no caso, já foi dito, certo? Desse ponto quase dois pontos por toggle.

O que acontece: a cada vez que clicar no elemento, eu vou fazendo o toggle da coisa, coisas que eu toggle, toggle, ou ele vai fazer a troca: ele vai tirar e colocar. Se clicou uma vez e se tiver, ele remove. Se não tiver, ele adiciona. O toggle serve pra isso. Então toggle vai fazer o quê? Se a classe blue já existir no elemento, ele remove. Se não existir, ele coloca. Então, basicamente, só aqui o que acontece na div: que eu cliquei, ficou azul, e ele deixou ar quando eu coloquei de novo, ele removeu. Então posso ficar fazendo isso a cada clique. Ele faz o toggle da classe. Aí tem add, remove, tem contains, então pra remover uma classe.

Então eu posso colocar o remove, que, quando eu clicar, vai remover classe container da div, que para remover a classe do container da medida, certa. Então, basicamente, é isso que funciona com as classes. Era isso que eu queria mostrar pra vocês.

O desafio da semana de 30 já está lançado. Ele estava no sentido de dar uma olhadinha lá, que com certeza vai ser algo bem bacana para eles trabalhar essa semana. Estude bastante, procure se dar bem com closures. Entenda bem, porque semana que vem a gente vai entrar forte nos design patterns. Então vai entender melhor module pattern. Vamos conhecer alguns outros espécimes de jogos exclusivos também. E logo vamos começar a escrever testes com o JavaScript, ok? O que eu queria mostrar pra vocês, então. Um grande abraço, até a próxima semana.
