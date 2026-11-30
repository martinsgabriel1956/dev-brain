# JavaScript Ninja: criação de objetos

Olá. Voltamos com um curso [de] JavaScript Ninja. Eu sou o Fernando Daciuk, após fazer a revisão da aula do Desafio Semanal, onde a gente vai voltar [a] fala[r] um pouquinho mais sobre objetos.

Você lembra que nas últimas aulas eu falei que a gente ia falar bastante sobre objetos, né? Quando eu falei bastante, você não está entendendo. É bastante mesmo, a gente tem bastante coisa pra ver sobre objetos. O que a gente viu é muito simples, muito básico, e agora vai começar a entrar num ambiente um pouco mais avançado. A falar de objetos, a gente vai entender um pouco melhor como funcionam os objetos em JavaScript.

## Objetos são mutáveis

Então, algumas coisas que você precisa saber inicialmente sobre objetos, que a gente já falou sobre isso bem por cima, mas agora vou explicar mais a fundo esse assunto. Então, os objetos, eles são, eles são mutáveis, eles são manipulados por referência. O que isso significa?

Exemplo: vou criar aqui um objeto, objeto literal, ou criar uma propriedade com um valor prop1, prop2 com um valor prop2, e isso vai chamar o meu objeto aqui. Ele mantém as minhas propriedades prop1 com um valor prop1 e prop2 com um valor prop2.

O que significa dizer que os objetos são mutáveis? Se eu criar um segundo objeto, exemplo, o objeto 2, que vai receber as mesmas propriedades, [prop1 com um valor prop1, prop]2 com um valor prop2. Eu tenho como objeto 2, que tem exatamente as mesmas propriedades, os mesmos valores do objeto 1.

Se eu pegar o meu objeto um ponto que, por exemplo, eu posso mudar o valor dele. Eu posso dizer que vai ser propriedade 1, o valor desse cara. Logo, quando vai chamar o meu objeto, eu pude modificar o valor dele. Continua sendo o mesmo objeto, que tem as propriedades do prop1 e o prop2, mas eu consigo modificar o valor dele, um valor de propriedade desse objeto.

Eu consigo também deletar a propriedade do objeto. A palavra-chave delete, porque eu consigo deletar propriedades do objeto colocando delete para o filme, por exemplo. Ele retornou aqui. Você chama o objeto: eu tenho só a prop2. Ou seja, eu consigo mudar propriedades do objeto, eu consigo deletar, eu consigo adicioná-lo novamente. Então, se eu colocar o objeto, procure dizer que ele vai chamar para o arquivo novamente, quando eu chamar o meu objeto, olha só, eu tenho lá de novo [o prop]2 e o prop1 novamente no meu objeto.

Então isso significa que objetos são mutáveis, se eles podem mudar, diferentes valores literais. Então, por exemplo, se eu tenho uma string, por exemplo, Fernando, eu tenho uma string chamada Fernando. Esse valor, eu não consigo modificar esse valor. Se eu colocar aqui um var name igual Fernando, por exemplo, eu tentar modificar de alguma forma esse, que eu não consigo modificar ele, por exemplo, sem chamar o name que eu vou chamar, porque, como ele é um valor literal, eu não consigo modificá-lo, não tenho como modificar esse valor. Mas o objeto, o objeto, a função, eu não consigo modificar o valor dele. Eu consigo fazer essa modificação de valores, pois se eles são mutáveis. Beleza.

## Manipulados por referência

E eles são manipulados por referência. Que quer dizer manipulados por referência? Isso significa que cada objeto que eu crio é um objeto diferente. Você viu que o meu objeto tem as propriedades do prop2 com um valor prop2 e o prop1 com um valor. Para chamar o meu objeto 2, ele tem exatamente as mesmas propriedades com os mesmos valores. Se você tentar comparar o objeto igual ao objeto 2 e ele vai dizer que é falso, porque, na verdade, são dois objetos diferentes criados na memória.

Então, por isso, os objetos, eles são manipulados por referência. O que significa isso? Que, se eu criar uma variável, por exemplo, o objeto três, objeto copy, colocar aqui objeto copy vai receber um objeto, você chama a objeto copy aqui, ele vai trazer as mesmas propriedades do objeto, certo? E se eu comparar o objeto com o objeto, ele vai retornar. Por quê? Porque, na verdade, o objeto copy, ele não tem uma cópia do objeto, do meu obj aqui, mas ele simplesmente tem uma referência do mesmo objeto.

Inclusive, se eu modificar o objeto copy ponto prop1 máquina, você chamar prop1, ele vai dizer que o valor era para o filme. Se eu mudar esse valor pra propriedade do objeto copy, você chama o objeto copy, e o prop2 é prop2 e o prop1 é propriedade do objeto copy. Só que, se chama o objeto, eu não mexi no objeto, eu mexi só no objeto copy. Se eu chamar o objeto aqui, mandei ele imprimiu os valores dele, ele foi o que aconteceu: eu mudei também o valor de meu objeto velhota. Entendeu? Porque o que acontece é que eu simplesmente passei esse objeto como referência para o meu objeto copy. Então é isso que significa dizer que objetos, eles são manipulados por referência.

