# use strict: uso do with e global this === undefined

Olá, voltamos com um curso JavaScript Ninja. Eu sou o Fernando Daciuk, e nós estamos vendo sobre a diretiva use strict. Bom, nós já vimos que o use strict não permite a declaração de Baghdadi seu estado, e agora vai ver que o use strict também não permitiu o uso do with. O que é o with? Quem te nem viu ainda. Bom, a gente vai ver agora o que é bom.

## O que é o with

Basicamente, o with serve pra, digamos, diminuir o tamanho de um objeto. Então, por exemplo, vamos dar um exemplo lá: vou criar um novo objeto, que é aquele obj, que ele vai ter uma propriedade prop1, que também vai [ser] objeto, porque ele tem uma propriedade prop2, que também vai ser objeto, e uma propriedade prop3, que também vai ser objeto, que vai ter prop31. 3 1 3 2 4 3 2 3 3 3 3. Então basicamente criamos aqui um novo objeto.

Como faço para acessar as propriedades? Deixa o obj aqui no console.log. O mover primeiro esse objeto no nosso navegador aqui. Como é que ele fica aqui no browser? Olha só: o teu objeto tem uma propriedade prop1, também um objeto, que tem uma propriedade, de propriedade, que também é objeto, com propriedade prop3, e dentro de prop3 eu tenho o prop31, prop32 e o prop33.

Para acessar esse cara, ou fazer obj.prop1.prop2.prop3, é que eu tenho [o] objeto prop3 com o prop31, prop32 e o prop33. Não, olha só, que o meu objeto prop31, prop32 e o prop33 está. Basicamente, o with, ele vai servir para gente diminuir esse cara aqui.

Então ele funciona mais ou menos assim, ele funciona dessa forma. Aqui você vai utilizar o with. Ele é uma instrução: você vai colocar o objeto que você quer acessar, e então quer acessar o obj.prop1.prop2.prop3, e na hora de chamar as propriedades dele, prop31, prop32, prop33, eu não vou precisar repetir todo esse tamanho de objeto aqui. Eu posso simplesmente colocar um console.log para log prop31, prop32 e o prop33. Por que eu consigo fazer isso aqui?

Então basicamente ele vai dizer que o escopo que tiver aqui dentro, esse cara está mais competitivo, e aqui dentro vai ser esse objeto aqui. Então, basicamente, as variáveis que eu chamo aqui dentro, aqui, ele, ele sabe, são baseadas nesse ambiente aqui. Talvez só vá até tirar esse console.log daqui para facilitar a visualização. Olha só: tem aqui o prop31, prop32 e o prop33, está aqui, vão pensar que são as três e aqui. Beleza? O chamado salto proferido aqui pra você: ele vai retornar o 31.

Então isso, basicamente, o que ele faz: ele vai diminuir essa, essa quantidade de chamadas que ele pode fazer aqui, assim que tiver um objeto com muitas propriedades, muito grandes, que normalmente precisaria fazer isso aqui, né? .prop3. Aí pra chamar outro, tudo de novo: prop32; o outro, fala, prop33. Então basicamente o with, ele vai diminuir pra gente esse longo caminho.

## Por que o with não é permitido no modo estrito

Só que isso gera um problema, porque esses caras aqui dentro, eles podem se confundir com variáveis fora do escopo. Então, por esse motivo, o with não é permitido no modo estrito. Se eu colocar aqui a diretiva use strict, o que vai acontecer? Ele vai lançar pra gente SyntaxError, e vai dizendo que de molde. O código não pode ser incluído com um estreitamento. Então o with aqui é o estritamente do JavaScript. Ele não pode ser incluído no modo estrito, ele lança para a gente. O navegador que tem o ECMAScript 5 habilitado e ele vê a diretiva use strict, ele lança pra gente com with.

## this undefined no escopo global de funções

