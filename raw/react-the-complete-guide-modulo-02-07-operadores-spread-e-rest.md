# Usando os operadores spread e rest

Aprendemos muito sobre classes e arrow functions. Vamos agora voltar nossa atenção para novos operadores que poderemos usar no futuro do JavaScript, e que já podemos usar hoje no nosso projeto React: os operadores spread e rest. Na verdade, é só um operador: três pontos. Sim, isso pode parecer estranho, mas o operador é só três pontos. Agora, se o chamamos de spread ou rest depende de onde o usamos.

## Spread

O operador spread é usado para separar elementos de array ou propriedades de objeto. Então espalhamos um array ou objeto. Por exemplo, se temos um array antigo e queremos adicionar todos os elementos daquele array antigo a um array novo e, além disso, adicionar um elemento 1 e um 2, esta primeira sintaxe seria a que usamos: três pontos na frente do array antigo vão simplesmente puxar todos os elementos e adicioná-los ao array novo, que criamos com colchetes. E claro, então podemos adicionar mais elementos a ele, já que só usamos a sintaxe normal com os colchetes para criar um array.

O mesmo para o objeto: criamos um objeto novo com chaves, com a nova prop, mas então também temos ponto ponto ponto objeto antigo, para puxar todas as propriedades do objeto antigo e seus valores e adicioná-los como pares chave-valor ao objeto novo. Como observação: se o objeto antigo também tivesse uma propriedade newProp, ela seria sobrescrita pela nossa newProp 5 aqui. Então nossa própria propriedade tem precedência. Esse é o operador spread.

## Rest

Agora, o operador rest é o mesmo operador, mas usado de outro jeito: aqui ele é usado para juntar uma lista de argumentos de função num array. E isso nos mostra onde o usamos: usamos numa lista de argumentos de função. Aqui está um exemplo: sortArgs recebe uma quantidade ilimitada de argumentos, então um argumento, dois, três ou o que for. Com ponto ponto ponto, só escrevemos um argumento, args, mas podemos na verdade receber mais de um, e todos eles vão ser juntados num array. Então podemos aplicar métodos de array à nossa lista de argumentos, ou fazer o que quisermos com nossos argumentos convenientemente guardados.

## Spread na prática, no JSBin

Vamos dar uma olhada nos dois sendo usados assim no jsbin, então. Então vamos começar com o operador spread. Vou criar um array de numbers, então um, dois, três, adicione quantos quiser. Agora quero criar um array novo, newNumbers e, como você viu, o spread agora é simplesmente usado adicionando três pontos, então o array antigo numbers e então, potencialmente, você não tem que fazer isso, novos números, como 4, e de novo, isso é opcional. Com isso, se eu agora der console.log de newNumbers aqui e apertar run, recebemos um, dois, três, quatro: o array antigo com todos os seus elementos e o elemento novo.

E na verdade não adicionamos o array antigo. Se fizéssemos isso sem os pontos, ele seria incluído como um elemento só dentro do array novo. Ele realmente puxou os elementos antigos, como você pode ver claramente. Então esse é o operador spread, e você vai me ver usá-lo ao longo deste curso algumas vezes, tanto em arrays quanto em objetos, para, por exemplo, copiar arrays convenientemente ou adicionar propriedades a um objeto enquanto copia com segurança aquele objeto antigo. De novo, obviamente também vou sempre mencionar por que estou usando esse operador quando o fizer no curso. Só esteja ciente de que ele existe.

Vamos agora ver o mesmo para objetos. Vou criar um objeto person aqui, onde tenho um name, digamos Max, e agora vou ter um objeto newPerson, que é um objeto JavaScript, um novo, onde eu antes de tudo uso o operador spread em person para copiar todos os pares propriedade-valor do objeto antigo e, potencialmente, e isso é sempre opcional, adiciono uma propriedade nova. E agora, se eu der console.log de newPerson... você pode ignorar este erro, que é lançado pelo jsbin; a sintaxe vai ser suportada no nosso projeto do curso. Se fizermos isso, você vê que é impresso um objeto aqui, com name Max e age 28. Então ele está pegando a person antiga e distribuindo-a na person nova; esse é o operador spread.

## Rest na prática, no JSBin

Agora, o operador rest, que é usado com menos frequência, porém, é usado numa função, e você poderia, claro, também usar uma arrow function do ES6. Então ali poderíamos ter uma função filter, o nome que você quiser dar, e recebemos alguns args. E você não tem que usar args aqui, você também pode chamar isto de a ou do que quiser, mas tem que usar os três pontos na frente.

Então ali você pode simplesmente retornar. Poderíamos usar a sintaxe inline aqui para escrever tudo numa linha, sem a palavra-chave return; aqui vou usar return. Você poderia retornar args e então, digamos, chamamos o método filter embutido, que está disponível em arrays. E tenha em mente que os pontos aqui são usados como operador rest, e isso junta os argumentos num array, então podemos usar métodos de array como filter. Filter vai executar uma função em cada elemento do array passado. Então aqui receberíamos nosso elemento e então poderíamos usar a arrow function inline para simplesmente dizer retorne true ou false, que é o que filter espera, se o elemento é igual a 1.

Agora, isso pode ser muita sintaxe que você não conhece. Três sinais de igual verificam igualdade de tipo e de valor, então el também tem que ser um número. E isto é só uma arrow function que passamos para o método filter embutido. Então isto não tem nada a ver com rest ou spread. Temos isso; poderíamos chamar filter e, vamos dar console.log para ver algo, console.log de filter, então nossa função filter aqui, com, digamos, 1, 2, 3. E na verdade devemos registrar só 1 aqui, como array, porém, porque filtramos este array, que é criado com o operador rest, com os três pontos aqui.

Então isso é rest e spread; de novo, spread é o uso dos três pontos que você vai ver com mais frequência neste curso.
