# Percorrer o DOM, propriedades, parte 2: children, firstElementChild, lastElementChild, sibling de elementos, childElementCount, hasAttribute e hasAttributes

Olá, voltamos com o curso JavaScript Ninja. Eu sou o Fernando Daciuk, que nós estamos falando sobre DOM.

## children

Ah, bom, agora nós vamos ver mais algumas propriedades, e algumas propriedades como as propriedades padronizadas que eles podem utilizar para trabalhar. No caso, nós temos a propriedade de uma propriedade chamada... está tudo o que você quer ser: a propriedade não é padronizada. Essa propriedade não faz parte da especificação da W3C, que é o órgão que padronizar a especificação da API do DOM. Apesar de não ser padronizada, ela é bastante utilizada, e ela é muito suportada entre os browsers.

Então a gente consegue utilizar ela, [a] gente consegue utilizar ela e ver a diferença que acontece aqui. Então vão mostrar os childNodes aqui no meu console, que vão mostrar também utilizando essa propriedade: children. Quando eu atualizar minha página, era salteadores e levei NodeList, porque ele vem de texto, ele vem nos comentários, tive, tiver comentário, né? Ele vê o header. Então, nesse caso, o que que acontece? No children, ele vai mostrar simplesmente que... simplesmente todos os tipos de nós que a gente tem. Sabe que, quando você olha o children, olha só: ele não traz aquele tipo de nós que são um texto, do comentário. Ele traz simplesmente nó HTML. Por isso ela é chamada uma HTMLCollection. Ela traz uma coleção de elementos HTML. Ela não traz mais uma lista somente de nós; ela traz somente os nós que são elementos HTML. Apesar de ela não ser padronizada, ela é bastante utilizada e funciona em vários navegadores. Então você pode usar tranquilamente, sem problemas. Tudo bem, que você não vai ter problemas.

## firstElementChild e lastElementChild

Uma outra propriedade que ele pode utilizar também: firstElementChild. O que acontece? Essas propriedades, agora, que eu vou mostrar para vocês, elas não trazem os nós de texto e nós do comentário. Elas trazem somente os nós que são elementos mesmo, ou seja, só aqueles nós que são elementos. [É] tudo que elas vão trazer.

Então, se eu utilizar aqui firstElementChild aqui pra mim. Eu quero pegar o firstChild. Se eu trouxesse firstChild, porque o que ele trazia, firstChild, ele traz o nó de texto, porque é aquela que quebra que a gente tem aqui. Então eu tenho uma quebra aqui, tem o texto, ou melhor, estourando aqui por meio, né? Então eu tenho essa quebra aqui e eu não tenho nenhum texto. Vou colocar main-content aqui só para facilitar a visualização. E esse text aqui, na verdade, ele é aquele... esse texto aqui, certo?

O que acontece quando eu utilizo o firstElementChild? Estou dizendo que eu quero o primeiro filho que é um elemento. Ou seja, ele vai trazer a section, porque o primeiro elemento que eu tenho aqui dentro do meu main-content está. Então se vê que eu tenho um comentário, tem um texto, mas JavaScript, que ignora e pega somente a section, somente a section.

Se eu utilizar aqui com o main, porque você consegue também visualizar aqui, ele vai trazer no console o header. Está errado, porque ele tem um header, tem o section e tem o footer. Então o primeiro elemento, o primeiro filho que é elemento: firstElementChild é o primeiro filho que é um elemento inteiro isso aqui, ele vai ignorar esse texto.

Quando o que é interessante utilizar isso? Quando eu precisar fazer uma manipulação de nós do DOM, que queira ignorar simplesmente nós de texto, ou nós de comentário. Serve para quando eu quiser pegar somente o elemento. Está o... o lastElementChild, que faz exatamente a mesma coisa. A única diferença é que ele pega o último elemento.

## nextElementSibling e previousElementSibling

Também o nextElementSibling, da mesma forma que aqui a gente tinha o main-header, e o nextSibling dele era um text. Aquilo não é que se... ele é nextElementSibling, vai ser uma main-content. Então, por exemplo, se eu pegar aqui main-header, o que foi seu nextSibling? Eu colocar aqui o nosso sublinhe. Se utilizar o nextSibling, ele vai trazer pra mim o text. E utilizando o nextElementSibling, então ele vai trazer para mim a section, que é o próximo elemento. Que é basicamente: o previousElementSibling funciona exatamente da mesma forma.

