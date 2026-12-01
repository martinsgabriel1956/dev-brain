# JS no browser, parte 2: prompt, confirm, alert e o DOM

Olá. Voltamos com o curso JavaScript Ninja, falando daquilo que nós estamos falando, sobre alguns métodos de window.

## O prompt

Bom, a gente falou sobre o método prompt. Então você viu que o prompt, quando você responde a pergunta, quando você responde essa pergunta, essa pergunta, ela... Ele vai cair, ele vai, digamos, retornar true, ele vai retornar a resposta que você colocou no prompt. Se você não responder, vai retornar em breve, o que vai cair no else aquilo prometia um console.log "não respondeu".

O prompt, basicamente, ele vai fazer essa pergunta aqui. Por exemplo, eu posso colocar: "qual seu nome?". E como faço para pegar o nome do usuário? Eu posso simplesmente criar uma variável chamada name, que vai receber o que eu prompt, passa a ser surpreendente e Finney. Ou seja, seu nome foi true, ou será preenchido? Que, se ele for preenchido, ele vai com o valor do nome. Eu vou dar um console.log dizendo que o nome nem está. E se ele não responder, ele vai dizer "não respondeu". Vou colocar aqui "olá".

Então, basicamente, como fiz aqui: eu prometi uma variável e estou perguntando o nome. Ele tem valor? Tem algum valor? Ele é um valor truthy. Se ele tiver valor, ele vai cair no console.log. Se ele não tiver valor, ele cai no else e vai dizer que não respondeu o nome.

Como isso funciona? Bem: "qual o seu nome?". Meu nome é Fernando. "Olá, Fernando." Se eu não responder, me coloquei, clicar em cancelar sem responder, ele vai dizer que "não respondeu". Então, basicamente, o prompt funciona assim.

## O confirm

Outro método que a gente tem é um método confirm. O método confirm, o método de confirmação mesmo. É um cara que vai confirmar, digamos, por exemplo, você que você quer fazer uma deleção, você vai excluir o registro. Você vai criar uma variável dele: confirm, "você deseja realmente excluir?", certo.

Se o dela tiver valor, console.log "excluído com sucesso". E quem tiver o valor de dar o sinal, a gente vai colocar aqui no log "a sessão cancelada".

Carregando aqui: "Deseja realmente excluir?". Pode ver que ele não pergunta, não tem nenhuma caixa de entrada aqui. Só uma pergunta para você cancelar o quê. Se eu quiser cancelar, ele vai dizer "cancelada". Se eu der OK, ele vai dizer "isso com sucesso", vai detonar tudo.

Então, basicamente, confirm, ele vai retornar boolean pra gente: true, ele. Se eu quiser cancelar: falso. Caso contrário, você vai cancelar aqui: o valor é falso, está cancelada. Ou seja, ele clicou em cancelar. Se ele clicar em OK, então o valor aqui vai ser outro.

Beleza? Essa caixinha, ela pode ser diferente para cada browser. No Chrome e vai ficar de um jeito, no Firefox vai ser de outro jeito. Essa caixinha de confirmação, essa caixinha de alert, a caixinha de prompt. Então, basicamente, são essas três caixinhas que [a] gente pode usar para interagir com o usuário, ou para confirmar alguma informação, uma deleção, ou qualquer outro tipo de coisa que você precisa que o usuário diga sim ou não, está? O prompt quer para o usuário colocar uma entrada de dados, e o alert quer simplesmente pra mostrar uma mensagem, e só com o botão OK. Beleza?

## O document e o DOM

Bom. Além desses, desses métodos de window... Window, ele representa então a janela do browser em si. A gente tem também a propriedade de documentos e objetos também. Tal documento é o documento que vai representar o documento, que é o nosso documento, o nosso documento e o nosso HTML.

