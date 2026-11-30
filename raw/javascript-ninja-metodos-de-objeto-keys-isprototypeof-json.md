# JavaScript Ninja: métodos de objeto (Object.keys, isPrototypeOf, JSON) e push e pop

Olá. Voltamos com um curso JavaScript Ninja, já que nós estava, já que nós estávamos falando sobre métodos de objetos. Vamos conversar agora sobre alguns outros métodos que os objetos também têm.

## Object.keys

O primeiro que eu quero mostrar para vocês é o Object.keys, que os objetos que se faz mover a praticá-la. Então, se lembra que a gente tem lá os nossos objetos: três, objetos dois, o bicho e o melhor, que tem as propriedades ali. O Object.keys, ele vai retornar array com as propriedades do objeto. Então, isso aqui, ele vai trazendo array, todas as propriedades do nosso objeto.

Então, isso aqui é bastante interessante. Por exemplo, quando você quer fazer alguma coisa que só um array faz, por exemplo, vou contar a quantidade de propriedades de um, de um objeto. Eu posso utilizar Object.keys obj ponto length, por exemplo, porque ele é um array agora. Então eu consigo utilizar propriedades de array no meu mundo. Object.keys, no caso do objeto, porque ele pega as propriedades do objeto que coloca e coloca no array. Então, array, eu posso, não posso consultar ele, eu posso utilizar ele como array normalmente, está? Então, o Object.keys, ele faz isso pra gente. Beleza.

## isPrototypeOf

Como ele responde isPrototypeOf, que o produtor faz. Ele verifica se aquele objeto, ele é protótipo de algum outro. Então, por exemplo, nós sabemos que temos o objeto, objeto de dois, objetos três, objeto, o objeto e o objeto principal. obj2 é um objeto criado herdado do objeto principal, objeto. 3, uma herança do objeto 2, que era do objeto 1.

Então, se eu verificar que obj.isPrototypeOf o objeto 2, ele é um protótipo do objeto 2, ou seja, o objeto 2 foi herdado do objeto principal, ele vai retornar aqui. Se eu perguntar se ele também é protótipo do objeto 3, se ele vai retornar também, porque, apesar do objeto 3 não foi herdado diretamente do objeto, mas ele foi herdado do objeto 2, que foi herdado do objeto 1. Então, essa herança de protótipos, ele continuou funcionando.

Então, o objeto 3 do objeto quando o protótipo do objeto obj2 é do objeto ponto Prototype do obj. Então, logo, o obj, protótipo do objeto 2 quanto do objeto 3. Você vai testar aqui pelo objeto 2: o objeto 2 é o protótipo do objeto 3? Sim, mas ele é o protótipo do objeto do jogo, do objeto principal, não o objeto que é protótipo do objeto 2 7. O protótipo é sempre o objeto principal.

Então, o obj, que é o objeto principal, ele é o protótipo do objeto 2 e do objeto 3. Da mesma coisa, se eu testar aquele objeto três, protótipos de objeto ou um protótipo de objeto 2, vai retornar como falso, porque nenhum objeto foi criado baseado nele. Agora, se eu criar um objeto 4 e usar o Object.create e dizer que ele vai olhar do objeto 3, aí eu posso usar o objeto 3.isPrototypeOf o objeto 4. Vamos retornar true, ok? Porque eu acabei no objeto 4 herdando as propriedades do objeto 3.

Então, você chamar o objeto 4 x, ele vai lá o 2, que foi a modificação do objeto 2. Que você chama o objeto 4 pontos y, ele vai pegar o 2, que é o y do objeto 1, ok? Fácil de entender essa parte, né? Então, são duas, dois métodos aquele objeto.

## JSON

Além disso, ainda tem gente, ainda tenho outro formato de objetos também, que ele utiliza com a palavra JSON, que pode isso significar um objeto, onde pode parsear objetos, transformando ele numa string. Então, vou mostrar para vocês como é que funciona isso.

Por exemplo, eu tenho o meu objeto obj, e se eu fizer isso: JSON.stringify obj. Ele vai transformar o meu objeto no formato, no padrão JSON. Ele vai criar uma string no formato de isso é o que eu digo. Eu já vi esse tipo de objeto no trecho, ou seja, a notação de objeto JavaScript. Então, basicamente, JSON são mais o que representa um objeto em JavaScript. Algumas propriedades não podem ser baixadas.

Nesse caso, por exemplo, eu tenho esse objeto, que ele chama o objeto, ele vai continuar sendo o objeto normal. Você vai criar um quadro externo que JSON.stringify objeto obj, então ele vai, ele chamou esta terra, vai ser esse cara. Se eu quiser transformar ele eu via ator novamente. Esta, JSON.parse. Até agora ele se transforma novamente no objeto.

