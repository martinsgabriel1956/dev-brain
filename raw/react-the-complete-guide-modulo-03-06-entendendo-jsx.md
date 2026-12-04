# Entendendo o JSX

Na última aula, eu te guiei por este componente e por como, em geral, ele é estruturado. Agora vamos mergulhar mais fundo nessa coisa de JSX. Para isso, vou comentar este bloco aqui para que ele não seja mais usado e vou retornar outra coisa.

## React.createElement

Posso usar o objeto React que estamos importando aqui em cima e chamar um método nele, createElement. Esse, aliás, também é o motivo pelo qual temos que importar o React, porque este código aqui ainda não foi compilado para o que estamos escrevendo aqui, mesmo que não vejamos isso. createElement é um método e recebe três argumentos; na verdade, ele recebe uma quantidade infinita de argumentos, mas pelo menos três.

O primeiro é o elemento que queremos renderizar no DOM; isso poderia ser uma div, isso pode ser um elemento HTML normal, como uma div. Também poderia ser seu próprio componente, se você tiver um aqui. Não temos, porém, porque estamos dentro de um componente, não podemos renderizar esse; poderíamos renderizar qualquer outro componente que estivermos importando, mas não temos nenhum componente assim.

O segundo argumento é basicamente a configuração para isto, e ali passaríamos um objeto JavaScript; isso é opcional, também podemos passar null, e vamos fazer isso por enquanto, porque não quero configurá-lo. O terceiro argumento aqui, então, é qualquer quantidade de filhos, e poderíamos ter vários argumentos separados por vírgulas. Filhos significa o que está aninhado dentro desta div; agora, neste caso, queremos aninhar um elemento h1.

## Texto em vez de elemento

Vamos tentar adicionando h1 e então, como outro argumento, vamos adicionar este texto aqui com vários pontos de exclamação, e vamos escapar esta aspa aqui com a barra invertida, para que possamos identificar que isto foi renderizado por este método createElement. Agora, com isso, deixa eu salvar este código, createElement com quatro argumentos: div, null, h1 e o texto. Garanta que você salvou o arquivo no Visual Studio Code; você vai ver que está salvo se vir um x aqui e nenhum ponto, e então vamos voltar para nossa aplicação.

Aqui vemos h1, Hi, I'm a React App, e se inspecionarmos isto nas ferramentas de desenvolvedor, no Chrome aqui, no meu caso, que eu recomendo fortemente usar, você vai ver que temos uma div com dois nós de texto dentro, h1 e Hi, I'm a React App. Então não renderizamos um elemento h1, renderizamos texto, e esse é de fato o comportamento padrão: h1 aqui é interpretado como texto, não é renderizado como elemento.

## createElement aninhado

Se quisermos renderizar outro elemento dentro da div, o que temos que fazer é substituir este código aqui por outra chamada a React.createElement, para criar um novo elemento HTML no fim. Aqui agora passamos h1, então null como configuração e então o texto que queremos renderizar; então aqui vamos variar e dizer Does this work now. Agora, se salvarmos este arquivo e voltarmos para a aplicação, vemos uma tag h1, Does this work now. Também podemos ver isso se inspecionarmos nas ferramentas de desenvolvedor: temos uma div envolvendo uma tag h1.

## className na configuração

Agora, o que não vemos é o estilo CSS sendo aplicado, porque não vemos a classe sendo adicionada; no nosso código JSX, adicionamos uma classe CSS com className, não com class, aliás. Vou voltar ao motivo de usarmos className na próxima aula. Então adicionamos className; na nossa chamada a createElement, simplesmente não passaríamos null como configuração, mas um objeto JavaScript, e ali podemos definir className e atribuir quaisquer classes CSS que queiramos adicionar, por exemplo, App, a mesma classe que estamos aplicando aqui. Agora salvamos este arquivo de novo, ele recarrega e agora vemos o estilo atualizado, com o texto centralizado; vemos esta classe CSS sendo aplicada aqui na div também.

## Por que usamos JSX

Isto é superimportante de entender: o código que acabamos de escrever aqui, com React.createElement e o React.createElement aninhado, é o equivalente exato deste código JSX, e é de fato para isto que este código aqui vai ser compilado por uma das muitas ferramentas de build que recebemos de fábrica neste projeto. É o motivo pelo qual precisamos importar o React, mesmo não o usando nada ao usar esta sintaxe, porque, por trás dos panos, vamos usá-lo assim que for compilado.

Claro, escrever o código assim, com createElement, é realmente trabalhoso, especialmente à medida que você adiciona e aninha mais e mais elementos; é por isso que tipicamente não usamos este código, mas em vez disso este código com que começamos. Esse é o motivo pelo qual usamos JSX, mas é superimportante entender os internos e entender para o que isto compila, e também, o mais importante de tudo, entender que, embora pareça HTML, não é. Isto é JavaScript no fim, é compilado para este código.