Então, tenho aqui o index.html. Tem aqui o DOCTYPE, está aí. Eu tenho aqui a tag HTML, que é a tag principal de um documento HTML. Eu tenho a tag head, e tenho a tag title dentro do head. Tenho uma meta, e mantenho dentro do body, eu tenho uma, o script. Então isso aqui é a nossa árvore. Documento representada. O nome da sala é chamado DOM, ou Document Object Model.

Então aqui eu peguei uma imagem com um exemplo de como o JavaScript vai montar a estrutura do DOM pra gente, que quer o DOM, ou então este objeto que é criado quando [a] gente tem uma estrutura HTML ou XML. Um exemplo daquela nossa estrutura HTML, ou esse exemplo aqui. Por exemplo, o Document é o nosso documento principal, ou todo o nosso arquivo. Aí dentro de documentos que contenham documento, então é o nosso index.html, que é o nosso documento, está representado pelo documento aqui.

O documento, eu tenho o root element, HTML, que é o elemento raiz desse cara. Dentro do HTML... Imagine isso aqui como uma árvore genealógica, está? Lá como seus avós, seus pais, lá. É mais ou menos como é usada [a] estrutura pra JavaScript montar o DOM, que ele faz. Ele pega todos os elementos aqui e pendura no documento, no documento.

Então, vou... eu tenho aqui o documento, que é o objeto. Eu tenho em mente que o HTML, que é o elemento principal. Dentro do HTML, eu tenho o head e o body. Tem esses dois elementos só dentro do HTML. Aí, dentro do head, eu tenho um elemento que tem lá o meu título. No caso, aqui eu tenho o JS, e tenho também uma meta charset UTF-8 aqui, que não está aqui, mas aqui está representando pelo elemento, tá? Então eu aqui pode ter muitas outras, outras tags aqui. É só uma representação básica. Vale o que eu tenho: eu posso ter um elemento aqui como texto "My link". Então o texto "My link", que também venceu o nós. É o elemento H, que é um título, com texto "My header".

Que acontece: cada um desses caras aqui, cada um desses elementos, desses textos aqui, se chama nó. Ele vai ser um nó do nosso documento inteiro. Então ele é um nó que está amarrado à nossa árvore, tudo bem? Quando o JavaScript, ele foi, quando o browser, no caso, ele fez a leitura do teu documento HTML, ele monta para a gente, saber que ele monta pra gente essa estrutura. E a partir dessa estrutura a gente vai conseguir ter acesso aos elementos dentro do DOM.

Então, quando você ouviu o termo DOM, ele está representando nada mais do que o teu documento. Nada mais do que um documento apresentado em formato de objeto, e não no formato de string, no formato de texto HTML, ele. Mas ele está no formato de objeto JavaScript. E a gente vai ver que, a partir do window.document, ou document, ou somente documento, sem o window, a gente consegue ter acesso a esses caras aqui. Eu vou mostrar pra vocês agora como funciona isso.

## getElementById

Bom, aqui no body, então, eu vou criar o material, certo, que ela vai ter o texto "Tex". Eu vou colocar um id, de iniciar ele vai ser my-link, beleza? Então coloquei um id no a. Eu tenho um texto desse cara aqui dentro. To me abordou e disse que eu tenho um HTML. Eu tenho o head e tenho o body. Dentro do body eu tenho a, e tenho script. Dentro do head tenho meta e tenho title. Como que eu faço pra interagir com esses elementos?

O browser tem uma chamada do que essa gente acabou de ver, né, que converte essa árvore do documento aqui em objeto JavaScript. E a gente consegue ter acesso a esses caras dessa forma. Pra diminuir a quantidade de chamadas ao documento, a gente pode chamar, que eu posso chamar de doc aqui dentro.

