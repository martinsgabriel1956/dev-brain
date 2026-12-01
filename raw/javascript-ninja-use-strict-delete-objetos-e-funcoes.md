# use strict: o operador delete, objetos e funções

Olá, voltamos com um curso de JavaScript Ninja. Eu sou o Fernando Daciuk, e nós estamos conversando sobre a diretiva use strict.

Então, no último vídeo, nós vimos que não existe with no modo estrito, não o this quando ele está em escopo global. Na verdade, olhando undefined, ao invés de ser igual ao objeto global.

## O operador delete

Está uma outra coisa, que é o operador delete. Quem te viu algum, algumas horas atrás. Ele lançou o erro se ele não puder deletar. Como assim, se ele não puder deletar? Bom, tem algumas regras que [você] ainda não viu, que o delete não pode ser usado.

Então, por exemplo, tem um objeto, eu: prop1, prop2 e 3. Basicamente isso: tem um objeto aqui normal. Vou mostrando o console no objeto: eu tenho aqui um objeto com as propriedades prop1, prop2 e 3.

O que acontece e se eu quiser deletar propriedade prop1? Como eu faço? Uso a palavra-chave delete, objeto e a propriedade que eu quero deletar. Ele, basicamente, outro. Se eu mostrar o objeto aqui, ele vai mostrar o objeto com as propriedades do prop2, do prop3 só, porque ele, prop1, foi deletado, ou com sucesso.

Só que o delete não consegue deletar, por exemplo, variáveis. Quando você declara uma variável normal assim, myVar igual a 2, você tentar deletar ela, ele vai retornar false, dizendo que eu não posso deletar essa variável, que se chama myVar. Que você vai ver que o valor dela continua sendo 2. Ele retorna false porque ele não consegue deletar variável, mas var.

O que acontece: sem o modo estrito, ele simplesmente retorna false e não faz nada. No caso aqui, fora do modo estrito, o delete não faz nada, é avaliada como false. Mas no modo estrito, ele lançou o erro se não puder deletar. Se tiver no use strict, [o que] vai acontecer? A gente vai saber que o delete não é qualificado no modo estrito, dá pra deletar essa variável.

Eu posso continuar aumentando a propriedade do meu objeto, pode continuar. Ele vai retornar, ele é avaliado como true essa expressão aqui, porque ele consegue deletar. Agora estão tentando deletar o objeto inteiro. Aí ele não vai deixar, porque ele disse que não é qualificado no modo estrito para deletar objetos, ou para deletar coisas que ele não poderia.

Se eu não tivesse um modo estrito, ele conseguiria deletar o meu obj aqui? Olha só: não deleta. Ele não delete o objeto, ele simplesmente retorna false, e o objeto ainda está aqui. Ele só retorna e então delitos. Ele só deleta propriedades do objeto, que ele retornou, porque ele inventou a propriedade do Estado e entrou no objeto agora com a propriedade da propriedade do Estado dele. Ele serve para deletar propriedades de objetos, e não deleta variáveis, e ele não deleta objetos, e não deleta valor. Ele não deleta qualquer tipo de coisa que não seja uma propriedade de um objeto que você criou dessa forma. Beleza?

## Propriedades com o mesmo nome em objetos

Para objetos, outro uso do use strict: para objetos, as propriedades, elas devem ter nomes diferentes. Isso é meio óbvio, assim, que as propriedades do evento têm nomes diferentes. A gente sempre fez os nossos objetos com propriedades com nomes diferentes. Mas se eu fizer isso aqui, por exemplo, colocar duas prop1, [o] que vai acontecer se eu der um console.log no meu objeto? Olha só o que acontece. Ele simplesmente mostra a segunda prop1, um pouquinho, sobrescrever a primeira. Ele mostra a prop3, que mostra o prop2, que é prop2. Não existe, e a prop1 vira, pega o que foi declarado depois.

Só que no modo estrito eu não posso fazer isso. Basicamente, o que acontece? Seus filhos dessa forma. Bom, aqui no Chrome ele não estava onde eu estava. Provavelmente por causa de um bug, para, deve ser um bug do Chrome. Mas se você olhar na documentação do use strict, você vai ver que não é permitido propriedade com o mesmo nome utilizando o use strict. É um esquema só para se saber, guardando documentação aqui, está? Só para você, só para você ter uma ideia aqui. Olha só.

Então, qual o próprio cinema é um objeto literal. Então as propriedades em objetos literais devem ser únicas. Código normal pode ter propriedades duplicadas, com o último determinando o valor da propriedade. Então, se eu não tiver no modo estrito, vai acontecer aquilo, que aquilo que aconteceu. A gente viu que ele vai pegar o último e vai atribuir o valor da propriedade. Mas ele diz que somente o último faça qualquer coisa: a duplicação é simplesmente para a Band. O código é muito modificado, e mudando essa propriedade, o valor não deveria ser mudada em última instância. Então a propriedade do nome, de propriedades duplicadas, são um erro de sintaxe no modo estrito.

Então, basicamente, novamente, é um bandido, um bandido no Firefox. Ele, como esquisitices, ele deixava, ele não dava sintaxe quando você estava em modo estrito dessa forma, quem está aqui. Então provavelmente algum blogueiro também do Chrome, que ele não está dando e gerando isso aqui. Você não deveria fazer, utilizar o mesmo nome de propriedade aqui em um único objeto. Beleza?

## Parâmetros com o mesmo nome em funções

Com funções também: argumentos devem ter nomes diferentes. Argumentos de funções também não, não devem ter nome diferente. Então, basicamente, se criar uma função aqui, mas eu colocar aqui a, a e um b, por exemplo, e dar um console.log. Ou melhor, não: retorne a mais b. E dê um console.log aqui no myFunction, passando os parâmetros aqui, um, dois, três, ou mais. Verá que ele vai retornar aqui. Ele vai retornar para 25, porque ele pegou 2 e o 3. Ele ignorou o primeiro a que eu coloquei ele.

Só que sem usar o use strict, ele deveria lançar um eu pra gente, dizendo que eu não posso. Olha só, aí ele lançou aqui no ano na função, ele está falando certinho, mas Timóteo esse tipo no chão não pode ter duplicado. Então não posso ter dois a. Comparando minha função, posso ter a, b e c. Está aí: a minha função vai somar o a com b, que é o 3: 1 e o 2.

Beleza? Então era basicamente isso que eu queria mostrar sobre o use strict pra você hoje, está? Por esse vídeo é só. Então, no próximo vídeo, [a gente] vai ver mais alguns outros assuntos sobre, digamos. Beleza? Então era isso. Até o próximo vídeo.
