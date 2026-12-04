# O que é React?

Então, vamos começar com React: o quê, o porquê e o como. Vamos começar pela pergunta "O que é React?" e deixa eu citar uma frase da página oficial do React: "React é uma biblioteca JavaScript para construir interfaces de usuário." Bom, essa é uma afirmação bonita, mas o que ela significa...?

## Uma biblioteca JavaScript

O primeiro ponto importante é a parte "biblioteca JavaScript". É uma biblioteca JavaScript. Trata-se de construir apps guiados por JavaScript. Apps React rodam no navegador. Eles não rodam no servidor, eles rodam no navegador, e isso nos dá uma grande vantagem. As coisas acontecem instantaneamente, já que acontecem no navegador do usuário. Não precisamos esperar uma resposta do servidor para obter uma nova página ou para renderizar algo novo.

## Interfaces de usuário feitas de componentes

A outra parte importante dessa afirmação é a parte "interfaces de usuário". Interfaces de usuário são basicamente o que o usuário vê, e o React trata de usar componentes para construí-las. Se você pensar bem, dá para dividir qualquer página web em componentes.

Aqui vai um exemplo (é só uma página web aleatória qualquer em que conseguimos pensar). Podemos ter esta área de cabeçalho, uma barra lateral e então, à direita, algum conteúdo. Agora, claramente podemos dividir isso em componentes. Poderíamos ter um componente Header, um componente Sidebar e então um título no componente Article Content.

Agora, por que pensar assim é importante ou útil? Bom, se dividirmos nosso app web ou site em componentes assim, podemos construir esses blocos de construção (esses componentes) como pedaços de código contidos. Não precisamos construir nossa página web inteira como uma única imagem maior. Podemos construir todas essas coisinhas por conta própria. Isso, claro, facilita trabalhar em equipe. Mas, mesmo se estivermos trabalhando sozinhos, isso facilita manter nosso código gerenciável. Se mudarmos o título mais tarde, só precisamos ir naquele componente e atualizá-lo; não precisamos encontrar aquele código no código da nossa página web inteira.

Também podemos reutilizar componentes facilmente. Por exemplo, se temos um componente de item de lista e queremos exibir uma lista desses itens de lista, então só precisamos escrever o código uma vez e podemos reutilizá-lo facilmente, e isso é importante.

Componentes React podem ser pensados como elementos HTML personalizados. No fim, você está só escrevendo elementos HTML personalizados. É disso que o React trata e, portanto, ele resolve o problema de ter que construir interfaces de usuário complexas com o que HTML e JavaScript te dão; escrevendo pedaços sustentáveis, gerenciáveis e reutilizáveis desse código, que você pode jogar no seu app web onde precisar usá-los. Vamos dar uma olhada em alguns exemplos.
