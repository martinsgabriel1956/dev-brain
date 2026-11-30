# JavaScript Ninja: arrays (toString, concat, unshift e shift)

Olá. Voltamos com um curso JavaScript Ninja. Eu sou o Fernando Daciuk, que, após fazer a revisão do desafio da semana 12, vai conversar um pouquinho mais sobre array.

Bom, a gente já conversou aqui. A gente já sabe que array, na verdade, em JavaScript, são objetos; que JavaScript não existem array de verdade. Eles são objetos disfarçados. Ele está enganando ele, mas a gente consegue utilizar eles como, como objetos inumeráveis. No caso, a gente consegue então utilizar as que são criadas em 0, 1, 2, 3, 4, 5, etc. E as propriedades são criadas manualmente. E você e os kits. No caso, elas são implícitas, elas não aparecem de verdade.

Então você está, então, basicamente, quando você tem um array, você cria um array assim: 1, 2, 3. E pra você obter os itens, os itens de array, o criar variáveis que tem um array 1, 2, 3. Se eu pegar zero, ele vai devolver o valor. Ou seja, o índice zero do array e o valor, certo? E o array usar isso como... a gente sabe, eles são objetos em JavaScript. Eles têm propriedades e eles têm métodos.

## toString

Então, por exemplo, eu tenho o array.length 3. Eu posso adicionar mais um item no meu array com o método push: eu adiciona mais um item no meu array, né. E a gente tem também uma propriedade no array chamada toString. A gente viu que o objeto não estava escrito que o objeto. Ele tem uma propriedade toString, e também que ele é uma, ele é uma, ele é uma função. No caso, ele é um método que ele vai converter o nosso objeto para string.

Então, se eu tenho lá um objeto, 1, 2, 3. Quando eu uso o objeto com toString, ele converte num formato lá que ele acha que é mais conveniente. Ele bota o conceito object Object lá, e ele utiliza o método toString para fazer isso. É assim que funciona no método toString no objeto.

Mas, quando nós temos um array, por exemplo, ele também tem um método toString. Como funciona o toString no array? Olha só o que ele faz. Na verdade, ele pega todos os itens lá do array, ele converte para uma historinha, ele separa cada item com uma vírgula. Exatamente como acontece com o join.

Você pode ver que ele não modificou o array principal. Ele simplesmente retorna, mas ele não vai modificar array para dizer que o array vai ser uma string agora, não. O array, a minha variável array, continua sendo o array, mas ele me devolve um novo, um novo, e uma nova string com os valores do array. Então, pode ver que o array, ele continua intacto aqui.

Se eu utilizar um método sem parâmetros, a gente viu que ele faz exatamente a mesma coisa. A única diferença entre o join e o toString é que no join você consegue passar parâmetros, e nesses parâmetros é um parâmetro que você passa. Você especifica qual tipo de separador que vai ter cada tendência array. Aqui, no caso, eu estou dizendo que não vai ter separador, né, que o separador você não vai dizer nada, pois eu passei em branco. Se eu quisesse separar por traço, eu posso passar assim. Se eu quisesse separar por espaço traço, era só passar um espaço, traço, espaço, que ele vai separar cada item do array dessa forma que eu utilizar.

Então, basicamente, essa diferença. É assim que você tira do toString. Ele tem uma implementação diferente em cada tipo de objeto escrito que está; mais pra frente a gente vai ver quais são essas outras implementações.

Então, basicamente, no array é assim que ele funciona, e ele converte no mais tem o array todos os elementos do array, ele pego convertido, mas sem os colchetes. Pode ver que ele não colocou os colchetes, e ele separa por vírgula cada elemento que existia no array, e converte tudo isso em uma beleza. Basicamente, é assim que funciona, então, o método toString dos arrays em JavaScript.

## concat

O próximo método que nós vamos conhecer: o método concat. Que faz o método concat? Bom, já dá pra imaginar mais ou menos o que ele faz. Quem sabe, concat, ele vai significar concatenação.

Então, por exemplo, eu tenho um array 7, 1, 2, 3, 4, e eu vou concatenar um número no array. Vou concatenar o número 5, por exemplo, no array, certo? Então, basicamente, o que ele faz: ele faz mais ou menos aquilo que o método push faz no array. Na verdade, ele junta, ele une array com alguma coisa, ele, ele vai, e você pode ver que ele não... Ele não simplesmente modifica o array principal. Ele simplesmente cria, ele gera um novo array pra você, ele gera um novo array com os novos valores.