## childElementCount

E a gente tem também o childElementCount. Ele vai trazer o quê? E ele vai dizer quanto... qualquer quantidade de filhos que tem pra esse elemento. childElementCount, ele terá, então, a quantidade de elementos HTML que tem. Nesse caso, é 3. Ele funciona exatamente como o children.length, porque o children, ele vai trazer uma réplica de objetos, de objetos de HTMLCollection. E então ele vai trazer três itens, que você pode ver que ele traz exatamente o mesmo resultado do children.length. Ou utilizar o childElementCount, de cauda, isso vai trazer também a quantidade de elementos que tem dentro de uma... aqui, como eu disse: children.length, childElementCount, exatamente, exatamente o mesmo que o children.length.

## hasAttribute

E agora tem alguns métodos também, a gente pode ver, que são baseado no... alguns métodos que a gente pode utilizar para manipulação de elementos que mudam. Quais são esses métodos? Bom, o primeiro método é o hasAttribute. E você vai passar o nome de um atributo para verificar se aquele elemento, ele tem um atributo específico. Por que isso é um atributo? Bom, você sabe que no HTML você pode ter as tags, que você pode colocar atributos, deu certo?

Então, por exemplo, o main aqui. Até tenho... até que ela tem uma class main, que eu vou colocar um atributo chamado data-js, chamado main. Então eu tenho aqui um atributo chamado data-js, e uma classe, e o atributo classe. Se eu verificar aqui o main.hasAttribute, vou perguntar se esse main tem class. Ele vai retornar true pra mim. Eu falo pra ver se ele tem class, porque ele tá dizendo que eu tinha class. Se eu perguntar se ele tem... ele tem um id, id, eu estou aqui, ele diz false, porque eu não tenho. Esse elemento está aqui no atributo data-js. Se ele tiver o atributo data-js, ele vai retornar [true], porque ele tem aquele atributo.

Então, basicamente, o hasAttribute, ele identifica se aquele elemento tem um atributo que você passou por parâmetro o nome dele. Retornando: se ele tiver, retorna true; se não tiver, ele retorna false.

Então, lembrando quando a gente falou sobre... quando ele falou sobre boas práticas de nome de variáveis, nomes de funções, a gente viu que nossos métodos, nossas funções, elas devem, quando [retornam] um booleano, elas devem ter nomes que começam com is, começam com has, começam com... começam com Red, que são verbos em inglês, que dizem... e que são booleanos. No caso, o has é o verbo ter. Então, verifica um atributo que passe o nome. Ele verifica se ele tem um atributo, e ele vai responder pra você [true] ou false. Vai responder sim ou não. E sabe que o JavaScript, ele segue essa mesma... esse mesmo padrão.

## hasAttributes

Tem um outro método também, chamado hasAttributes, com o s no final. Até aqui essa linha amarelinha, pra você poder visualizar, porque foi que o attribute subiu. Ele verifica se aquele... aquele elemento, ele tem qualquer atributo errado? Como, por exemplo, no nosso caso aqui, a gente tem um elemento... o elemento section. Entre aqui, por exemplo, dentro de main-content. Então você sabe que eu, main-content... dentro do main-content, e eu vou pegar o firstElementChild. firstElementChild. E isso, teoricamente, vai retornar para mim a section. Retornou para mim a section.

Isso é legal: firstElementChild. Ele vai então olhar para mim o p. Está, eu tenho aqui um p. Aqui eu posso verificar se ele tem qualquer atributo. Ele tem algum atributo? hasAttributes. Ele vai dizer que é false, ou seja, não tem nenhum atributo nele. Se ele ficar aqui pelo pai dele, que é o... então ele vai dizer que é true, que ele tem um atributo. Esse atributo é um atributo do qual... está, então, correto: hasAttributes. Ele vai retornar [true] se ele tiver qualquer atributo. Se qualquer atributo existir no elemento, ele vai retornar [true]. Se não existe nenhum atributo, ele vai retornar false. Beleza?

No próximo vídeo, vai continuar vendo alguns outros métodos que a gente pode utilizar para manipular elementos e percorrer elementos. Tudo beleza? Um abraço, e até o próximo vídeo.
