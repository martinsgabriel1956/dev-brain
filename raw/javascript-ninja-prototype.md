# Prototype: estendendo construtores, instâncias vivas e sobrescrita

Olá, voltamos com o curso JavaScript [Ninja]. Eu sou o Fernando Daciuk, que nós estamos falando sobre métodos e propriedades de funções. A gente vai conversar um pouquinho sobre o protótipo.

## O prototype dos objetos padrão

Bom, a gente viu na aula 12, e se eu não me engano, sobre objetos, que os objetos padrão, os objetos principais de JavaScript, objetos String, Array, Date, o SP não ver, esses objetos, todos eles, eles têm uma propriedade chamada prototype. Essa propriedade prototype é onde tem todos os métodos do nosso objeto principal, que nós vamos herdar sempre que nós criamos um novo objeto.

Então, quando eu crio, por exemplo, um novo objeto, se eu estou aqui no meu... criar um objeto aqui, eu criei um objeto vazio, por exemplo. Eu chamar o obj aqui, ele simplesmente vai dizer que eu tenho um objeto vazio, mas na verdade eu tenho algumas propriedades desse objeto. Por exemplo, toString; eu tenho várias outras propriedades.

Eu posso ter um array, por exemplo, [com] os três itens. O meu array só tem esses três itens, não tem nenhum método, não tem nada, mas eu sei que eu posso dar um lance inicial achei que eu tinha esse método, visuais indisponível, porque esse cara herda do Array.prototype. OK? Que ele apresenta aqui é um array vazio, mas na verdade ele tem propriedades que estão, foram atribuídas a esse cara aqui.

Então o prototype, na verdade, é o protótipo do array, é o protótipo dos nossos métodos, dos nossos construtores. E a partir do protótipo a gente consegue estender o objeto; a partir do protótipo que consegue fazer herança no JavaScript. E como que trabalhem nisso?

## Estendendo um construtor com prototype

Utilizando funções, com basicamente o Object, Array, e não são propriedade, são objetos do JavaScript que já existem. Ele já existe no JavaScript. Quando você vai criar o teu próprio construtor, você cria uma função, por exemplo, function. Você pode passar parâmetros para este construtor. Novamente, construtores começam com a letra maiúscula, que você vai utilizar o this, ele, dentro do seu construtor. Então eu vou utilizar aqui o this.fulano, que vai receber o name passado por parâmetro, um espacinho, e está.

Quando eu der um console.log nesse cara aqui, eu vou criar um novo objeto aqui, chamado fernando, que vai MyFunction. Tudo o que eu mais vou passar [de] parâmetros daqui vai ser Fernando IBM. Vai ser fácil.

Agora, no objeto fernando, eu tenho essa propriedade fullName, certo? Fernando Couto. Por que é que ele vai mostrar o meu nome completo? Porque this representa o novo objeto instanciado, porque eu utilizei new. Ele criou o novo objeto, instalações ficaram aqui, está?

Você que eu poderia fazer simplesmente dessa forma, que poderia simplesmente criar a função ali sem parâmetro nenhum, certo? Poderia criar como se fosse um parâmetro, algo que poderia chamar MyFunction.prototype outro nem, que iria receber uma function. Eu posso passar aqui. Aqui eu preciso passar para frente. Então name, this.name vai receber name, eu disse. Por outro lado, ele vai recebê-la, nem.

Agora que eu faço: eu utilizo o MyFunction, estou aqui porque eu vou estender essa minha função. Eu tinha duas propriedades nela, que name, lastName. Eu vou estender uma propriedade chamada, um método, uma propriedade ou um método chamado fullName. Esse método fullName, na verdade, ele vai retornar o this.name, um espaço, mas o ponto que levo.

Então você pode ver aqui o mais falado show aqui: ele está fora dessa função principal. Ele está fora da função principal. Nessa função principal, que é minha função construtora, eu estou usando this ponto da emissão passando na. Ou seja, significa que o objeto que instanciar, ele vai ter uma propriedade chamada name, uma propriedade chamada lastName, mas ele não vai ter uma propriedade chamada fullName. A propriedade name vai retornar Fernando, o lastName vai retornar. Mas eu não tenho uma propriedade, nem a propriedade; o fullName estou criando aqui.

