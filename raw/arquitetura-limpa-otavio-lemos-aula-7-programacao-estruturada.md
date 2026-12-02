# Aula 7 – Programação Estruturada

Galera, beleza? Hoje nós vamos falar um pouquinho sobre a programação estruturada.

## Dijkstra e a disciplina da programação

Então, reconhecido como o pai da programação estruturada, o Dijkstra nasceu em 1930. Em 1952, ele aceitou um emprego no [Centro de] Matemática de Amsterdam como um dos primeiros programadores da Holanda. Então, nessa época, ele tinha apenas 21 anos, e ele era estudante de física teórica e trabalhava em tempo parcial. Como um dado momento, ele teve que escolher entre física teórica e programação. E, legal para gente aqui, ele disse que escolheu programação por ser um maior desafio intelectual. Porque, quando ele foi casar, primeiro 953, parece que na Holanda, quando você vai casar, não sei se isso ainda acontece, mas naquela época você tinha que falar qual que era sua [profissão]. E ele falou que era programador, mas eles não aceitaram programador, porque era uma coisa muito nova, não havia profissão de programador. Então ele teve que se contentar com um físico teórico.

Quando ele decide pela programação, ele foi conversar com o chefe dele, falando que ele tava com um pouco de medo, pouco preocupado, porque não havia uma ciência, mas disciplina da programação. E o chefe dele falou: "Você pode ser, que seja uma dessas pessoas que vai definir uma ciência e uma disciplina da programação". E, de fato, foi o que aconteceu.

O Dijkstra percebeu que programação é uma coisa muito difícil, que os programadores não eram muito bons [em] desenvolver o sistema da maneira correta. Que, nessa época, ele pensou em adotar uma abordagem para uma ação mais matemática. A ideia seria você provar cada algoritmo do sistema e desenvolver um sistema que é correto por construção. Que ele queria seguir uma espécie de matemática euclidiana: teoremas, corolários, ou seja, uma hierarquia de provas, e utilizassem a tia, como os matemáticos fazem.

## Goto e o nascimento da programação estruturada

Logo no começo, o Dijkstra percebeu que alguns programas que tinha o uso de goto eram muito difíceis de serem provados. Que a ideia [era] você dividir o programa em pequenas partes e provar a correção dessas pequenas partes. Pouco, os problemas que tinham esse goto eram muito difíceis de serem divididos, de serem particionadas, para que fosse feita essa prova de cada uma das partes. Mas o Dijkstra percebeu que não era qualquer tipo de [goto que ia] prevenir o módulo de ser provado, mas era alguns tipos de goto. Os bons usos de [goto] casavam com seleções simples e, ou seja, assim por diante.

Sabia também que a composição de sequência com seleção e iteração, comandos sequenciais, comandos condicionais, por exemplo, do tipo if/else, e comandos de iteração, ou seja, laços, eram elementos essenciais. E o Böhm e Jacopini haviam provado que quaisquer programas poderia ser escritos utilizando apenas seleção, iteração e sequência. O Dijkstra percebeu, então, [que] os programas para os quais era fácil você provar corretude eram aqueles que utilizam somente seleção, iteração e sequências. E foi aí que nasceu, então, a programação estruturada.

Tem, como eu já comentei, o Dijkstra, em 1968, escreveu aquela carta ao editor da ACM Communications chamada "Goto Statement [Considered Harmful]". Mostrava essa descoberta dele e que o goto realmente atrapalhava na análise dos programas. E, de fato, né, o uso indiscriminado de goto dificultar essa. Tava querendo fazer, deixa o programa realmente muito difícil de entender.

Agora, a gente não pode pensar que ele escreveu as cartas, beleza, todo mundo parou de usar o goto. Na verdade, [foi] um processo longo. Muita gente, na verdade, se revoltou contra essa carta do Dijkstra, escreveram outras cartas rebatendo os argumentos do Dijkstra. Mas o Dijkstra venceu aí na história, porque o uso indiscriminado de goto foi diminuindo, e as próprias linguagens foram retirando a possibilidade do uso indiscriminado destes comandos.

## Decomposição funcional

Programação estruturada, então, permite composição de módulos em pequenas unidades prováveis. Isso quer dizer que os módulos podem ser funcionalmente decompostos. Isso significa que você pode pegar um problema grande, decompor [em] funções de alto nível, e cada uma dessas funções de alto nível podem ser decompostos em funções de baixo nível, [e] assim por diante, recursivamente. Além disso, cada uma dessas funções pode ser descrita utilizando as estruturas de controle restritas apresentadas pela programação estruturada. Ou seja, a programação estruturada permite que você decompõe sistema em módulos.

## Testes e falseabilidade

Mas, voltando então na abordagem inicial do Dijkstra, aquelas provas que o Dijkstra desejava nunca vieram de Pantera muito difícil, você construir o sistema de matemática. Os programadores abandonaram a sua ideia de uma abordagem mais demonstrativa da programação. E, já que não era possível, então, essa abordagem mais matemática, qual seria uma outra abordagem que a gente poderia adotar, então?

Na matemática, o que acontece? Se a gente consegue provar a corretude de alguma coisa, a gente consegue provar que uma coisa é verdadeira. Agora, existe uma outra na corrente, não prova que as coisas são verdadeiras da mesma maneira que a gente prova na matemática. E essa outra disciplina é a ciência. Na ciência, o que a gente faz? A gente constrói sentenças que podem ser falsificados. [A] ideia [é a] seguinte: a gente tentar provar que a nossa hipótese é falso, e, na medida em que a gente vai falhando em provar que é falsa, a gente aumenta a confiança de que a sentença é verdadeira. E não é assim mesmo que acontece na ciência? A gente faz experimentos para obter evidências da verdade de uma determinada hipótese, mas a gente nunca prova como a gente prova matematicamente um teorema.

Essa é a abordagem que segue hoje em dia por meio dos testes, que desenvolve sistemas. Em vez de provar, por exemplo, que o módulo está correto, a gente faz testes para aumentar confiança de que aquele módulo está correto, abandonando a ideia de provar formalmente a aquele módulo.

Então, essa habilidade de criar unidades de programas [que] são falsificáveis faz a programação estruturada valiosa ainda hoje. E é por isso que a maioria das linguagens não apoiam o uso de [goto] irrestrito. E ainda hoje a gente considera a decomposição funcional como uma das nossas melhores práticas de arquitetura de software, em todos os níveis, das funções menores aos componentes maiores. O software [é] como a ciência, que é dirigido pela falseabilidade. Que é por isso que os arquitetos de software se esforçam por criar componentes que sejam testáveis. O que, para isso, os arquitetos de software usam disciplina semelhantes à programação estruturada, mesmo que num nível mais alto. Essas disciplinas que a gente vai estudar durante esse curso de Arquitetura Limpa, de Clean Architecture.

Espero que tenha ficado bem clara a programação estruturada e como ela é importante nos tijolos da nossa arquitetura. Te vejo no [próximo] vídeo.
