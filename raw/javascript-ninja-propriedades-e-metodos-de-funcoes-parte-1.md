# Propriedades e métodos de funções, parte 1: length, toString e call

Olá. Voltamos com o curso JavaScript Ninja. Eu sou o Fernando Daciuk, que após a revisão do desafio da semana 21 nós vamos conversar um pouquinho agora sobre funções. Vamos conversar um pouco mais sobre funções e aprender algumas coisas novas.

## A propriedade length

Bom, a gente já conhece a propriedade [name] da função, né? A gente sabe que funções têm uma propriedade name, e essa propriedade name retorna para a gente com o nome da função, como mais. E se a gente não usa nome para uma função? Se a gente usa a função como uma função anônima, essa propriedade name retorna. Ok.

Só que a gente tem também algumas outras propriedades de função que a gente ainda não viu. Por exemplo, a gente tem uma propriedade de função chamada length, que ela faz basicamente o que funciona com o uso da raiz. Só que a diferença é que essa propriedade length, ela conta a quantidade de parâmetros que essa função pode receber. Vamos ver como é que isso funciona na prática.

Eu vou criar uma função aqui, myFunction, e essa função vai receber três parâmetros aqui: a, b e c. Não vou passar nada para ela. Só vou dar um console.log aqui no nome da função: myFunction.length. Então o length vai contar quantos parâmetros a função pode receber. Você vai executar aqui. Olha só: você vê que o valor retornado é de três, porque essa função, ela pode receber três parâmetros. Se eu colocar mais um aqui, ele vai incrementar; aí vai dizer que essa, essa função, ela pode receber até quatro parâmetros.

Isso é interessante: em algum momento você precisará validar o nome de uma função pela quantidade de parâmetros que está sendo passada [para] ela, tá? Aí, então, você consegue utilizar o length para saber quantos parâmetros podem ser passados para essa função. Ok.

## O método toString em funções

Como eu falei também, e todos os objetos JavaScript, eles têm uma propriedade chamada toString, e para cada tipo de objeto o toString funciona de uma forma diferente. A gente vai ver como é que funciona o toString para funções.

Então, por exemplo, quando você tem um array, você tem um array e tem um, dois, três, quatro. Por exemplo, você utilizou o array e utiliza o método toString. O que acontece quando você utiliza o método toString? O array é convertido para string. Todos os itens que são juntados, no caso, são reduzidos, e eles são separados por vírgula.

Certo. A gente viu que quando a gente tem um objeto, por exemplo, um objeto alvejado por obj, a gente tem um objeto e a gente utiliza um método toString, por exemplo, para p1, p2, e quando é utilizado para um objeto, que acontece ali? Que simplesmente converte aquele cara em uma... De alguma forma ele transforma em isso, digo, isso aqui: ele retorna para a gente um colchetes aqui dizendo que ele é um objeto do tipo objeto. Então aquele tipo de método toString, porque ele é aquele objeto que diz o tipo de objeto que ele é. Então é um objeto do tipo o objeto, está? Isso aqui, por enquanto, não é interessante para a gente, ela; a gente vai ver que isso aqui vai ter um uso bem interessante daqui para frente. Por enquanto isso aqui não vai ter uso nenhum, não vai ter uso quase nenhum pra gente, mas a gente vai ver que em breve isso vai ser bem interessante de visualizar.

E como funciona para funções, então, o método toString? Quando eu utilizo, eu chamo aqui o meu iPhone. Sim, vou cantar. Lembrando que quando você invoca uma função, você retorna o valor dela e tenta chamar um método baseado no valor dela. Nesse caso, o que eu estou chamando: a função, usando aqui o mais só o nome dela, ser invocado, para que eu possa ter acesso às propriedades do tipo, o function, do tipo função. Então eu tenho acesso sem invocar: eu tinha acesso às propriedades name, e agora também tem acesso ao método toString.

O que acontece quando o método utiliza o índice, é utilizado em uma função? Olha só: a função é mostrada literalmente para a gente. Ele converte toda a função em uma string. Se eu colocar um retorno para essa função, por exemplo, colocar no interior, isso aqui vai ser trazido para mim também. Então o que acontece: o toString, ele retorna todo o corpo da função, desde o início dela, desde a criação dela, até o corpo dela, em formato de string, inclusive com os parâmetros, de tudo. Então, dessa forma, [a] gente consegue... é assim que funciona o método toString para funções.

## O método call

Só que tem aí também alguns outros métodos interessantes para a função. Um deles é o método call. Para que serve o método call? A tradução de call significa chamar, certo? Então o call, basicamente, o que ele vai fazer: ele vai invocar a função para mim.