Logo depois, usando o MyFunction, eu volto, prototype fullName, estou dizendo que isso aqui é um método, porque quando eu invocar esse método, ele vai retornar o this.name, ou seja, o objeto que foi instanciado, para indicar aqui um espaço, e o this por outro lado.

Então como é que só funciona? Quando instancia o novo objeto aqui, instancia uma fonte, não passa como parâmetro nem no nem me que ele pedia, que é Fernando. E quando eu chamei aqui fernando.fullName, é esse método aqui. Olha só o que vai acontecer: ele vai retornar para mim aqueles caras. Então você olha: o this aqui, ele representa o mesmo this que está sendo instanciado, porque eu estou utilizando o protótipo aqui.

Eu poderia utilizar simplesmente dessa forma? Poderia, sem problema nenhum, que iria funcionar? Olha só: que ele disse que Fernando não é uma função. Porque no fundo ele não é uma função, porque eu não estou estendendo esse objeto, ou simplesmente criei um novo objeto. Ele criou aqui e eu estou colocando mais uma propriedade de fundo. Então eu estou me dizendo que o fullName está sendo uma propriedade dessa função. Aqui foi chamado de maio falei.

Olha só: só vai tirar o hino, não vou chamar só meia fantoche, não sei, vou tocar para você também da idade. Só MyFunction, chamar um ponto fullName. Olha só: ele vai dizer que é seu ponto fullName, é o método existente. Eu posso invocar aqui; claro que vai dar um erro, porque eu name, lastName não existem. Então eu lhe trouxe aqui quando é feliz, porque o retorno dele na MLS não existem. Ele trouxe para a gente aqui.

Então o que acontece quando eu utilizo o prototype: eu estou estendendo essa, a função principal aqui, está utilizando esse método. Nem quando eu estou que o meu bisneto fernando, eu tive acesso a essa, esse método fullName, e o fullName eu consigo acessar. Beleza? Se instancia, do que eu chamo ele é somente como uma função normal, ele vai dizer que não tem propriedade nem minha família, não tem propriedade lastName, porque this aqui estou feliz, porque eu não utilizei o new nesse caso aqui. Quando eu utilizo o new, consigo instanciar o meu objeto. Então basicamente acontece: o prototype, ele vai ser o cara que vai ser usado para estender os nossos objetos.

## O prototype mantém o construtor vivo

Uma outra coisa legal é o seguinte. Por exemplo, é possível que eu criei aqui, instancia em minha palavra fernando, é que eu criei minha propriedade fullName. Depois da morte eu posso tirar a propriedade depois de instanciar o meu objeto. Eu, por exemplo, um ponto prototype ponto é igual a 30, por exemplo. Eu estou, assim, em primeiro, criei uma instância do meu objeto; com o prototype, ele mantém esse objeto vivo, esse construtor vivo. Então, por exemplo, sempre que ele adiciona uma propriedade, ainda que eu já tenha objetos instanciados desse cara, se eu adicionar mais coisas no prototype, eu consigo ter acesso a esses caras. Vão ver se eu consigo acessar o Web.

Olha só: que mostrou 30 para mim. É adicionado no prototype depois de ter lançado o meu método. Se eu simplesmente esconder, porque ele vai dizer que o Haiti definitivo está, mas aqui instanciando ele, depois de instanciar, passando o protótipo, você vê que eu consigo da mesma forma acessar esse cara por aqui. O prototype típico, ele te dá essa liberdade.

Isso vai ser bacana quando tiver escrevendo bibliotecas. Quando eu estiver escrevendo as nossas próprias bibliotecas, e a gente quiser deixar para que outras pessoas possam também estender nossa biblioteca, que elas possam adicionar funcionalidades a mais, tal, isso é bem legal. Você cria, se, todas as funcionalidades padrão da tua livre biblioteca, e você deixa também, está, disponível para ser estendida utilizando o prototype. E quando alguém utilizar o prototype, ele vai estendê-la, vai conseguir colocar novas funcionalidades na biblioteca. Então vai ser um uso legal do prototype que eu queria mostrar para vocês. A gente vai ver mais para frente mais coisas sobre o prototype. Por enquanto era só uma base que eu queria passar para vocês, era só uma ideia inicial que eu queria mostrar para vocês, só para vocês entender como funciona essa questão do prototype.

