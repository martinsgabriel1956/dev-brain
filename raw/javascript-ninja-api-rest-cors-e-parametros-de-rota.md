# API REST: CORS e parâmetros de rota

Olá, voltamos com um curso JavaScript Ninja, eu sou o Fernando Daciuk, que é bom: no último vídeo nós vimos que nós tivemos um problema de CORS, que está aí. A gente vai ver como é que resolve isso; você vai ver como é fácil resolver isso.

## Liberando o CORS no Express

JS. Então, nossa aplicação de back-end aqui, na nossa mexe aí, a gente vai utilizar um módulo chamado cors, está? `npm install --save cors`. O módulo cors, ele vai, e ele vai permitir que a gente possa utilizar, que ele possa fazer uma requisição para o servidor. E a gente não tinha que isso.

Então, o que acontece? Para utilizar o cors, eu preciso utilizar aqui na minha API, e aí, no início. Então eu vou fazer antes do meu método GET. Eu vou começar o primeiro, vou dar um encaixe nele, porque vai ser igual caia fora, porque eu instalei ele, está cuidando de `node_modules`. E tem ainda que sair dele, ou tem a entrada dele aqui, que tem no `package.json`, que ele vai dizer com a entrada, que não interessa pra gente. Como o que ele chama interessa que ele está instalado aqui. A gente vai chamar ele através do cors.

E como é que a gente usa? Antes de usar do método GET, vai fazer `app.use(cors)` executado, só isso aqui, tá? E daí o nosso aplicações já vai utilizar CORS. Isso aqui vai dizer para nossa aplicação que todo request que foi feita na nossa aplicação tá liberado pra qualquer outra, outra origem fazer request.

Então, basicamente, problema de CORS é um problema de origem, ou seja, uma origem diferente está fazendo um request no nosso servidor, e, obviamente, por questão de segurança, você não vai deixar qualquer pessoa pegar qualquer coisa do servidor, certo? Via Ajax, via qualquer outra, outra forma, se você for permite isso, né.

Quando você faz uma API REST, novamente, você permite isso, você acerta algumas configurações. Quando você tem um que isso está mais no front. Novamente, não se preocupe com esse tipo de coisa. A gente precisa simplesmente falar para o cara do back-end, vai falar: eu preciso que você libere para minha CORS, porque eu não estou conseguindo acessar. Eu preciso acessar a tua aplicação. Se a aplicação fizer sentido liberar o CORS, então o cara de back-end vai liberar. No Node, Express, é bem simples: é só utilizar esse módulo, no... Dessa forma, que já vai funcionar pra gente.

Feito isso, a gente vai subir novamente a nossa aplicação. Então, `node index.js`. Então, essa aplicação está rodando aqui. Se você sabe users, ele deve retornar users. E é isso que ele deve retornar aqui no front também.

Se eu atualizar minha página aqui no front-end, ali que vai acontecer: ele está dizendo que está com problema de CORS, ou melhor, na verdade, que o problema é outro: problema é que eu esqueci de colocar o `http://` aqui na frente. Esqueci de colocar lá; deve ter apenas barra a barra. Agora, quando você vai atualizar aqui, você vai ver que a gente vai trazer pra gente, então, users. Ou seja, ele acessou, ele conseguiu acessar a web e localhost 3 mil.

E só pra você ver como era esse o seu problema, no qual eu vou comentar aqui a linha de uso do código, está? O nosso servidor foi atualizado aqui, e eu vou atualizar o front-end. Olha só, ele vai dizer que não conseguiu carregar porque, né, não tenho Access-Control-Allow-Origin header presente no meu esforço. Então você não consegue acessar.

Então vai saber que ele, na verdade, estava dando outro erro antes: eu tinha esquecido de colocar o HTTP. Desculpe, foi erro meu. Mas agora ele está dizendo que eu não consigo acessar do localhost 9 mil o localhost 3 mil, porque tenho um problema no CORS. Se eu comentar que a linha é permitir o uso de CORS, e eu atualizar, aí eu já consigo utilizar.

Então, isso é só pra você ver que você consegue dessa forma. É dessa forma que você consegue, então, fazer uma request quando a gente faz request para um servidor. É assim que funciona do lado do servidor.

## Parâmetros na URL com req.params

Há uma outra coisa legal do GET também. Como você viu, o GETzinho passa informações, e olha que a gente consegue, por exemplo, passar informações para, digamos, digamos que você queira pegar um usuário específico. Imagine que esta aplicação tem essa onde ele usa uma palestra que arroz aqui no Vale utilizado utilizar, e a gente vai criar uma nova rota, que estava copiar essa rota users aqui.

