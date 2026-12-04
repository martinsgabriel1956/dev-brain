# Entendendo a propriedade children

Na última aula, aprendemos como usar props, como recebê-las como argumento e exibi-las dinamicamente no nosso código. Agora, também quero exibir o que quer que passemos entre a tag de abertura e a de fechamento do nosso componente personalizado, e isso na verdade também é supersimples. Existe uma prop especial que podemos acessar; o React nos dá acesso a ela, para ser preciso.

## props.children

No componente Person, onde queremos recebê-la no fim, vou envolver meu parágrafo em parênteses normais, para que eu possa escrever isto em várias linhas, porque agora também quero criar um elemento que envolva, simplesmente uma div, e quero envolver o parágrafo dentro desta div e também adicionar outro elemento depois deste parágrafo. Este outro elemento também deveria ser um parágrafo, talvez, mas deveria ser um parágrafo que exiba esta parte que passamos no meio.

Podemos simplesmente fazer isso usando chaves simples para exibir algo dinâmico, acessando props e então, aqui, a propriedade especial children. Esta é uma palavra reservada; não passamos nada como children nas nossas pessoas, só passamos name e age. children se refere a quaisquer elementos, e isso inclui texto puro, como temos aqui entre a tag de abertura e a de fechamento do nosso componente, e você poderia aninhar código HTML complexo no meio também. Isto não tem que ser só texto; poderia ser uma lista não ordenada com vários itens de lista, poderiam ser outros componentes React, qualquer coisa pode ir aqui no meio.

E esses children agora são exibidos com esta sintaxe; claro, você não tem que envolvê-los num parágrafo, você pode usá-los em qualquer lugar no seu código JSX, e, depois de salvar isto, vemos My Hobbies: Racing para Manu, enquanto Max e Stephanie ainda exibem só o outro conteúdo, porque não passamos nenhum children.

## O parágrafo vazio

Se inspecionarmos, vemos que um parágrafo vazio é renderizado, porém; então o parágrafo está ali, só está vazio, porque props.children é basicamente undefined, ou null, porque não temos nada entre a tag de abertura e a de fechamento. Isto é importante de saber: você pode colocar seu conteúdo no seu componente de fora, não só passando props assim, mas, se quiser passar algum conteúdo HTML estruturado, também colocando-o entre a tag de abertura e a de fechamento e acessando-o com props.children.
