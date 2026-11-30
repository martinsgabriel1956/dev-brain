# JavaScript Ninja: criação de objetos com Object.create

Olá, voltamos com um curso de JavaScript. Eu sou o Fernando Daciuk, que é na noite um vídeo em que estava conversando um pouco sobre o Object.create. Então ele conversou sobre protótipos. Você viu que cada objeto, ele tem um protótipo, e que ele vai herdar de outro objeto. Isso chama herança no JavaScript: quando você olha, você tem um objeto que é criado e ele herda propriedade de outro objeto, com objeto, Object.create, e vai fazer mais ou menos isso. Então vamos ver na prática como é que funciona.

## Herança com Object.create

Por exemplo, eu tenho lá o meu objeto. O meu objeto, ele vai ter uma propriedade x, x 1, uma propriedade y, 2. Estado queria que um objeto. Eu vou criar um objeto 2, que ele vai criar um outro, um segundo objeto, que vai herdar as propriedades do objeto principal, do primeiro objeto.

O que acontece: é chamar o objeto 2 aqui, ele vai, ele vai ser um objeto vazio. Você acha maravilhoso dois pontos para outro tipo, certo? Ele não tem esse objeto. Ponto, esse objeto: quando você chama o objeto 2, por exemplo, ponto x, ele vai retornar para mim o valor. Por quê? Porque, quando eu criei o objeto, ele herdou o valor de x ao lado do objeto que eu criei, e ele tem também, então, uma propriedade x, uma propriedade y. Se eu chamar o objeto 2 ponto y, ele vai trazer um valor 2.

Então, para você entender que o Object.create, ele cria um novo objeto. Não é uma, não é uma referência para o objeto, ou simplesmente o objeto 2 herdou valores do objeto. Se eu mudar que no objeto, por exemplo, o objeto um ponto x for igual a 2, então um objeto 2 pontos x também vai ser igual a 2, porque eu mudei no objeto principal.

Agora, que se eu mudar no objeto que eu criei, por exemplo, no objeto 2, eu colocar como lá o valor de x. Se olhar o objeto 2, x ou y, se olhar ao objeto normal, o ponto x vai continuar sendo 2. Então, assim, o objeto e o objeto que herdado, ele não muda o seu valor. A única coisa que muda o valor do objeto que está sendo, que está sendo criado, ele herdando as propriedades do primeiro objeto.

Então, assim, eu crio o primeiro objeto com duas propriedades, x e y, e o objeto 2 herdou essas propriedades. Mas aqui eu consigo sobre isso que ele vê essas propriedades: quando eu modifica o valor de uma propriedade já existente no meu objeto, então modifica essa propriedade que o objeto 2 está para criar um objeto.

Se eu quiser, por exemplo, criar um objeto vazio, eu poderia usar o objeto aqui, eu poderia usar o Object.create e passar simplesmente um objeto vazio, que esse meu objeto, por mais que ele esteja vazio, ele vai olhar as propriedades do Object.prototype. Visualmente, ele não tinha uma propriedade, não parece ter uma propriedade, mas o JavaScript, ele tem algumas propriedades de objeto. Um exemplo delas é toString. Se eu chamar o objeto.toString, isto é uma propriedade do dono do objeto, desse objeto, o objeto, o objeto que está do Object.prototype. Então, essa é o objeto que ele tem, porque ele herdou do Object.prototype. Quanto, quanto tempo ele tem essa propriedade. toString converte o valor do objeto em string, sem retorno, em que ele traz.

Então, é interessante você saber isso. É um pouco, um pouco mais complicado, mas é bem importante que você entenda essa parte. Então, vou começar de novo aqui.

Você pode criar o objeto literal dessa forma, e o objeto literal, ele também herda propriedade do objeto principal de JavaScript. Então, você chama o objeto.toString, por exemplo, que é uma propriedade do objeto, ele vai ter essa propriedade. Se você criar, por exemplo, um segundo objeto, objeto, ou objeto mesmo, eu colocar algumas propriedades aqui: o x vai ser igual [a 1], o y vai ser igual a dois. E o objeto dois, se vou dizer a ele que tudo isso vai ser um objeto vazio, está bonito: dois pontos x não existe, objeto dois pontos y não existe.

Agora, se eu disser que o objeto 2 vai ser criado a partir do objeto, aí a coisa muda. Ele ainda não tem nenhuma propriedade própria dele. Ele não teria uma propriedade própria, mas ele herdou do objeto um x ou y. Então isso que é interessante você entender sobre herança. Eu já disse que prestar esse tipo de coisa interessante a você. Você sabe. Você ver como é que, como isso funciona.

## Um terceiro objeto