O que vai acontecer? Só que dessa vez eu vou mandar só um sei indicar um texto, eu vou mandar... Eu vou mandar um texto ainda. Depois eu vou mudar, mas se o usuário acessar a barra users a barra uma de usuário qualquer, por exemplo, barra Fernando, então ele vai mostrar aqui users o Fernando. Se você sabe Fernando, ele vai mostrar, foi aqui, funciona.

Então, aqui no nosso back-end, acessei user, ele aparece users. Se você sai users barra Fernando, ele vai mostrar user Fernando. Se eu fizer a mesma coisa aqui no nosso front-end e acessar a barra users barra Fernando no localhost 3 mil, quando eu atualizar, ele vai mostrar no `console.log`, que quem está mostrando aqui a resposta, que é user a Fernando. Essa a resposta que ele tá mostrando no corpo aqui. A resposta que ele tá trazendo aqui pra gente, está?

Agora, por exemplo, se eu quiser passar o usuário preparando qualquer item que você passar, por exemplo, o usuário Mario aqui, eu queria que ele mostrasse pra mim user a Maria, só que o user Maria não existe. Ou seja, no meu back-end eu precisaria ficar criando uma rota para cada usuário. Pra funcionar de forma correta, eu ia lá que criaria o user Maria, que vai acessar aqui Maria. Aí, se eu atualizar agora, vai aparecer user Maria de forma correta, porque eu tenho usuário Fernando e usuário Maria.

Mas eu posso deixar isso aqui dinâmico. Por exemplo, de uma forma assim: user do Breaking, você coloca dois pontos, que você colocou o nome de uma variável. Isso aqui baixou o nome de uma variável: username.

E quando você utiliza o método GET, você recebe aquilo no request. No segundo, ele tem um objeto chamado `params`, e nesse objeto `params`, o parâmetro que você passar depois de barra user, ele vai entender como esse parâmetro username. Então, você consegue pegar ele com `params.username`, porque o `req.params`, na verdade, são parâmetros que vêm através da web.

Então, por exemplo, quando eu acessar aqui, digamos que já acessei user a barra Maria, ele vai trazer para a gente o username, certo, que é Maria. Olha só, se eu atualizar, você vê que ele escreve Maria. Se eu colocar aqui username como José, ele vai trazer pra gente José, tá?

Então, aqui no back-end, onde você tem esse objeto `params`, que ele traz, ele traz os objetos, ou os parâmetros que vieram através da URL. Como é que eu sei que esse é o parâmetro para medir o username? Porque um cara acessou users barra alguma coisa, certo? Que é aqui users barra alguma coisa. Esse alguma coisa é esse o nome José, que aquilo que eu estou dizendo que é uma variável, e o username que vai receber esse José. Dá pra pegar esse parâmetro, e o username dá, e ele eu pego ele com um ponto `params`. Ponto. Como eu me dei esse parâmetro aqui, que poderia se medir, por exemplo: se eu usar esse aí, eu terei que usar a id aqui também.

Isso iria trazer corretamente o nome do meu usuário lá do front, tinha gente que eu busquei. Então, digamos que você queira buscar uma informação de um usuário: você consegue pegar criando uma API REST, você consegue passar informações para a API REST também, para poder puxar a informação específica daquele usuário.

## Respondendo com JSON e status

Imagine que você tenha um objeto que você vai criar aqui: vai o objeto colocar que bipolar vai ser um objeto de pessoas. Eu vou criar aqui os nomes de João. Eu vou colocar aqui meu nome João, Jardim 30. Maria, nome Maria, idade 22. Fernanda, nome Fernando, idade 20, por exemplo. Então, queria um objeto de pessoa.

Digamos que quando eu acessar a URL barra users, eu vou colocar que vai do que os outros queriam objeto de users. Então, que são João, a Maria e o Fernando. Cada um tem as propriedades e nome, idade. Eu quero mostrar essas propriedades, aquilo que eu quero, quero passar pra frente, gente poder acessar algum desses usuários.