Por exemplo, eu tenho a minha função. Se eu chamar aqui, só falamos sobre o que vai acontecer: ele vai mostrar que é minha função, mas falando ok. Sabe que, se eu chamar um, o método call, não passar parâmetro nenhum para ele, o que vai acontecer? Ele vai retornar para mim. Foi a mesma coisa que eu fiz isso, porque eu falei: isso aqui está o que eu chamo a myFunction. É exatamente a mesma coisa que eu utilizar, porque eu invocar a função só com os parênteses é o mesmo que eu chamar o método call. Então por que é que eu vou utilizar um método call, se eu posso chamar direto a função?

E agora que o negócio começa a ficar interessante. Olha só: eu posso dizer que a função que eu estou invocando, eu posso passar um this para essa função. Ou seja, eu posso dizer quem é o this daquela função. Imagine uma função que tem um construtor, né? E a gente sabe que quando a gente usa o new em uma função, quando vai criar um novo, um novo objeto baseado em um construtor, quando este tem uma função que tenho dentro dela... Quando você usa o new, você cria um novo objeto, que é aquele this, e fazem referência a esse novo objeto, certo? Este objeto instanciado. Quando você utiliza o call, você pode dizer quem vai ser o this daquela função. Como assim? Bom, eu vou mostrar aqui agora como funciona isso.

Eu, por exemplo, vou dar um retorno desse ponto. Por exemplo, se eu invocar essa função, ele vai dizer que não existe a propriedade lastName, nem falha. Por quê? Porque o this, na verdade, lembra de quando a gente usou e usa esse tuíte, e a gente simplesmente chama uma função, o this dentro da função, ele é igual ao window, ou ao objeto global. Isso significa que eu não tenho uma propriedade name no meu objeto global, correto?

Agora, se eu fizer isso aqui, por exemplo, eu chamar new myFunction, certo? Ele criou uma função. Ok. Vou chamar aqui var mas nem me igual infantil. Chamei aqui a função, coloquei o mínimo igual, mas em nenhum ponto isso nem me incomoda. Quando eu chamo aqui o mais nem... você chama aqui uma ideia: ele tem uma função, é que foi o mínimo, então ele foi invocado a partir si dessa função aqui, que na verdade agora ela é um construtor, porque eu utilizei new, certo? E eu tenho a propriedade na ideia, agora quero ficar aqui.

Eu posso dar um console.log, por exemplo, no do na Hibiki aqui; ele vai fazer isso que eu ainda não criei. Eu criei ninguém quando eu voltei a função, a não ser que ele queira isso sim invocar a função, mas ele vai dizer que eu preciso invocar funções para chamá-la. Mas se eu invocar que uma Enemy, ele vai dizer que manda em mim não é uma função. Por quê? Porque eu estou utilizando sem o new. Eu não estou usando uma função como uma função. Logo, o que acontece é que o this, na verdade, aqui nesse momento ele não existe ainda; o this nesse momento não existe.

## Passando o this com call

Agora, o que acontece: imagina lá, você tem essa função, myFunction. Você tem essa função, mas você vai buscar lá o this dela. Nem, por exemplo, tem um console.log no principado. Quando você... eu vou criar um objeto aqui. Ele vai ter uma propriedade que vai receber Daciuk, que cria o objeto, lembrar aqui para facilitar a visualização. Ele tem uma propriedade lastName, Daciuk.

Quando eu fizer: chama o myFunction.call e passar o objeto como this para essa função, que vai acontecer? Estou dizendo que agora esse objeto aqui que eu criei aqui embaixo é o this dessa função, está? Então o console.log, e quando ele chama a função, ela chama a função sem nada, só chamando com um call, que é o que vai acontecer? Ele vai dizer que não consegue ler o lastName de undefined, porque o this aqui representa o window; no window eu não tenho essa propriedade.

Agora, quando eu passo aqui o this, eu passo aqui o primeiro parâmetro como um objeto que tem essa propriedade lastName, olha o que acontece a partir de agora. Olha que loucura.

Então o call, ele vai servir para invocar a função, só que eu consigo passar para o parâmetro quem vai ser o this daquela função. Eu posso utilizar aqui dentro o this. Eu posso dizer que esse objeto aqui que eu criei, e depois esse objeto que eu criei que tem uma propriedade lastName, esse objeto vai ser o this da função. Então, quando é chamado this aqui dentro da função, esse this, na verdade, vai referenciar esse objeto. É como se eu chamasse aqui o obj.lastName.

Mas aqui eu posso chamar qualquer objeto. Eu posso criar um outro objeto, dois, porque tenho um lastName, lastName, por exemplo, Silva. Quando eu passar o objeto dois por uma folha de chão, você vê que agora ele vai mudar. Olha só: ele já mostrou Silva por aqui, porque agora this, ele está representando esse segundo objeto, esse objeto 2. Bacana.

Bom, esse é um uso que a gente vai utilizar, é algo que vai utilizar bastante. É importante você entender esse tipo de coisa. A gente vai continuar falando sobre métodos de função; tem mais algumas coisas, vê, legais nos próximos vídeos. Beleza? Um abraço, e até lá.