E, se eu criar, inclusive, um terceiro objeto aqui, por exemplo, um objeto três. Se eu criar um objeto de três, Object.create, o objeto 2, que vai dado. 2. O meu objeto 3, ele também vai ter as propriedades, as propriedades x e a propriedade y, que herdou do primeiro objeto, o objeto. 2 não tem essas propriedades, o objeto principal tem essas propriedades.

Se você descrever o objeto 2 pontos x e dizer que ele é igual a 2, o meu objeto 3 pontos x também vai receber esse valor, 2, porque o objeto 3 herdou do objeto 2, que o meu objeto principal não mudou o valor dele. O x continua valendo 1.

Então, assim, o objeto pai, ele não mudou seu valor. Se o objeto, o filho, modificar o valor que ele herdou do objeto pai, o objeto pai não muda. O objeto, o pai, continua com o mesmo valor, mas o objeto filho muda. E, se esse objeto filho for pai de algum outro objeto, ou algum outro objeto da idade dele, então os filhos também vão receber o novo valor.

Como você vê, que o objeto normal, objeto dois, objetos 3, são três objetos diferentes. Inclusive, se você tentar verificar que esse objeto 3 é igual ao objeto 2, ele vai dizer que é falso, porque não são objetos iguais. Eles, estou criando um novo objeto, mas fazendo herdar os valores do meu objeto anterior. Essa é a ideia de você utilizar o Object.create, ok?

## for...in e hasOwnProperty

Uma coisa interessante de você saber sobre as propriedades é o seguinte: quando você, por exemplo, tentar enumerar as propriedades, quando você tenta acessar as propriedades do objeto, por exemplo, ter um objeto aqui que tenha um x ou y, e ter um objeto 2, x, tem o objeto 3, que não tem nada. Então, por exemplo, a gente viu algumas aulas atrás em que ele acessa a propriedade do objeto. Se eu usar um for aqui no objeto, por exemplo, prova objetiva disso, console.log do prop, para mostrar propriedade que, então, console.

Eu vou fechar o livro e mostrar o x ou y, porque o objeto tem o x ou y. Coisa, o que acontece? Se eu fizer isso no objeto 2, por exemplo, é que vai acontecer. Se eu fizer isso no objeto 2, d um console.log, algumas propriedades dele. Olha só o que vai acontecer: ele mostra também o x, y. Mas, se chamar o objeto 2, ele não tem as propriedades x, y, só tem um x, porque ele mostra todas, porque os x e y foram herdados. Mesmo esquema se eu tentar enumerar as propriedades do objeto 3. O ponto log mostrou o prop aqui. Ele vai mostrar também o x, y.

Então, o que acontece: você pode ver que, quando você usa o for...in, ele vai enumerar as propriedades. Ele vai tentar acessar as propriedades, as propriedades herdadas, tamanho do objeto. Estado: como faço para não acessar as propriedades herdadas?

Bom, a gente tem, a gente tem um método de objeto chamado hasOwnProperty, que ele verifica se aquela propriedade específica daquele objeto está. Então, por exemplo, eu tenho que objeto, meu objeto, que tem o x, y. Se chama, por exemplo, o objeto.hasOwnProperty aqui, verificar se ele tem a propriedade x, ele vai retornar lo, porque ele vai dizer que o x pertence ao objeto. Agora, se eu fizer isso com o objeto 2, o 2 também tem o seu próprio x. Mas, se eu perguntar pelo y, ele vai dizer que é falso, porque o objeto 2, ele não tem a propriedade y: a propriedade do objeto 2 foi herdada do objeto principal. Da mesma coisa se eu tentar acessar do objeto 3: tanto o x como y pode tornar falso, porque o x e y são herdados.

Então, se você quiser fazer um check in por cada objeto e mostrar somente as propriedades que são próprias dele, e que são deles mesmo, então você pode fazer uma verificação pelo resto, utilizando o método próprio. Então, por exemplo, você vai fazer lá for do prop in o objeto 2, por exemplo, e eu vou fazer esse objeto 2 ponto, se tiver a propriedade, na sua propriedade, foi dele, então console.log do prop. Eu vou fechar aqui. Logo, ele vai mostrar só o x. Se eu fizer isso por três, se não vai mostrar nada, porque eu terei esse objeto 3 não tem nada. E, se eu fizer com ele, vou mostrar um x, y, porque o x e y são do próprio objeto.

Então, é legal você entender, também é legal saber que esse método comprou para ele verificar por propriedades específicas do objeto, propriedades que são dele, ele mesmo, não propriedades herdadas. Então, é interessante você saber, você sabe sobre isso. Beleza, então era isso que eu queria mostrar para vocês esse vídeo. Até o próximo.
