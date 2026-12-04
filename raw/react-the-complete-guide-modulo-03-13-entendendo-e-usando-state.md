# Entendendo e usando state

Nas últimas aulas, demos uma olhada em props; props é simplesmente um objeto que nos dá acesso a todos os atributos que passamos para nossos próprios componentes. Agora, às vezes você não quer obter alguma informação de fora, mas quer tê-la dentro de um componente e mudá-la de lá de dentro também.

## Um botão para trocar o nome

Então, por exemplo, aqui no nosso arquivo App.js, digamos que também queremos adicionar um botão que, se clicarmos nele, simplesmente troque um dos nomes que usamos aqui; então, onde simplesmente colocamos uma legenda de Switch Name, talvez. Vamos chegar a tratar este evento de clique nas próximas aulas, mas, antes de tudo, precisamos definir esses nomes aqui de uma forma não fixa no código. Agora eles estão fixos no nosso código JSX, e isso está ok aqui, mas, se mais tarde quisermos mudá-los, temos que guardá-los em alguma variável ou algo assim.

## Propriedades de classe

Bem, isto de fato é uma classe, e uma classe tem propriedades; esse não é o caso só em JavaScript, mas em outras linguagens de programação também. Você pode meio que pensar numa propriedade como uma variável de uma classe; então, em código JavaScript normal, você simplesmente escreveria var something igual a algum valor. Isso não funciona numa classe; ali você pode simplesmente escrever something igual a algum valor, então um pouco mais curto, mas no fim o mesmo, você poderia dizer.

## A propriedade especial state

Há uma propriedade especial que você pode definir em qualquer componente que estende Component. Então você não pode fazer isso em Person; você não pode definir propriedades aqui de jeito nenhum, porque essa é uma função normal, então aqui você teria que usar algumas constantes ou algumas variáveis. Ainda assim, o que estamos prestes a fazer só funciona em componentes que são criados estendendo Component. Ali, podemos definir uma propriedade especial chamada state; enquanto props são definidas e passadas de fora, como name e age para o componente Person, state é gerenciado de dentro de um componente.

Agora, importante: esta propriedade state aqui só está disponível assim em componentes que estendem Component, ou seja, em componentes React baseados em classe. Agora, na verdade, com o React 16.8, um novo recurso foi lançado, chamado React Hooks, sobre o qual vou ter um módulo inteiro perto do fim do curso e que também já vou apresentar neste módulo aqui um pouco mais tarde, e, com esse novo recurso, você pode de fato também gerenciar state em componentes funcionais. Agora, por enquanto, não vamos usar isso, porém; vou falar sobre isso com mais detalhes mais tarde neste módulo, e por isso vamos adicionar state aqui neste componente baseado em classe, que é a forma padrão de adicioná-lo.

Ainda assim, você deveria usar componentes funcionais sempre que possível, porque você deveria usar state com cuidado, porque ter state em todos os seus componentes e manipulá-lo de qualquer lugar no seu app torna seu app rapidamente imprevisível e difícil de gerenciar, especialmente à medida que ele cresce. Claro, isso não significa que você não deveria usá-lo de jeito nenhum, porém; aqui faz todo o sentido.

## Inicializando o state

Nós o inicializamos atribuindo um valor, e esse valor é um objeto JavaScript. De novo, esta é uma palavra reservada, e deveríamos usá-la se quisermos gerenciar, bem, alguns dados internos do componente, você deveria dizer. Então agora o state poderia ter algumas persons; isto é totalmente com você, eu simplesmente crio uma propriedade persons neste objeto JavaScript, e isto vai ser um array, e você pode configurar qualquer tipo de dado que quiser neste objeto state; você poderia configurar uma propriedade name, que é algum nome, você pode realmente gerenciar o que quiser; aqui, quero gerenciar um array de pessoas, porém.

Agora, este array persons, de novo, é um array de objetos JavaScript, em que cada objeto tem um name, talvez Max, e uma age, talvez 28, um número aqui, não uma string, diferente de lá embaixo, onde passamos uma string, mas um número está ok para mim aqui. Também quero ter outro aqui, name Manu e age 29, e um terceiro, você adivinhou, para Stephanie, que tem uma idade de 26.

## Acessando o state com this

Agora, este é meu state; podemos agora acessar uma propriedade assim, e isso não vale só para state, mas para qualquer propriedade, no nosso método render, simplesmente exibindo algo dinâmico com chaves simples, como você aprendeu, e então a palavra-chave this. this se refere à classe, por causa da sintaxe ES6 que estamos usando, e, na nossa classe, temos um método render que poderíamos chamar; não deveríamos fazer isso, porém, o React faz isso, mas temos uma propriedade state, e, como eu disse, você também pode definir suas próprias propriedades, mas state é uma especial, como você vai aprender nas próximas aulas.

Então aqui podemos então acessar este state e, no state, meu array persons, ali talvez o primeiro elemento, usando o índice 0, e então o name. Então, em vez de colocá-lo fixo no código, agora estou acessando esta propriedade neste objeto aqui no array persons, na propriedade state. Agora vou copiar este código aqui e substituir minha age por ele também; ali, claro, quero acessar a propriedade age, e vou replicar isto para Manu, mas aqui é, claro, o segundo elemento, com índice um neste array, e, para a age, também vou acessar o elemento um e, claro, a propriedade age. E para Stephanie, você provavelmente adivinhou, índice dois, e também para a age, índice dois e a propriedade age.

Com isso, se salvarmos isto e voltarmos para a aplicação, vemos o botão, que não faz nada, e vemos a mesma saída de antes, desta vez usando uma propriedade, a propriedade state, porém.

## Por que state é especial

Agora, eu disse que state seria uma propriedade especial; até agora, não a usamos de uma forma especial, porém; podemos mudar isso. State pode ser mudado, e, se mudar, e essa é a coisa especial sobre ele, e só funciona nessa propriedade state, se ele mudar, vai levar o React a re-renderizar nosso DOM, ou a atualizar o DOM, eu deveria dizer. Então, se mudarmos o name de Max aqui, por exemplo, isso vai levar a que isto seja re-renderizado, e deixa eu te provar isso também te mostrando como ouvir eventos, como clicar neste botão.
