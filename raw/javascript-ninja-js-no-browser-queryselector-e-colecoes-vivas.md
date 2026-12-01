# JS no browser, parte 3: selecionando elementos do DOM (getElementsByName, querySelector e querySelectorAll)

Olá. Voltamos com o curso JavaScript Ninja. Eu sou o Fernando Daciuk. E agora nós estamos vendo alguns métodos de documentos. Então a gente viu como a gente consegue selecionar elementos, estudou o HTMLCollection.

A partir de um id, a gente viu que eles conseguem selecionar a partir de uma classe, de uma classe, com um getElementsByClassName. Olha a mágica, tá, tão getElementsByClassName. A gente consegue também utiliza obter elementos, ou pegar elementos, selecionar elementos através do nome da tag, que é o getElementsByTagName. A gente consegue utilizar também o getElementsByName, ou ainda vamos ver agora.

## getElementsByName

Bom, digamos que logo no nosso HTML... da nossa forma vai ter o method GET, que mexe com isso. O método GET, depois eu vou falar um pouquinho sobre isso, tá? Você provavelmente já conhece o método GET, já sabe o que é, mas só para você entender.

Eu vou ter um input lá no type text. Ele vai ter um name, que vai ser username, sei, seu nome de usuário. Eu vou ter o input do tipo de ações, que vai ter o name também pass. Eu vou ter um botão... submit... que venceu. Enviar.

Então, basicamente, eu tenho isso aqui. Se eu carregar o meu HTML, eu tenho lá o meu formulário. Tem lá o meu formulário, com o meu primeiro campo aqui, meu campo name, meu outro campo aqui, peço ID, e o botão submit. Tem esses três caras aqui.

Como faço para obter, para pegar a partir do nome? É basicamente o mesmo esquema que a gente fez quando a gente pegou pela tag. Que diferença aqui vai ser Name ao invés de TagName. Eu quero pegar o campo de username. Vou mostrar que é um console aqui. Você pode ver que ele trouxe para mim o campo username. Como eu faço para manipular valores do campo de uso, ele é muito pouco. Por enquanto você vai verificar como é que obtém os nomes. Então ele consegue utilizar também, pegar pelo nome.

## Métodos dinâmicos

E há uma outra coisa útil [de] mostrar, isso aqui, é o seguinte: quando você utiliza esses métodos, getElementById, getElementsByClassName, metal, por exemplo, vou pegar aqui o cara, pegar todos os inputs, por exemplo. Eu tenho dois. Então eu vou pegar aqui, vai ter ideia, eu vou dizer que eu quero obter os inputs, certo? Então ela só vai trazer aqui dois inputs, que são aqueles inputs que eu trouxe, que eu pass e username, o length deles: 2.

Se eu utilizar o link aqui, eu posso colocar uma variável. Então, novamente, quando a gente vai se referir a elementos do DOM, a gente utiliza a variável iniciando com $. Então eu vou colocar aqui $inputs, cada uma variável, podem manipular caras. Eu vou chamar aquilo: inputs. Tá. Ele vai trazer pra mim, então, os dois inputs. Se eu quiser saber o length deles, eu uso length pra saber quanto se tem. Tenho dois pontos que eu consigo utilizar.

Só que aqui tem um porém, quando a gente utiliza dessa forma aqui. Imagine o seguinte. Putz, vou copiar o código que não conseguem qualificar global, só pra poder mostrar pra vocês o que acontece, estão lá, só que quem não tem documentos. Então eu tenho aqui o inputs, só agora, que é um array-like com dois itens de mesa. Se eu utilizar aqui aquele .length, ele vai dizer que eu tenho dois inputs, certo?

Só que, quando você utiliza o HTMLCollection, quando você vai obter HTMLCollection com um ele muito baixo, TagName ou ByName, são esses métodos que eu acabei de mostrar. Esses métodos são dinâmicos. Ou seja, quando você atribui uma variável a esses caras, esse valor que não é estático.

Por exemplo, adiciona mais um input aqui. Digamos que eu vá adicionar mais um input text, ou fazer uma cópia dele aqui. Eu vou adicionar dentro do... Fiz aqui mais um teste. Vou colocar aqui um com nome username2, para fazer diferente. E os n m e os N m2.

O que acontece quando eu chamar o inputs aqui no meu terminal? Você pode ver que eu não, no meu console, você pode ver que eu não vou fazer a atribuição novamente. Se eu fizer um length, olha só: ele vai trazer três itens para mim. Que ele trouxe três itens? Porque esse valor é mutável. Ele vai ficar automático: cada vez que você adicionar um novo input, ele vai colocar essa variável pra gente. Então essa variável nunca vai ter um valor estático, ela vai sempre ter um valor dinâmico, beleza? Sempre esse valor vai poder modificar conforme os inputs que estão sendo adicionados na tela.

Só para você entender a diferença do próximo método que eu vou mostrar pra você. Então o getElementsByClassName, getElementsByTagName e o getElementsByName, eles vão fazer o atual vai ficar dinâmica. Todos esses valores são dinâmicos. Qualquer item, em qualquer campo que for adicionado depois de você atribui o valor da variável, ele vai ser adicionado a essa variável.

## Efeito colateral