Então, o JSON.stringify, ele converte no Ti, e o JSON.parse, ele converte, ele transforma string em um objeto novamente. É mais ou menos isso que ele faz. Mais para frente, a gente vai ver quais são as propriedades que ele quer, quais são os tipos de objetos também que ele não parseia mais facilmente. Com a gente for ver outros tipos de objetos, a gente vai verificar também essas, essas outras situações: quais são os tipos de objetos que ele possui, quais são os tipos de objetos que ele não possui.

Ele pode apreciar ainda objetos do tipo, tipo nu, por exemplo, um objeto todo o país e passar com tudo. Ele vai participar para tudo normal. Eu, mas título, por exemplo, ele parecer Peru bruto para tentar justificar esse cara faz frio, ele vai transformar tudo numa noite. Ok?

Então, basicamente, esse cara, ele vai, ele vai transformar o meu objeto em uma string e depois parsear novamente para o formato de objeto dentro do JavaScript.

Se você quiser saber um pouco mais sobre o JSON, [se] não quiser entender mais como é que funciona, com qual formato, ele tem uma especificação: HTTP 2 pontos barra barra de um ponto olho e sou um ponto fora do baralho. São dois pontos JS. Então, esse endereço aqui, você consegue acessar a documentação do JSON e vai entender tudo o que ele precisa para você queria que tudo o que ele transforma para este vídeo, e o formato que ele utiliza para fazer isso, está? Só para você entender que tem esses 2 métodos ali. Beleza.

## Arrays: índice, push e pop

Bom, era isso que eu tinha para falar com você sobre o objeto. Agora eu quero falar com vocês. Vamos começar a falar um pouco mais agora sobre arrays. A gente já falou bastante sobre array, sim, já falamos, mas ainda tem bastante coisa pra gente ver. Como você sabe, arrays, eles são objetos, e como objetos, eles têm propriedades e métodos, e a gente consegue usar métodos para adicionar itens no array. Como fazer isso, né? Mas os caras só recapitular com vocês quais são as formas da gente adicionar itens [no] array.

Então, por exemplo, eu tenho um array que eu criei em branco, por exemplo. E, se eu quiser adicionar um item no array, como eu faço? Ou posso colocar o índice dele aqui: array 0, 10; array 1, 5; array 2, 8. Se eu chamar array 12 é igual a 12, e olha que eu chamar o array, era o que acontece.

Então, assim, isso aquilo que eu não tinha visto ainda. Quando você atribui direito pelo índice, JavaScript, que ele vai criar para você, array, ele itens em branco, ou itens undefined aqui no ano arrebentar. Você tentar, por exemplo, achar uma hora 11 aqui, ele vai dizer que eu 11 e até falei isso, porque ele não tem valor, não existe. Tal seja, eu consigo criar isso com isso alguns espaços em branco.

E, se eu quiser adicionar itens no final do array, já não sei o número, eu posso usar simplesmente o ponto push, array.push. Então, se você morre aqui, eu não aqui no final do array. Então, isso será algo que eu queria, que eu queria mostrar pra vocês: adicionar itens no array.

Mas, além de adicionar, você também consegue remover itens do final do array. Da mesma forma que você consegue adicionar itens do final com o push, ele aqui, é chamar o array. Da mesma forma que foi adicionado ao 12 13 no final do array, eu posso utilizar o array.pop para remover itens do array. Então você chamou o array. Olha só: pela forma que eu adiciona push, se eu usar o pop, eu vou remover. Então, lembra: push e pop, push coloca no final, pop e remove do final. array.pop. Então ele removeu o dono.

Então, você pode ver, além de ele remover, ele vai retornar o item que ele está removendo. Então, por exemplo, vou criar um array novo, array, um array em branco. array.push, eu vou querer que arroz e o feijão. Agora tem dois itens. Você vai chamar o meu array, mostrei os meus três itens. Que, se você quiser tirar o último item, você quiser salvar uma variável, você consegue estar. Pode criar uma variável last. Por exemplo, então, array.pop, em que ele vai fazer: array vai ser removido do último item, e o last vai receber aquele último item que foi removido. Se você entender que o pop, ele retorna também o valor, e esse valor é aquele, é o item removido do array.

Push, ele retorna array. Estamos na marra, e .length vai ser 2. Você leu array.push, é adicionar outro comigo, a comida aqui, uma lasanha, por exemplo. Já o length vai ser entregue a array.length, vai ser 3.

Então, quem são os métodos de array? Eu queria mostrar para vocês, que são push e pop. Nesse vídeo, a gente vai falar bastante sobre array. Ainda tem bastante coisa positiva sobre o array. Vai ainda mais algumas coisas no próximo vídeo sobre. Beleza, então até lá.
