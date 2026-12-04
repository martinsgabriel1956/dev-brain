# Delineando o conjunto de problemas

Estou de volta ao projeto em que trabalhamos até agora. Temos alguma estilização básica aí, por exemplo, estes cards onde mostramos as pessoas, e este botão. Mas vamos começar com aquele botão, por exemplo: já temos um problema, quando passamos o mouse por cima dele, ele não muda aquele estilo.

## Inline ou arquivo CSS

O problema é que este botão, que é parte do nosso componente App, podemos vê-lo aqui no nosso template, ali, que este botão simplesmente é estilizado com estilos inline. Nós os atribuímos aqui e os configuramos antes, no método render aqui. Usamos JavaScript para criar um objeto e o atribuímos à propriedade style, e o JSX e o React cuidam de definir isso no elemento HTML de fato.

O problema é que não podemos usar pseudosseletores aqui. A vantagem, claro, é que a estilização só é aplicada a este botão e a nenhum outro botão na aplicação, se tivéssemos outro botão. E eu já mencionei que a alternativa seria estilizá-lo no arquivo CSS, e lá podemos usar CSS normal, incluindo pseudosseletores como hover, mas isso então afetaria globalmente todos os botões da nossa aplicação, mesmo que estivessem colocados em outros componentes.

## Estilos dinâmicos

Este é o conjunto de problemas com que quero lidar neste módulo, mas, além disso, também quero dar uma olhada em outra coisa. E se quisermos mudar a estilização dinamicamente? Vamos começar com isso. Digamos que Toggle Persons, este botão, deveria ter uma cor de fundo verde se estivermos prestes a mostrar pessoas com um clique, e uma cor de fundo vermelha se estivermos prestes a remover a lista de pessoas. Vamos ver como podemos mudar estilos dinamicamente na próxima aula.