Em alguns momentos isso pode ser interessante, mas em vários momentos, onde uma aplicação grande, pode ser bem complicado e ruim, porque você pode está adicionando o campo dinamicamente, acaba modificando valores de variáveis que você não queria modificar. Isso é um efeito colateral que [a] gente chama, quando você modifica o valor sem você saber, ou você modifica um valor, digamos, um passo pra frente da tua, da tua aplicação. Então você atribui um valor para uma variável, aquela variável tem dois itens, e depois aquela variável [é] automaticamente alterada. Isso chama efeito colateral, e esse efeito colateral pode ser um problema [em] aplicações grandes.

## querySelector e querySelectorAll

Então, o que a gente tem pra resolver esse problema? Bom, a gente tem o querySelector e o querySelectorAll. O que são esses caras? Eles fazem uma seleção de elementos a partir de uma estrutura CSS, como se eu tivesse, como se fossem chamar esses caras, você vai ser assim mesmo.

Então, por exemplo, se chamar, que quiser mudar o valor dos inputs e dizer que os inputs são, você vai passar pra você. Mas uma coisa que está: inputs.length 3. Se eu remover ele também, ele também vai atualizar. Então vem aqui no console e controles, automaticamente ele vai ser 2.

Só que agora eu vou mudar. Eu vou dizer que o inputs vai ser document.querySelector, ou essa, ou com qualquer diferença dele. A diferença do qual que procurado pela Interpol é que eu conheci electro. Ele vai selecionar somente o primeiro elemento que ele achar. Se você fizer um querySelector aqui, input, exatamente o seletor aqui. Você vai fazer exatamente como é o seletor no CSS. Então você chama assim para utilizar ele. É dessa forma que você vai utilizar para chamar querySelector. Ele vai trazer somente o primeiro.

Se eu quiser pegar todos os inputs, eu vou utilizar o querySelectorAll. Isso vai trazer pra mim os dois inputs.

A diferença deles para os outros métodos é que eles não causam um efeito colateral. Se eu criar aqui um novo, um novo teste aqui, eles só vão copiar, colar aqui dentro no formulário. Se você chamar o inputs.length, ele vai continuar sendo 2. O inputs aqui vai continuar sendo 2. Como faço para atualizar? Eu preciso reatribuir novamente. Aí ele vai encontrar esse terceiro cara.

Então o bacana do querySelector e do querySelectorAll, aqueles não causou efeito colateral. E a partir de agora a gente vai utilizar somente eles pra selecionar esses elementos.

## Suporte e seletores CSS

Qual foi o suporte disso? Bom, querySelector, querySelectorAll: olha, eu tenho suporte desde o IE8. A única, a única, digamos assim, restrição entre eles é que, como eles fazem seleção a partir de 1, de 1, seletores CSS, se o seletor de CSS não estiver disponível para aquele navegador, o querySelector e o querySelectorAll não funciona.

Exemplo: eu tenho que os meus inputs, tipo text. Digamos que eu quero pegar todos os input. Eu tenho 2 aqui. 7. Como eu faço? Documentos. Ponto. Só quero pegar todos. Vou utilizar como se eu fosse utilizando o CSS, [type] igual text. Exatamente da mesma forma que eu utilizaria no CSS. Para utilizar, se eu fosse utilizar, eu faria isso aqui: colocaria os colchetes, usariam o LaTeX. Eu conseguiria selecionar os dois input. Olha que ele selecionou os dois e os que eu tenho aqui na minha tela. Beleza? Então, exatamente o estilo do selo. Então, espero, sempre que possível, utilizar.

Se eu quiser pegar pela classe, como faço? Vamos colocar uma clássica, então colocar uma coisa aqui, todos eles. Vou colocar aqui uma class input. Vou colocar aqui um id username, que é o mesmo de que eu, mesma medida que o mesmo do name. Aí eu peço a ele vc peça onde também, está?

Como faço para obter esses caras, para pegar esses caras aqui no console? Bom, eu posso utilizar aqui var input igual document.querySelectorAll, e chamar a class input. Tá, com o pontinho, que eu tenho algum com input. Até aqueles que você chamou inputs, era só isso, tornei me peça onde pude. Então os dois vão me retornar, vou aparecer quando eu utilizar input.

Se eu utilizar Quad, como eu, como faço para utilizar com a, também mesma coisa do CSS: input Document eleitoral, e eu utilizo a net. Se eu pegar o username aqui, input vai ser um array com um único item, serei, como eu vou utilizar. Eu não preciso utilizar o All, porque eu tenho só uma na tela. Eu posso utilizar só querySelector, e aqui ele vai trazer somente um elemento. Então o conhecê la mais um elemento, o excelente. Ou ele traz um array-like de elementos, ou HTMLCollection de elementos.

Só que o querySelector e o querySelectorAll, eles não são dinâmicos, beleza? Eles são estáticos. Lembre-se sempre disso: leitura era intelectual, são estáticos. Eles fazem a seleção pelo, pelo seletor CSS.

Tá bom? Por esse vídeo, era isso que eu queria mostrar. No próximo vídeo a gente vai continuar vendo mais algumas coisas legais. Agora já quem te viu todas as formas de selecionar elementos, agora [a] gente vai ver como eles conseguem começar a manipular esses elementos, beleza? Para isso, um abraço e até o próximo vídeo.
