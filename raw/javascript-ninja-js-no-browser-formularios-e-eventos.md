# JS no browser, parte 4: formulários e eventos (value, getter e setter, addEventListener e preventDefault)

Olá. Voltamos com o curso JavaScript Ninja. Eu sou o Fernando Daciuk aqui, e agora nós vamos falar um pouco sobre os formulários, tá bom?

A gente viu que a gente consegue obter valores, ou obter elementos, para pegar elementos, selecionar elementos da tela, do DOM. No caso do nosso documento, a gente consegue selecionar com querySelector e o querySelectorAll, [a] gente consegue selecionar esses caras. Agora [a] gente vai ver como trabalhar um pouquinho com formulários, pra gente ver o negócio funcionando um pouco melhor, tá bom?

## O value

A primeira coisa que vai verificar: vamos conhecer agora o método value, que é o método de input de formulário que vai trazer o valor pra gente dos inputs do formulário. Como assim?

Bom, basicamente, o que significa: que eu tenho aqui sim pontos em branco, certo, que são aqui os meus inputs, e os animo e pass a Estado. E eu vou selecionar eles aqui. Colocar aqui inputUsername, vou pegar com esse laptop. Aí de username vou usar aqui, tão indisciplinado: utilizar o querySelector a partir de agora, porque ele já é padrão nos navegadores, apesar de largamente utilizada set. Ele é muito bem técnico. Pode chamar direto aqui o juiz, pode ter uma conversa com o Nei Mendes, pode utilizar aquele formato que a gente pega no CSS de atributo, né? Então name, o nome do campo, certo, para tal alguém pode pegar. Então é para clássico, também pode utilizar esse formato.

A gente vai utilizar o querySelector para obter mais fácil. A gente foi ver algumas boas práticas de como obter elementos do DOM, está? Por enquanto isso foi pegar por id, só para manter a ideia, mas depois a gente vai ver uma forma melhor de obter esses elementos. Estavam lá, pegar um animal aqui.

Vou criar um input and doc.querySelector e vou pegar o processo onde estou usando isso aqui. E o username pass a eles, porque foi que eu defini que ninguém que está usando ele vai ser o username, eu pass, ou ele vai ser o cara que tem uma peça digital impede que tem onde peças que eu vou fazer que esses caras vão.

Eu posso obter o valor deles. Se eu colocar aqui um value username, me colocar lá, Fernando. Pass, colocar o value três. Se eu chamei aqui, ele vai trazer carregado esses valores aqui do nome e da senha. E eu posso obter esses caras aqui: se eu mando inputUsername.value e pass.value, está fazendo isso aí, eu consigo pegar o valor do nome de usuário e o valor do campo disse o value. Ele faz isso, bacana.

## Getter e setter

Mas eu posso definir esse cara, pode. Esse, esse parâmetro value, ele serve como um parâmetro, como um getter e como o setter. O que é um getter e o que [é] o setter e setter? O que é um getter? Que era o cara que vai obter, o get. Na tradução mais básica do inglês, significa pegar e obter. Então tudo que começou com get significa que está pegando algum dado, que ele está obtendo algum dado, certo? Significa: setter, você atribui alguma coisa. Então, quando você começa um nome de uma função com set ou qualquer coisa assim, significa que você está atribuindo o valor, que você está setando um novo valor pra ele.

Então eu, por exemplo, eu posso fazer isso aqui: inputUsername.value vai receber "Fernando Daciuk", e o input.value vai receber "minha senha". Se eu fizer isso e der um console.log nele, no input que uso, no inputPass, que ele vai trazer isso, dois caras. Vou colocar o value aqui para pegar.

Então, porque sempre que eu utilizo somente o value aqui, eu estou utilizando um getter. Ou seja, estou pegando o valor. E quando eu uso a atribuição, eu uso o .value igual o valor, é um valor qualquer, eu estou utilizando ele como setter. Estou setando um valor para esse campo aqui. Então quer dizer que o input mínimo, o valor do campo Seneme, vai ser igual ao "Fernando Daciuk", e o valor que eu comprei. Pass, ou ele vai ser igual a "minha senha". Não esquecendo do ponto e vírgula ali, sempre no final.

Sem carregar, aquilo que acontece: e trocou o valor inicial que ele tinha. Se eu não chamar o meu script aqui, se eu remover daqui metade do script, ele vai ver como o valor Fernando, e assim como o valor 1 2 3. Mas, como já disse, o script está sendo carregado logo após. O que acontece? Ele vem com o Fernando assim 1 2 3, e depois ele altera o nome Fernando e assim vai ser minha senha. Beleza?