Então eles são mutáveis, e eu consigo mudar os valores deles, deletar, eu consigo adicionar valores neles, e eu também consigo manipular os objetos via por referência. Então, cada vez que eu crio um objeto novo, como eu fiz aqui, quando eu criei o objeto um, objeto dois, objetos dois, eles são objetos diferentes, eles são duas coisas completamente diferentes. Mas o objeto e objeto copy, eles são iguais, porque eles são referência para o mesmo objeto. Ok? Fácil de entender essa parte, né?

## Formas de criar objetos

Então, beleza, agora já fala um pouquinho sobre criação de objetos, que funcionam. Como é que funciona a criação de objetos? Então, existem basicamente três formas de criar objetos, que são: por meio de literais, que é esse formato que já aprendeu ou o que vem fazendo desde as primeiras aulas. Quando estiver falando sobre objetos, a gente vem criando objetos no formato e no literal. E você utilizar o objeto que você usar simplesmente o abre e fecha chaves ali. Isso é você criar objetos no formato literal.

Você também tem outras formas de criar objetos, que eu posso criar objetos como construtor, objeto como construtor, utilizando a palavra-chave [new]. A gente viu também, quando viu usual objetos, que você pode criar um objeto que uniu objetos Gone ou Object. Então, new Object aqui, ele é o objeto vazio. Eu criei com um construtor. Ele faz exatamente a mesma coisa de criar um objeto como literal.

Então, é sempre importante, é sempre interessante e mais rápido você usar o literal do que utilizar o construtor. Isso aqui é bom você entender. Você sabe, daqui a pouco vai falar mais um pouco sobre o construtor, mas é interessante você saber que você tira o objeto literal. Ele faz exatamente a mesma coisa que você criar um objeto com o construtor. Está criando o objeto como literal, era sempre mais rápido do que criar com o construtor. Ok, então tem essas duas formas de criar objetos. Como ele interage com um construtor.

## Object.create e Object.prototype

E também tem uma propriedade do objeto, que é o objeto padrão do, objeto interno de JavaScript. A palavra-chave Object, ele é uma função, certo? Ele é uma função do JavaScript, que ele retorna o objeto vazio. Ele tem uma propriedade chamada create, que ele vai também criar um objeto, que eu preciso passar aqui o BIOTA, o objeto, ou outro cliente. Ele cria objetos, que você pode ver que ele está retornando aqui. Ele está entrando num erro, ele vai dizendo que Object prototype may only be an Object [or null]. Então a gente vai ver o que significa isso aqui, porque ele está dando esse erro.

Quando eu tento criar um objeto como, utilizando o método Prototype desci da minha função Object, porque quem dá esse erro, tem que conversar sobre o protótipo. A gente vai precisar falar antes sobre um outro assunto, que é sobre protótipos de objetos.

Então, basicamente, o que você precisa saber agora é que o Object, ele tem uma propriedade chamada prototype. Essa propriedade prototype é, na verdade, o que ela é? Ela é o protótipo do objeto que está sendo criado. Então, basicamente assim: cada objeto que é criado, ele herda do protótipo do próprio objeto. Ficou um pouco confuso entender? Ou vou tentar explicar de novo.

Então, assim, cada vez que você cria um objeto, ele herda do seu próprio protótipo, que você consegue acessar com Object.prototype. Então, basicamente, eu tenho que o objeto que tem as minhas propriedades, se eu chamar aqui Object.prototype, você vê que ele vai retornar um objeto vazio. Que acontece: cada objeto, quando ele é criado, ele retorna, ele, e ele herda do seu próprio protótipo.

E, como no JavaScript nós temos outros tipos de objetos, não tem um objeto Array, por exemplo, quem tiver o que tem o construtor Array. A gente tem um objeto deste objeto e que não viu ainda, a gente vai ver, que é o objeto para criar expressões regulares em JavaScript. O objeto tem que estar, e todos esses caras, eles herdam Object.prototype. Então, basicamente, todo objeto criado em JavaScript. Isso se chama encadeamento de protótipos. Esse, essa herança que acontece dentro do JavaScript, a herança de objetos. A gente vê na prática daqui a pouco como funciona melhor esse tipo de coisa, esse tipo de herança.

Mas, primeiro, é interessante você entender que existe esse Object.prototype, o protótipo do objeto existe, e o que ele é, para que ele seja evitado. A gente vai entender melhor e depois como usar ele, e porque ele existe ali. Mas, por enquanto, interessante você entender que ele existe, para a gente poder entrar ali e voltar a falar sobre o Object.create.

Então, assim, cada objeto dentro do JavaScript que você cria, ele vai herdar de Object.prototype. Os objetos padrão de JavaScript, que ele tem, que o String, deixou o Alex, eles herdam também objetos do tipo único, que não era de nenhum, e o próprio Object.prototype, porque ele é, digamos, o pai, a liderança dos objetos: todos os objetos vão herdar dele.

Então, a gente vai falar um pouco mais sobre isso mais para frente, mas a gente vai continuar falando sobre Object.create, só que no próximo vídeo. Beleza? Já vai lá.
