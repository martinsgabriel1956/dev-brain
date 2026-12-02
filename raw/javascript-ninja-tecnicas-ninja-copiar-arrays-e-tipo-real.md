# Técnicas ninja: copiar arrays e descobrir o tipo real de um objeto

Olá, voltamos com o curso JavaScript Ninja. Eu sou o Fernando Daciuk, e agora eu quero mostrar para vocês duas técnicas ninja, duas coisas legais que a gente pode fazer quando precisar fazer algumas maracutaias no JavaScript, por exemplo.

## Copiar arrays

Primeira coisa: é copiar array. Como você faz para copiar array? Basicamente, quando você tem dois... isso, vou mostrar para vocês. Um exemplo básico: tenho aqui um, dois, três, quatro, cinco, certo? Você tem esse aí: um, dois, três, quatro, cinco. Se você der um console.log aí, você vai poder ver o array aqui na página, obviamente.

OK. Quando você quer copiar esse array, se você fizer arr2 = arr, por exemplo, você sabe que isso aqui é errado. Apesar de ele mostrar os dois arrays, os dois arrays vão ser iguais e não vão ser uma cópia do outro, correto? Eu só queria usar isso aqui. Chamei o arr2 baseado no arr, mas os dois são iguais. Ou seja, retornou true quando eu verifiquei o arr igual a arr2, porque a gente já viu que objetos são passados por referência.

Então, se eu tenho um tipo de objeto, desse tipo de objeto, array, pode ser function, pode ser qualquer tipo de objeto. Foi esse objeto literal mesmo. A gente sabe que [a] gente passa array dessa forma, a gente simplesmente faz uma referência de um array para o outro. A gente não faz uma cópia real; na verdade, pode ser uma referência. Ou seja, usar as duas variáveis, arr e arr2, apontam o mesmo array. Como eu faço, então, para fazer uma cópia desse array?

Bom, vendo aquilo que a gente já aprendeu, o que ele pode fazer para fazer uma cópia é utilizar o arr.map, né? Você faz o map, function aqui, porque tem o item, retornar ao próprio item. Basicamente isso, que eu vou fazer uma cópia do array, e os arrays já vão ser diferentes, porque o array... o método do map, ele retornou aquele diferente. Então aqui você viu: ele tirou dois arrays iguais, iguais, só que eles não são o mesmo. Eles não apontam para o mesmo lugar. É uma das formas de fazer isso, só que com o map você precisa de pelo menos uma propriedade, uma função aqui para fazer isso.

## slice

Qualquer outra forma de você fazer é você utilizar o slice. Como assim, slice? Todo mundo sabe que o slice, basicamente, que vai fazer o quê? O slice, ele vai... ele vai pegar e vai selecionar uma parte do array para a gente. Então eu quero selecionar a partir do 2, selecionar três itens. Então o arr2 vai ser somente aquilo, ou melhor, o slice. Se ele pega bem... até aí, sim, no caso da... Então eu quero do 22 até o 23. Se eu quiser do 22 até 25... então vou selecionar o 2: 0, 1, 2, 3, 4. Na verdade, ele pega até o último. Isso, não tenho 25, só tem 24.

Se eu passar o que era até o 24, na verdade ele não me traz o último índice, o índice. Então, lembrando que ele traz... ele pega sempre do índice que você começou, que você quer pegar. Então eu quero começar a partir do 22, que é o 0, 1, 2. Tempo vai pegar a partir do 3 até o 24, estou 0, 1, 2, 3, 4. Só que ele não pega o 4. Então que ele vai trazer 3 e 4 para 20. Ok? É isso que o slice faz.

Se você não passar o segundo parâmetro, ele pega a partir dali, a partir de 22, todos os índices, e vai pegar até o final, correto? Se eu passar aqui, ele vai pegar a partir do 21, que é o 2, todos os índices. E se eu passar o índice 0, ele vai fazer... ele vai pegar todos os índices. Da mesma forma, se eu não utilizar isso, ele vai pegar a partir do zero, todos os índices. Ou seja, olha só: usando slice sem parâmetro, ou com o zero, eu faço uma cópia do array. Eu posso fazer uma cópia do array utilizando somente slice.

## Copiar um array-like com Array.prototype.slice.call

E se não for o array? Por exemplo, se for um elemento do DOM. Por exemplo, eu tenho um chaveiro... 17. Eu tenho várias divs aqui. O que eu posso fazer? Digamos que vou pegá-la de... document.querySelectorAll, div, que isso vai selecionar todas as divs, né? Digamos que eu quero fazer uma cópia das divs. Como? var divsCopy, que eu posso fazer: Array.prototype.slice.call, passo divs, que só eu faço a cópia das divs aqui.

Então vou ver isso aqui funciona. Comentar aqui. console.log divsCopy, e vou verificar se divs é igual a divsCopy. No console, então, eu tenho uma lista de divs. São 12 jogos que entre um e adivinhem, tenho uma cópia dela, e adivinhem, divina também. Elas não são iguais, ou seja, uma cópia que eu tenho.

Ou seja, se você consegue utilizar slice com o array, você consegue usar slice direto. Se não for um array de forma regular, é que você pode usar o método slice com Array.prototype, usar o call para passar quem é o this, e fazer a cópia também dessa decisão. Isso, ok? Bacana. Bem, bem simples. Então, uma forma de você fazer cópia de array utilizando uma única linha de código ali.

## O tipo real com Object.prototype.toString.call

Uma outra coisa legal que quero mostrar para vocês é como saber o tipo de dado real de um elemento. Como saber que tipo de dado real? Bom, você sabe que tem a propriedade do objeto, de .prototype., em que ele vai retornar... A gente sabe que ele tem algumas peculiaridades. Você dá um console.log pegando array e usá-lo... o arr. O que ele vai retornar para a gente? Ele vai retornar aquele array no formato de string, certo?