Então, só para você entender que funciona: só tenho o value 1 2 3 aqui, mas agora já está alterada. O valor padrão que ele trouxe aqui era Fernando, e que era 1 2 3. Só que eu fiz uma alteração do meu JavaScript, a partir do dia que eu conseguir alterar o valor input. Olha que bacana. Então é assim que ele consegue obter o valor de um campo, que a gente consegue modificar o valor de um campo.

## O método GET e a query string

Mas como, o que eu faço então para obter o valor quando eu tiver editando, por exemplo, editar aqui, e quando eu clicar no botão enviar? Por exemplo, quando se submeter a só, você vê que a gente utilizou o nosso formulário o método GET. Que significa? O método GET significa que os parâmetros que ele vai enviar para frente, quando eu enviar, quando eu fizer o submit do meu formulário, ele vai passar através da minha URL, através de um formato chamado query string, que é a interrogação e username igual o valor, do e comercial para o próximo parâmetro: pass é igual o preço, é um parâmetro.

Então isso aqui é uma coisa estranha. Significa que o primeiro parâmetro, ele vem, vem sempre acontecendo, inicia sempre com uma interrogação, depois a URL. Ainda vai passar o nome do campo, e nem o valor dele, que é o valor que eu coloquei aqui. Aí depois ele vai colocar o pass, o valor do pass. E se eu colocar aqui 1 2 3, e pass hoje também 1 2 3, quando ele submeteu o formulário, ele vai dizer que username 1 2 3 e o pass 1 2 3.

## Introdução a eventos

Como faço para obter esses dados a partir do dia que de foi visto? Já está. E a gente vai ver agora, então, uma introdução básica, uma introdução rápida de eventos, está? O nome do lado do ouvido do método que faz e que adiciona eventos nas nossas propriedades, chama ela n tal. Que são eventos? Para que servem eventos?

Bom, basicamente, [a] gente vai conhecer agora o evento click. A gente vai entender como é que funciona o evento, que muito mais [a] gente vai na próxima onde vai se aprofundar mais um evento, está? Aí vai entrar mais na parte de eventos e entender um pouco melhor. Por enquanto vai entender como é que funciona o método no clique, para que ele serve, e na próxima lente vai se aprofundar um pouco mais nessa parte.

Então, basicamente, acontece: vou remover o valor padrão, porque eu não quero que eles venham com o padrão dos meus campos. Quero que eles venham inicialmente em branco. E eu vou fazer o seguinte: eu tenho aqui username e pass, que são os meus dois, são os meus dois campos que eu tenho lá no meu HTML.

Eu quero agora adicionar um evento. Eu quero adicionar um evento no meu botão. Ele tem uma coisa mudou aqui. Eu vou colocar um id nele, button também, para que só esse botão exista na tela. Colocar um botão, e eu vou pegar ele de button aqui no HTML. Então vou fazer um botão igual doc.querySelector, aí button, tá? Peguei aqui o botão.

Agora, que eu vou fazer? Eu quero que, a partir do momento em que eu clicar no botão, ele faça alguma ação. Então isso é um evento: um evento de clique, um evento de rua lateral do mouse, um evento de scroll, lá no caso, na tela, a tela do local do mouse, se rolar com o mouse a janela. Tenho um evento de duplo clique, tenho um evento [de] clique com o botão direito, tem evento de pressionar uma tecla. Existem vários eventos para conhecer, mas por enquanto eu conhecia somente o evento click, e a gente vai fazer com que vamos verificar o que acontece quando [a] gente clica no botão.

## addEventListener

Como é que faz parte de um evento? Como é o elemento. Ponto. addEventListener, né? Ele vai receber três parâmetros. O primeiro, [o] evento que vai passar, no caso click. O segundo é uma função de callback, que vai ser executada quando eu clicar no elemento do botão. Então, a partir do momento em que eu estou adicionando uma lista de eventos, que ele vai ficar ouvindo o evento clique no botão. Ou seja, quando eu clicar no botão, o evento, o evento que você vai executar essa função de callback aqui e vai fazer o que tiver, tudo que tiver aqui dentro dessa função. O terceiro parâmetro vai passar como falso. Por enquanto, a gente vai ver depois também, se aprofundar no que é esse parâmetro. Isso tem que ser o parâmetro ali. Por enquanto, é diferente como falsidade por padrão.

As funções aqui de callback de evento, ela recebe um objeto chamado event, que eu posso nomear como eu quiser. Posso cair para colocar evt, as colocações, e ver como ela mesmo está. É esse event aqui. Na verdade, ele é um objeto relacionado ao evento do botão. Ele vai ter algumas informações relacionadas ao botão. A gente não vai utilizar por enquanto, só visualizar aqui como vai funcionar esse negócio, está bom?

## preventDefault