Uma outra coisa: que o escopo global dentro de funções, o this agora é undefined. Não existe, gente. Bom, a gente viu que o this aqui dentro de uma função, no escopo global, que a gente dá um console.log, ele, this. O que eu, this, representa fora de objeto? Ele representa o objeto global; no caso do browser, do navegador, [o] objeto global é window. Então, nesse caso, o this, ele vai representar o objeto global.

Só que isso tem um problema, de que, por exemplo, se você tem uma função lá, lembra do time do último desafio que a gente criou? A gente criou lá um construtor Person em João Pessoa, e a gente colocou um ponto que colocou aqui. Ele recebeu name, lastName [e age]. Aí this.name recebeu name, this.lastName recebeu lastName, this.age recebeu age. Sim, chamar new Person e passar em 'Fernando', 'Daciuk', 30.

Eu estou criando um novo objeto a partir do construtor, e esse meu novo objeto então vai ter as propriedades name, lastName e age, com esses valores que eu passei aqui, o parâmetro, certo? Olha só que legal: eu tenho um novo objeto com as propriedades nem me leve nem cliente.

Só que tenho um grande problema: se eu não utilizar o new e chamar simplesmente o próximo como uma função da física. Porque o que acontece? Se eu chamar um empréstimo como uma função, o this já não é mais em referência ao objeto, ou não, pois estão sendo objeto, eu estou chamando o Person como uma função. Olha só o que acontece nesse caso. A função retornando eu faria a função peça, mas olha: eu tenho uma propriedade aqui global, que era Fernando, que eu tinha colocado. Eu tinha propriedade. Isso, name, dá que eu tenha a propriedade de 30 está em escopo global. Olha só que loucura!

Então tudo o que você consegue acessar aqui no console, as variáveis, é que você consegue acessar aqui por causa de escopo global. É a mesma coisa que eu ter um console.log e que name parece nem. Olha só, o Fernando Daciuk 30. E se eu colocar o [new] aqui, aí ele está instanciando um novo objeto. Aí ele vai dizer que não existe nenhum. Por exemplo, o nome não está definido, nem é porque a gente tem um escopo global, ele, aquele problema, quem tinha, tinha criado ainda, quem tinha carrega a tela. A variável continua [no] escopo global, mas o cinema não tinha definido ainda. Então ele vai dizer que o cinema define cinema e não isso está definido, porque eu criei com new, ou seja, eu criei um novo objeto a partir cima. Então this, ele se refere a esse meu novo objeto que eu queria.

E que, quando eu não uso o new, eu uso simplesmente o preço, eu uso como uma função, ele atribui isso no escopo global. Então é a mesma coisa que eu utilizar window.name, window.lastName, window.age, pendura esses caras, tudo nesse escopo global. Já que esse é um grande problema. Esse é um problema bem grande que a gente tem.

## O que o use strict muda no this

O strict, ele não vai permitir a gente fazer esse tipo de coisa, pendurada no escopo global. Da qual a gente faz isso, utiliza a função aqui nesse escopo global, o que acontece? Ele disse que não é possível setar a propriedade name, deixando frente, porque, por aqui, this é undefined.

Se você tentar executar o this aqui, aqui no browser, ele vai ser o window. Mas aqui, porque eu estou no escopo global. Mas aqui dentro da minha função, se eu tiver um console.log no this aqui, ele vai dizer que o this, undefined. This igual undefined. Isso aqui ele deve retornar. Mas se eu não estiver no modo estrito, então isso vai ser falso. Não é undefined, porque o this igual ao window, dizer o desenvolvimento lindo.

Então, basicamente, isso: o use strict, ele não deixa. Ele faz com que o this, ele seja undefined, ao invés de ficar pendurado no escopo global. Beleza?

Por isso eu queria mostrar por enquanto. No próximo vídeo [a] gente vai continuar vendo algumas coisas ainda sobre o use strict, de algumas coisas que ele não permite fazer, o que ele entende alguns problemas de acontecer. Beleza? Então até o próximo vídeo.