Se alguém tiver um objeto, prop1 igual 2, se tiver o objeto, isso implica que ele retorna para a gente? Ele retorna ao object Object, que parece que não tem muito uso. Mas olha só que da hora: quando você tem, por exemplo, quando você consegue utilizar o prototype, o call aqui, que você consegue fazer, você como consegue passar o this para esse método. Então você consegue passar outros tipos de objetos pra esse cara.

Então, o que acontece? Como é que eu vou saber... para pegar... vou criar uma função aqui que vai retornar... aí está. Ou melhor, o que vou fazer com array aqui primeiro, só pra você ver. Boqueirão aqui, aqui: 1, 2, 3. Bem simples. Vou fazer o seguinte: vou dar um console.log Object.prototype.toString.call, porque eu vou passar o this, que vai ser o meu arr. Se eu passar lá como this, a gente vai usar o toString do Object, que retorna aquele object Object, certo? Só que se eu passar com o [call] ali, que ele retorna o array, talvez só ele vai retornar o tipo daquele objeto.

Ou seja, ele... lembra do typeof, que está aí? typeof, quando você utiliza, quando você utiliza o tipo de objeto: typeof arr, o que é que eu acho que ele vai fazer? Ele vai verificar o tipo daquele elemento, que tipo daquele objeto ele é: o objeto, certo? O array, ele é o rei do objeto, mas na verdade não é um objeto, ele é um array. E se ele quiser saber exatamente se ele é o array, a diferença de array, o objeto, não tem como saber utilizar o typeof. Ou seja, lembra daquela dica que eu dei algumas aulas atrás, que o typeof, ele deve ser utilizado para... ele deve ser utilizado somente para tipos primitivos do JavaScript. Então number, string, boolean, o typeof vai conseguir pegar esses tipos.

Agora, caso você utilize o typeof de objeto, que seja array, function, ou qualquer outro tipo de elemento que seja objeto, ele pode se tornar só object, e não tem como você saber o tipo de objeto. Usando o Object.prototype, você consegue ver que ele é um objeto do tipo Array. Então o array, objeto do tipo achei que uma fonte, como, por exemplo, puxou o efeito.

E se eu passar aqui uma function, aqui, toString, prototype, call, isso aqui, não confundir. Se eu passar uma function aqui, ele vai dizer que o tipo de fala que é function, está exatamente da mesma forma que se ele tiver arguments aqui. Olha só que da hora: estou dentro da função, agora dentro da função, vou verificar o objeto arguments, se dá o arguments, se ele é um tipo de... ele é um tipo de objeto do tipo Arguments. Então ele vai mostrar para a gente. Se a gente executar a função... ele não vai mostrar nada. Portanto, a função era só Object Arguments.

Então, utilizando essa técnica do Object.prototype.toString.call, e passando quem [é] o this ali, você consegue pegar o tipo de qualquer tipo de objeto. Essa, hoje, podemos dizer que [é] a maneira mais segura de você pegar um tipo de objeto [em] JavaScript, é usando esse formato aqui.

## Funções isFunction, isArray, isObject e isNumber

Você consegue tirar o método pra isso aqui, você consegue criar uma função. Por exemplo, função isFunction, e isso, por exemplo, porque você vai passar aqui o teu, o teu tipo de objeto, que você vai dar um detalhe: Rei.prototype.toString.call, vai passar esse objeto quando vai ser executado. Olhe, logo isso: aí você vai passar uma foto, estou preparando, ele vai dizer que aquilo é uma função. Que se você passar um array, isso, um, dois, ele vai dizer que aquele cara é o array.

Então você consegue verificar, fazer vários métodos a partir dele, do is aqui. Você consegue ver o tipo de objeto, você consegue criar uma função que isArray, por exemplo, passando o objeto aqui, para saber se é um array. Então você passou isso ao objeto. Se o retorno desse aqui é retornar se o objeto é igual a objetos. Se for array, ele vai retornar, então, seu retorno. O retorno dessa função, ele traz o que eu vou estar aqui. Isso é só isso está aqui. O objeto seria passar um objeto. Aí ele vai instalar aqui. Olha que o arr: verifico que ficaram array, que teria uma função. Então isArray, que chamou isso lá em cima, e passa objeto aqui por parâmetro, e vai verificar se o leitor é esse aqui: Array. Se for array, ele vai retornar true. Array.

Então a gente consegue verificar se um array está. Eu posso criar uma função fantoche: isObject, passar o objeto aqui, ou ali, se eu faço só isso. Se o obj for igual object Object, então ele vai ser um objeto. Para verificar se é uma função, você faz isso: você passa aqui o bilhete até o segundo, essa segunda parte aqui sempre vai dizer: isso é uma função.

Então, um console.log aí, que eu posso vivenciam isso. Faço uma função aqui por parâmetro, que ele vai verificar se essa função é realmente uma função. Ele retorna true. Se eu passar, por exemplo, o número, então ele vai retornar false, porque na verdade ele não está correto. Eu vou saber, para saber se eu não posso fazer também uma função aqui: isNumber, vai mudar aqui. Se for para não ver isso aqui, vai fazer com que esse número não venha, para saber se é realmente ou não. E ele retorna.

Então, pra você ver, aqui, isso aqui pode ser bastante útil pra gente testar tipos de objetos que a gente vai ter. Esse tipo de... [a] gente pode fazer uma função para cada tipo e chamar essa função quando a gente quiser testar os tipos exatos dos nossos objetos. Dessa bola, era isso que eu queria mostrar esse vídeo, ok? Um grande abraço, e até o próximo vídeo.