Então eu vou te pegar aqui. Vou deixar como eu usei para facilitar o entendimento. Eu vou fazer o seguinte: eu vou, eu vou passar aqui. Vou criar aqui uma variável chamado username, que vai pegar `req.params.username`. Mas seu parâmetro é o username, que vai de... Eu vou responder com um JSON. Então, eu posso utilizar esse método de JSON. Express tem esse método JSON, que eu posso usar no response. Eu vou responder com JSON, e a resposta vai ser o objeto de users, eu acho que aqui está o nome do usuário que foi passado. O nome de usuário que você usei. Ok.

Se ele tiver, ele vai, ele vai mostrar esse cara aqui. Então, vamos lá, e vai devolver para a gente como ele só mostrando o nome, idade desse cara. Então você vai acessar, por exemplo, aqui da Maria. Ele vai trazer pra gente o pai dele que o diga Maria. Deu erro; deve ter dado um problema no nosso servidor. Eu vou me atualizar, então, atualizando o servidor. Vamos comentar de novo.

Ele trouxe o objeto Maria, o nome Maria, idade 22. Se você sabe, por exemplo, barra João, ele vai trazer o objeto do João, e possível acessar José, que não existe. Então ele vai trazer um objeto em branco, porque não existe, está?

Aqui, que eu posso fazer nesse caso aqui: eu posso utilizar um esquema legal, que é... digamos que eu vá sempre mostrar esse post. Vou depender do status aqui, socio enquanto estiver pronto, ele vai sempre mostrar. Vou pegar na Maria pra ver se continua funcionando, e beleza, continua funcionando.

O que acontece? Agora eu vou dizer que lá no back-end, eu vou dizer que se o username foi passado existir no objeto de users... Então, esse ponto de não retorno é que vão precisar utilizar o meu dinheiro e uso esse que usa o Enem. Se não, respondi... é isso aí, eu vou mandar o erro. Vou mandar um erro, um erro pra lá. Vou estar até aqui o status, para você poder visualizar, que é o `ajax.status`. Ele vai trazer o status novamente: a 200 quando o status que existe, é outro status que pode utilizar também.

Então, eu respondo tudo isso. Eu vou mandar aqui um objeto de erro: usuários que não cadastrados, só exemplo. Então, atualizem aqui. Ele trouxe o usuário Maria e o status 200; trouxe com sucesso. Se eu mudar o usuário aqui pra dizer que usuário não existe, então ele vai dizer o erro: o usuário não cadastrado, mas ele trouxe 200. Na verdade, o usuário não foi encontrado daqui. O usuário não é encontrado porque ele não está cadastrado devidamente.

Só que eu posso também mudar o status e mandar um status do JSON. Eu posso mandar o o status antes do JSON. Aqui, e passar, por exemplo, 404. Aí eu mando lá o fraldinha o status com 404. Quando eu for pegar minha requisição GET, esse aí, `ajax.status` aqui, vai me trazer o status que vem outro servidor, que é o 404. Olha só: 404, não encontrado. Status: ele trouxe aqui usuário não encontrado e o status 404.

Então você vê que é a partir do servidor que você consegue enviar essas informações. Você consegue fazer requisição de informações com GET, passar algumas informações para o servidor, que é a informação que você quer buscar. Possibilidade de se envolver mais ou menos assim que funciona as coisas no servidor.

## Segurança

Obviamente, que tem algumas questões de segurança que precisa tratar antes, e você não vai colocar em produção uma API da forma como ele está fazendo aqui. Esse é um exemplo básico, um exemplo simples, só para você entender como é que funciona. Mais uma API REST de verdade, você vai fazer o tratamento de segurança, que você vai fazer a verificação com um fecho para ver se realmente a pessoa pode acessar o seu site.

Se não estou satisfeito, tem muito acesso meio de um boleto, o servidor vai, pode acontecer milhões de coisas, que você pode ter problema de segurança, alguém, alguém pode conseguir roubar os dados do seu servidor. Se você deixar aberto dessa forma, alguém consegue derrubar o boleto servidor. Se você deixar aberto para todo mundo acessar a qualquer momento assim. Então, você tem que cuidar muito quando você foi querer um servidor. Para teste nosso interno aqui, a gente vai testar dessa forma mais simples, dessa forma mais básica mesmo, só para você poder entender como é que funciona.

Então, o que você viu com o método GET: ele funciona dessa forma. Nos próximos vídeos, vamos conhecendo outros métodos HTTP, outros verbos HTTP, e ver como é que isso se comunica com um servidor e como quem a trata esse tipo de coisa no servidor, ok? Mas o nosso tempo acabou por esse vídeo; no próximo dia nós vamos continuar vendo isso. Abraços.
