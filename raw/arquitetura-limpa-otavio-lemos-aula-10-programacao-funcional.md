# Aula 10 – Programação Funcional

E aí, galera, beleza? Hoje nós vamos falar um pouquinho sobre programação funcional. [De] certa maneira, programação funcional, ela é anterior até a programação, na verdade. Não a programação foi, mas os princípios da programação funcional, como eu já disse para vocês aqui no curso. A programação funcional, ela usa princípios que vieram lá do cálculo lambda dos anos 30, até antes da máquina de Turing.

Então, que diabo é programação funcional? Vamos dar uma olhadinha na programação funcional. E por que ele é importante para arquitetura de software?

## Quadrados de inteiros em Java e em Clojure

É a melhor forma da gente entender a programação funcional: com exemplo. Como pegar um exemplo aqui bem simples, que é o seguinte: a gente quer imprimir o quadrado dos 25 primeiros números inteiros. Em uma linguagem como Java, que não é funcional, a gente faria algo parecido com isso. Então, tenho nem aqui, a gente tem um laço, uma variável i contadora, que vai até 24, incrementando de um, e a gente imprimir na tela.

Então, e vestir, então, Clojure, o que é uma linguagem funcional, a gente faria o mesmo programa da seguinte forma. A gente faz, né? Uma função aqui anônima, vezes x x, e chamando o range. Para entender melhor o programa, a gente vai formatar ele, ele assim, ó: imprima, é o println. Deus Cristiane faz primeiros 25 aqui, a gente tá aplicando a função anônima fn que tá no x e, portanto, calculando os quadrados na entrada, e imprima os primeiros 25 quadrados de inteiros. Então, todas essas coisas, que o println, take, map, range, são funções. Para chamar uma função em Clojure, é só colocar o nome da função entre parênteses. Que é por isso que aqui, ó, o print está sendo chamado entre parênteses e tá pegando quê que ele vai imprimir. Para imprimir esses primeiros 25 quadrados, né, do XXX.

E pegando os inteiros. Então a gente pode ler, na verdade, de trás para frente. Então: pega todos os inteiros, na lista infinita de todos os inteiros. Calcule o quadrado desse, dessa lista infinita, de pega os primeiros 25 quadrados e imprima na tela.

## Imutabilidade e concorrência

Então, qual que é a grande diferença? Que, olhando para os dois programas, o em Java e o Clojure, é que no programa Clojure variáveis, elas não mudam. As variáveis não variam. Ou seja, a gente tem na programação funcional aquele conceito de imutabilidade: não há mudança de estados, as variáveis [não] mudam de valor. Então, no programa em Java, a gente tinha variável i que mudava de valor. Então, à medida que o laço ia rodando, aquele [i] era incrementado, ou seja, ele mudava de valor. E isso não aconteceu no programa funcional Clojure.

Então, qual que é o impacto disso para arquitetura de software? Um grande problema que a gente tem [n]os programas é... para gente, tem concorrência. Então, esse é um problema sério, que... Porque quando você tem concorrência, tem aquele problema de race conditions, quando várias partes do sistema podem acessar a mesma variável e uma pode alterar o valor desta variável, a outra pode usar esse valor alterado. E aí que entra toda aquela teoria de deadlock, dedetizar, semáforos e locks, para gente não ter problema de sincronização, para não ter problema de concorrência. Então, quando você tem imutabilidade, você não tem esse problema, porque as variáveis não mudam de valor, então não há condições de concorrência. Então, esse ajuda muito na sua arquitetura, porque você pode ter concorrência sem problema.

Então, o Uncle Bob sugere aqui, na sua arquitetura, você tenha vários componentes imutáveis, certo, utilizando programação funcional, segregados dos componentes que são mutáveis. [Na] medida do possível, utilizar o que ele chama de transactional memory, que [é] usar um esquema parecido com o esquema utilizado em bancos de dados relacionais. Você tem transações para manter a consistência no banco de dados. [Em] linguagens como o Clojure, isso é possível utilizando variáveis do tipo átomos.

E [o] que a gente faz quando a nossa linguagem não é funcional? Tem o que... eu tenho que procurar o máximo possível a imutabilidade dentro da arquitetura do meu sistema, utilizando bastante Spirit. Eu já vi escrito já traz muita liberdade programação funcional. Na medida do possível, tenta utilizar esses recursos de programação funcional para que haja um mínimo de alteração das variáveis possível. Com isso, a gente não tem imutabilidade perfeita, mas a maior parte do nosso sistema é imutável. Tem umas que eu sugiro para você utilizar para ter arquitetura limpa: o máximo imutável possível.

## Conclusão: os três paradigmas

Para resumir os três paradigmas principais que a gente veio vendo até agora: a programação estruturada impõe disciplina do desvio de controle direto; a programação orientada a objetos, desvio de controle indireto; e a programação funcional impõe disciplina sobre atribuições de variáveis. Então, isso tudo também nos mostra o seguinte: que a programação [não] mudou muito desde 1940, 1930, lá com o Alan Turing. Basicamente, os nossos programas continuam sendo compostos de sequência e [seleção,] iteração e indireção. Nada mais, nada menos. Te vejo [no] meu próximo vídeo.
