# Percorrer o DOM, métodos, parte 1: appendChild, insertBefore, cloneNode e hasChildNodes

Olá. Voltamos com o curso JavaScript Ninja. Eu sou o Fernando Daciuk, que nós já estamos vendo alguns métodos da API do DOM. O método que [a] gente vai aprender agora, então, o método appendChild.

## appendChild

Esse método appendChild, de que ele... adiciona um filho em algum elemento. Então ele pega o elemento.appendChild. Append significa você pegar um elemento e colocar dentro dele, no final daquele elemento. Você vai passar por parâmetro quem é o child que você vai adicionar no elemento.

Bom, isso na prática, como funciona? Imagine que eu tenho lá... eu tenho o meu main aqui. Vou usar como main principal. Digamos que eu vou adicionar, por exemplo, o meu header aqui. Eu vou pegar o header e eu vou colocar ele dentro do meu main-content. Então eu vou fazer um appendChild. Eu tenho o meu main-content, vou pegar o main e vou jogar dentro dele.

Quando você utiliza o appendChild com elemento já existente, [o] que acontece? Aquele elemento que já existe, ele é removido do lugar onde ele está colocado, e feito o append dele no lugar onde você manda ele. Ele está inserido.

Então, por exemplo, como a gente faz para pegar esses caras aqui? Vamos primeiro pegar o header aqui: var header = document.querySelector, pegar o header. Vou pegar também o main-content. querySelector, data-js, main-content, certo? Então eu tenho o main-content. Eu me engana, que eu vou fazer: eu vou fazer com que eu... main-content.appendChild, e vou passar aqui o header. O que é que vai acontecer? O meu main-content vai ser, bem dentro dele, no final dele, o header. Ele vai simplesmente mover o meu header para o final.

Vou ver como é que ele... daqui, tirando o console.log, porque não precisa mostrar. Como está o nosso código? Olha só como é que eu tenho a minha... que o meu section. E olha só o meu header, e olha onde ele foi parar. Ele está aqui. Lembra que eu estava aqui em cima? Por que a gente fez isso?

Olha só, vou comentar esse código para voltar como estava, para você poder visualizar. Só tenho aqui o meu header, o resto é o section e o footer, dentro do main. Sei que estou fazendo aqui: e estou dizendo que eu vou fazer um appendChild no meu main-content e jogar o header aqui para dentro, e ele vai parar depois do último texto 2. Se a gente comentar essa linha e atualizar, o que acontece? Ele pega o meu header... cadê o header? Que isso, até agora: o section, o meu footer. O header está aqui dentro de main-content, no final dele. Então, se você pega o elemento já existente, ele simplesmente faz isso aqui: ele move. Da mesma forma você pode mover manualmente assim. Você consegue também arrastar, soltar aqui. Você consegue... basicamente isso aqui que faz: ele move de um lugar para o outro quando você utiliza um elemento já existente. Aí, se eu for utilizar o elemento que não existe, bom, a gente vai ver depois.

## insertBefore

Além do appendChild, a gente tem também um método chamado insertBefore. O que faz o insertBefore? Bom, pelo nome já dá para descobrir: ele vai inserir antes. Então você vai usar o elemento.insertBefore e passar o elemento que você quer inserir antes, mas antes de quem está? Então esse insertBefore recebe dois parâmetros. O primeiro é o node que vai ser inserido, e o segundo parâmetro é antes de quem ele vai ser inserido.

Então, basicamente, quem vai fazer? Vamos mudar aqui agora e fazer aqui, ao invés do nosso header, que agora ele está sendo inserido aqui. Ele está sendo removido da div, sendo inserido dentro da div main-content. Como fazer isso inserido no início, também, como, digo, antes do texto aqui? Como é que faz isso?

Bom, primeiramente, precisa pegar o texto aqui. Eu vou criar o text, e ele está dentro da minha main-content, firstChild. Que eu quero pegar o nó de texto, certo? Aí que eu vou fazer: eu vou usar main-content.insertBefore, o meu header mesmo, que vai ser inserido. Ele vai inserir, e o segundo, que vai ser inserido antes do text. A gente não faz text. Então eu quero que insira o header, isso dentro do meu main-content.

Vou ver se aqui funciona. Quando a gente atualiza a tela, o que acontece? Até aqui, até que main, eu tenho aqui a section. Header não está aqui. Sobre a section, o primeiro elemento que tenho aqui é o header. Então o nosso código funcionou da forma como esperávamos. Quando acontece? Você pego o elemento que você quer colocar alguma coisa dentro dele. Uso o insertBefore, que vai inserir antes de alguma tag, até que você vai usar para inserir. Então o header, eu quero inserir dentro do main-content, onde eu quero que ele apareça antes, como firstChild, esse text. Então ele vai ser o primeiro item ali dentro do teu main-content. Beleza? Fácil, né?