O document vai mostrar para a gente algumas coisas boas. Aqui eu posso utilizar, por exemplo, quando eu quero selecionar um elemento a partir do id dele. O document, ele tem um método chamado [getElement]ById. Ela vai, aí está. Isso significa que eu vou obter o elemento, que vou pegar esse elemento. Eu vou selecionar ele através de um elemento que eu quero selecionar. Bola era selecionar o app que tem o id my-link, certo? Então eu vou passar esse my-link como uma propriedade aqui dentro. Dá como parâmetro aqui do método getElementById. Isso aqui deveria então olhar pra gente esse elemento aqui. Está uma pessoa que funciona trazendo aqui no browser. O que acontece? Tem aqui o Wal-Mart. E olha só o que ele trouxe para mim: ele trouxe o elemento mais técnico aqui, que na verdade é um objeto do JavaScript.

Você pode ver que essa é uma das formas de selecionar objetos. A gente pode selecionar pela, pela...

## getElementsByClassName e HTMLCollection

E se eu quiser pegar mais elementos? Por exemplo, digamos que eu tenha mais de um lado. Você sabe que... você sabe HTML. Você sabe que a gente não pode ter o mesmo [id] pra vários elementos, mas a gente pode ter uma classe. A gente pode ter a mesma classe para vários elementos. Então eu tenho aqui quatro elementos usado com class my-link.

Como faço para obter um elemento através da classe? Eu posso pegar parte do getElementsByClassName. Então eu vou pegar o elemento a partir da classe dele. Isso vai me gerar um array, tecnicamente falando. Ele não é um array, ele é uma HTMLCollection. Ele vai explicar o que é isso. Mas ele é como se fosse um array com os quatro acho que eu adicionem no meu nome, no meu documento.

Então, quando eu preciso pegar elementos a partir de uma classe, eu posso utilizar o getElementsByClassName, beleza? Isso aqui vai fazer eu obter os elementos a partir da classe. E o getElementById, element sem o s, porque eu só consigo pegar um, certo? Significa que o id só pode ter um na tela. Então, primeiro que ele achar, aquele que ele vai pegar.

Porque quem precisa pegar esses caras pra manipular eles, pra gente mudar classe, pra gente trocar texto... Então ele pode fazer várias coisas com eles. Primeiro é difícil entender como a gente consegue selecionar esses elementos, para depois ver o que fazer com eles. Então eles conseguem selecionar elementos a partir daí. A gente consegue selecionar elementos a partir da classe.

## getElementsByTagName

A gente consegue selecionar elementos também a partir da tag, que é o document.getElementsByTagName. Eu vou selecionar todos os estados, e aqui ele vai trazer para mim aquela mesma HTMLCollection, porque eu tenho todos os dados.

Se eu trocasse aqui, por exemplo, digamos que esse último cara vai ser um parágrafo que tem também aqueles my-link, que tem a mesma classe. Aí até ele trazer 4. Olha só: aí pode ver como HTMLCollection, uma, funciona como array e como arguments, digamos. Ela é um array-like, não é um array. Ela é uma HTMLCollection, mas a gente consegue iterar eles com for, consegue usar o loop também dessa HTMLCollection aqui, da mesma forma que a gente faz com o arguments, que também não é um array, porque ele não tem método de array. Mas a gente consegue tirar ele, sim. Mais pra frente a gente vai ver como vai ter esses caras pra array e como utilizar os métodos do array com eles.

Então olha só o que acontece agora. Eu tenho somente 3, 3 assim, porque estou pegando a partir da tag, getElementsByTagName. Estou pegando p, até chegar até aqui, p que ele vai trazer só um, que é o que tem mais limpo aí. Então ele vai trazer uma HTMLCollection pra mim, porque eu estou pegando vários elementos. Então ele traz um link, uma HTMLCollection com apenas um item, e o item 0 vai ser esse meu, esse meu cara. Que beleza.

Bom, espero ter ficado simples, fácil de entender. A gente vai ver mais algumas coisas ainda sobre o objeto, ainda antes de lançar o desafio nesta semana. Não era isso que eu queria mostrar por enquanto. Um abraço e até o próximo vídeo.