Uma das coisas que você precisa saber: a gente pode prevenir o comportamento padrão do clique no botão, qualquer comportamento padrão. Por exemplo, eu tenho aqui essa URL, tenho os meus campos em branco e tenho o meu botão de envio de formulário. Quanto ao comportamento padrão de um botão de envio de formulário: é quando você clicar, ele submeter as informações, estão aqui. Que ele vai fazer? Ele vai dar o reload na tela e vai enviar as informações via query string, username. Eu peço a eles, que são as informações desse formulário que ele está representando. Quando ele se submeter, essa ação principal que ele vai fazer.

Como faço para evitar que ele faça uma ação principal? Bom, eu vou utilizar o objeto de evento e vou utilizar o método chamado preventDefault. Ele vai fazer o quê? Ele vai prevenir o evento padrão, ou evento default, do botão. Então, por exemplo, se o botão, ele submete o formulário, quando eu coloco essa linha aqui ele não faz nada. Ele para de enviar o formulário, não envia. Mas está aqui, eu posso colocá-lo no console, por outro lado: "clique no botão".

Então tem que, quando eu fui, que eu fiz aqui, eu, eu dei um listener direto no botão, certo? Esse listener de evento aqui, ele vai fazer com que, ao clicar no botão, ele execute essa função aqui. E a função está fazendo o quê? Está dizendo: o botão não fazer nada. Ou seja, não vou fazer um envio padrão. Onde ele vai parar, não vai fazer nada, e vai mostrar um vai logado no console, uma mensagem chamada "clique no botão". Como aqui funciona? Vou remover o não interessa, para você ver que ele não está atualizando a tela. Quando eu clicar no enviar, ele só, ele não enviou o formulário, não submeteu, e mostrou que a mensagem pra gente. Então esse é um evento de clique no botão, encerramento de clique. É basicamente isso que ele vai fazer.

## O evento submit

O que acontece? Eu posso utilizar também o evento de submit, porque aquele evento submit, o evento submetido quando eu submeti o formulário, quando ele faz a submissão do formulário. Então, como que funciona, eventualmente: quando eu clique no botão enviar, ele faz o envio do formulário. Quando ele faz o envio do formulário, eu digo que ele vai fazer. Então aqui, logo após o envio, como eu estou tentando enviar e dizendo para ele não fazer nada aqui, porque ele não respondeu, porque o submit é depois do envio. Então eu vou utilizar o clique aqui para eu poder, para eu poder fazer alguma coisa antes dele fazer, ele submeter meu formulário, está aí?

## Eventos em qualquer elemento

Então, basicamente, isso que acontece se você colocar um listener. Se eu colocar um listener, por exemplo, o que acontece? Eu posso colocar o listener no meu input. Posso colocar, eu posso colocar em qualquer elemento que eu quiser. Então, digamos que eu vou criar um listener para o input. Eu usei o ponto de vista, e eu vou dizer que vou colocar um listener de click, que, quando eu clicar em ficar, colocar false aqui. Quando eu clicar nesse cara, eu quero que ele faça o quê? Eu quero que ele dê um flash na tela dizendo que "clicou no input".

O que acontece? Quando carregar a tela, quando eu clicar aqui, pass, a gente não vai fazer nada. Mas quando eu clicar no Disney, vai dar um flash para mim dizendo que quando eu pude.

Então eu posso colocar eventos em qualquer lugar da minha tela. Eu posso colocar no próprio documento. Quando eu clicar em qualquer lugar do meu documento, ele vai mostrar para mim o clique. Olha só: em qualquer lugar dentro do documento que eu clicar, ele vai mostrar o alert para mim. Para você ter uma ideia de como funciona o evento, que está bom.

## Desafio da semana 20

Eu acho que está legal para essa semana. Já tem bastante conteúdo para estudar, tem bastante coisa legal para fazer no desafio. O desafio, então, da semana 20 já está lançado, já estava errado. Faça o download, resolva o desafio. Se tiver dúvida, já sabe: pode mandar o email para mim, pode criar mais fulano tirando, ou pode mandar o Apple Watch, que eu vou responder essa dúvida. Beleza?

Bom, na semana que vem vai continuar vendo algumas coisas sobre eventos, e também sobre o tratamento de eventos, sobre o envio do formulário. E vamos em um pouco mais a fundo nesse assunto, sobre tratamento de eventos, sobre manipulação, manipulação de elementos [do] DOM.

Se, por acaso, ficou alguma dúvida nessa aula, você pode entrar em contato comigo, que eu vou ajudar você a responder e resolver dúvidas, de dúvidas sobre o desafio mesmo, tá, sobre algum assunto que foi comentado na aula. Pode entrar em contato comigo, que eu vou ajudar você, beleza?

Bom, estamos seguindo num caminho legal. Na próxima semana nós vamos continuar o nosso curso e vamos continuar vendo coisas bacanas, beleza? Então, para isso, um abraço, uma ótima semana pra você, e até a próxima aula.