## cloneNode

Outro método que a gente tem é o método cloneNode, o edital, que começa... que o cloneNode faz? Bom humor: ele é bastante intuitivo: ele vai clonar um nó que a gente já tem. Então, como funciona o cloneNode? Por exemplo, eu tenho lá o meu método firstChild text, e eu vou... eu vou colocar aqui o meu header. Como faço para clonar o meu header? Simplesmente pegue o header.cloneNode, e que eu vou passar true ou false. Por que esse parâmetro, ou false, de parâmetro booleano, que você passa aqui, ele passa para perguntar para você se você quer também copiar... se você quer copiar o conteúdo desse conteúdo. Então eu vou passar true, que eu quero copiar o conteúdo dele. Quero pegar o inteiro, quero fazer uma cópia dele completa.

E agora [o] que é vai fazer? Vou já mostrar no console. Selecionando os documentos: document.querySelectorAll, o header, que vai ver quantos existem na tela. Por enquanto, o que existe são... não, vou comentar aqui a linha do cloneNode... está no console. Então, óbvio que por aqui ele vai retornar somente um elemento. Então você só tem um elemento, que tem que usar o querySelectorAll para selecionar todos. Aí ele vai trazer o array-like para mim, que vai ter a propriedade length. Ok, então tenho, tem um header.

Se eu comentar aqui, fizer um clone do meu header, agora ele vai ver quanto a gente tem aqui. Continuo achando que a gente não inseriu esse cara no nosso... no nosso DOM. Agora o que eu vou fazer? Eu vou pegar esse segundo, o header: criar variável aqui, cloneHeader, que [é] o cloneNode. Me diga o que eu vou fazer: eu vai pressionar ele no meu main. Como vou procurar? Que main-content.appendChild, cloneHeader. O que eu vou fazer? Criei um cloneNode, do main, ele tem um header aqui, criei um clone, e agora está inserindo ele dentro do meu main-content. Isso aqui funciona? Se você quer, funcionar como header, vai ser inserido dentro do meu main-content, no final dele. E isso aqui deve retornar 2 pra gente.

Como isso funciona? E só retornou 2: o da página daqui, título da página, e título da página. Ou seja, ele foi clonado, e foi clonado com todo o conteúdo dele, porque ele tem aqui um header. Tá vendo que agora ele não removeu o header daqui, mas ele simplesmente adicionou um outro meio, médio, porque ele fez um clone dele. Eu fiz um clone do meu header principal. Então não removeu o meu header, o primeiro deles. Simplesmente clonou, criou um novo header.

Que se passar, por exemplo, false aqui, então ele não deve clonar... ele não deve clonar o conteúdo do meu header. Então você não consegue visualizar aqui. Chamando no console, e eu vejo que tem dois, ou seja, ele conseguiu clonar, só que o header vem vazio. Ele traz a casca, ele é até então. Dificilmente você vai precisar disso, trazer só a casca. Até que mais... se você precisar, você já sabe: só passar false. Se você passar com true, ele clona inteiro, com todo o conteúdo daquele nó presente. Beleza?

## hasChildNodes

Bom, um outro método é o hasChildNodes. O que ele quer que o hasChildNodes faz? O hasChildNodes, ele vai verificar se aquele meu... aquele elemento, ele tem algum... algum filho. Então, por exemplo, vou remover o firstChild text. Eu vou verificar aqui, console. Eu vou criar um deputado, porque vai pegar uma... firstElementChild, elemento. Então quero pegar aqui o primeiro filho do header, que é [o h1], certo? Eu quero verificar se ele tem filhos. Bom, ele tem um texto aqui. Vamos ver porque ele vai retornar para a gente. Ele é aqui, por exemplo: h1.hasChildNodes. Certo, ponto... é um método, então uma função, precisa dos parênteses.

Se eu atualizar aqui, só no console, ele vai dizer que ele tem: hasChildNodes, true. Por quê? Porque tem texto dentro dele. [Se] você vai remover o texto de dentro dele, então ele vai retornar para [a] gente false, porque ele vai dizer que não tem nenhum node dentro desse cara. Mas ele tem um nó de texto. Então esse tipo de... hasChildNodes vai verificar se ele tem nós de texto ou não. Beleza?

Bom, por esse vídeo, nosso tempo já acabou. No próximo, nós vamos continuar vendo mais coisas. Beleza? Eu falei que essa semana tem bastante... tem bastante conteúdo. Aproveite, que tem mais ainda. Beleza? Um abraço, até o próximo vídeo.