## Sobrescrita e a ordem de leitura

Uma outra coisa legal aqui também é que para tanta gente ele pode ser sobrescrito. Então, por exemplo, que estou escrevendo é como 30, eu estou referenciando aqui. O que acontece? Por exemplo, se eu fizer isso aqui e passar 25, sim, acho que vai funcionar. Olha só: eu criei o prototype com 30, e criei uma instância do objeto, e aqui eu estou tentando sobrescrever o prototype. Será que vai apareceu mais aqui? Será que aqui vai retornar 20 ou vai retornar 30? Ler, e olha só: ele retorna vídeos, porque ele retorna 20, porque eu consigo sobrescrever a ação padrão.

Então, por exemplo, você tem uma biblioteca que você tem um método padrão chamado id. Você tem uma propriedade, no caso, padrão, chamada id, que foi incluída no prototype. Você consegue isso, sobrescrever esse cara, e com isso você consegue ter acesso a esse cara sobrescrito, ou novo método.

Agora, por exemplo, um detalhe bem interessante: se eu colocar aqui dispondo de até 30, você vê que eu não estou colocando no protótipo; eu estou declarando ele aqui direto dentro do objeto, dizendo que o objeto instanciado tem a propriedade, que eu não estou colocando no protótipo. Se eu tento modificar ele aqui, olha só: eu tenho uma propriedade, e agora estou colocando no protótipo aí também, com um valor diferente. Qual será que vai ser válido, por 20 ou 30? Bom, ver agora. E olha só, atualizando aqui: o valor que eu tenho, 30, apliquei 30, porque propriedades de objeto, ela se sobrepõem, ou elas são lidas antes das propriedades do protótipo.

Como é que eu já vi esse cliente faz essa leitura: ele verifica, se eu chamei aqui fora do ponto aí, ele verifica se existe no objeto uma propriedade aí. Se essa propriedade não existe, ele verifica se no protótipo do objeto se essa propriedade existe. No caso aqui, a propriedade existe do protótipo, então ele vai mostrar. Mas existe também essa propriedade aqui dentro do objeto. Se eu removê-lo daqui, ele vai mostrar o expediente. Olha só, porque ele não existe dentro do objeto. O protótipo, então, foi lido depois. Mas se eu colocá-lo, this ponto aqui, há 30, ou 34, por exemplo, que seja, quando eu invocar a minha função aqui e ali, que é o que vai acontecer, ele vai dizer que o valor é de 34.

Então isso que é interessante. Por exemplo, quando você estiver fazendo foto ali Bin Laden a biblioteca, você consegue utilizar valores padrão sem deixar que o usuário esse querendo aqueles valores para outros métodos, né? E o que ele quiser sobrescrever vai ter que estar fora de você, aquilo que você colocou. Então, por exemplo, você pode dar um murro e pronto, álibi, você pode colocar uma versão para alívio, por exemplo. Agora esse é um ponto zero ponto zero. E aqui você chama o fernando, o ponto baixo. E se alguém tentar mudar essa versão pelo prototype, está dizendo que são 20. Na verdade, ele vai mostrar a versão um ponto do zero ponto zero, porque ela vai ser uma toalha de mesa, porque uma vez que você não consegue entender, estender. Esse [é] um uso legal do prototype. Essa é uma das formas legais de quando você deve utilizar o prototype, quando você deve utilizar de fato uma propriedade dentro do construtor do objeto.

E o protótipo vai ser importante pra gente ver uma coisa legal na proximal, no próximo vídeo, que vai ser array-like com uma raiz. Como é que vai utilizar array-like com uma raiz? Bom, o que é isso a gente vai ver no próximo vídeo. Beleza? Um abraço, e até lá.