O método push, ele modificou o array, o seu array. Então, você deu array.push aqui: 5. Aí sim, ele chama o array, ele vai retornar, ele vai me dar o meu array, ele vai modificar o meu array principal. E se eu uso concat, vou colocar o 6 agora, concat, ele me retornou o novo array, mas o array principal ainda está intacto, com simplesmente com os números de 1 a 5 ali, está?

Então, basicamente, pra quê? Para que serve concat? O que eu posso fazer com, com cara de bobo? Eu posso concatenar também outro array. Eu tenho um array que vai até o 5, e eu posso colocar possui 6, 7, 8, 9, por exemplo. Ele vai me gerar um novo array com esses valores aqui, está? E eu posso adicionar quantos ainda eu quiser. Se eu quiser colocar aqui um outro array, 10, 11, 12, ele vai simplesmente concatenar os arrays, é array só, aí vai juntar pra você.

A única coisa que o concat não faz é pegar um array multidimensional e quebrar ele num array só. Então, que o array multidimensional, multidimensional, é basicamente isso aqui: é um array dentro do array. Então, por exemplo, tem 7, 8, 9. Aí o outro, outro item vence um array, colocar aqui 12, 13, 13, 14.

Então, basicamente, o que é que ele faz? Ele vai... Se tem um array dentro de um array, ou seja, um array multidimensional, ele tem mais de uma dimensão, mais de uma estrutura ali, ele vai simplesmente manter o array. Ele vai tentar tirar array inteiro dentro do 6, além do 6, 7, 8, 9, até o... vai pegar o segundo array, vai simplesmente pegar como se fossem propriedades, vai pegar suas propriedades e adicionar esse primeiro array que... Então, com um, ele não vai quebrar arrays multidimensionais, beleza?

Então, eu posso passar tanto array como eu posso passar valores normais ali, com um parâmetro, que ele vai concatenar no meu array principal, beleza? Basicamente, esse é o uso que nós podemos fazer com concat del universo: concatenar dois itens de array, ele vai gerar um único array, beleza, sem modificar o array principal.

## unshift e shift

Beleza, então é isso. O próximo método que nós vamos ver: o método unshift. Que faz o método unshift? Bom, a gente já viu o que tem lá meu array. Se eu der um array.push, ele adicionou um item no array e retorna o array do meu array. array.length... Ele não retornou o número que eu coloquei quitado. array.push, colocar aqui B, por exemplo. Ora, vai retornar 7. array.length, ele retorna. Beleza.

E ele modificou o valor do array. A gente viu que o array.pop remove o último item do array e retorna esse último item, certo, modificando o array principal. E tem agora o método unshift. Que faz o método unshift? O unshift, ele vai adicionar um item no início do array. Então, por exemplo, vai de samba no começo do array o número zero. Ele vai retornar também o length do array. Então, você se chamar o array, olha só, ele retornou aqui. Os números estão bastante simples.

Basicamente, o que o array.push faz: ele adiciona no final. O array.unshift adiciona no começo. O array.pop remove do final um item do array. Beleza.

E agora tem também o método shift do array Talk. Que faz o método shift? Bom. A gente viu o que tenho lá o meu array. O array.push adiciona um item no final, certo? Adicionar ali array.push... adicionem ali um item no meu array: 0, 1, 2, 3, 4, 5, 6, 7, 8. O array.pop remove este último item. array.unshift adiciona um item no começo. Então, se eu colocar o -1, por exemplo, ele vai adicionar no início do array. E o array.shift faz o quê? Como você já pode ter previsto aí, ele vai remover o primeiro item lá do array e então olhar aquele item removido. Basicamente, isso que ele faz.

Então, são esses os mais alguns métodos de array que eu queria mostrar pra vocês. Então, não confunda. Eu sei que os nomes, muitas vezes, preciso desses métodos, eles não são tão simples guardar assim. Push, talvez, seja mais simples, porque ele está adicionando, ele está empurrando para dentro do array um valor. O pop está removendo. Agora, o antigo tio shift, que não ficam tão claro; do shift, que até fica, por aqui, né. A remoção está removendo do começo, e o unshift, que faz o contrário do shift, ele, em vez de, ao invés de remover, adiciona um item no início do array.

Então, basicamente, era isso que eu queria mostrar para vocês nesse vídeo. Nos próximos, nós vamos ver mais algumas propriedades, mais alguns métodos de array bem legais que podem utilizar aí. Beleza? Até.
