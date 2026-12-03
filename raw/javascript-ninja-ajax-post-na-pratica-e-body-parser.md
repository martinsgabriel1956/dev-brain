# Ajax: POST na prática e body-parser

Olá, voltamos com um curso JavaScript Ninja, eu sou o Fernando Daciuk, que nós estamos vendo agora o método POST do objeto XMLHttpRequest. Agora vou mostrar um exemplo prático de envio de um método POST. Vamos ver como é que isso aqui funciona.

## Enviando um POST do front

Então, aqui no nosso front, a gente precisa enviar o método para o servidor para criar um novo usuário. Como é gente vai fazer, então? Para criar um novo usuário, vai utilizar o URL barra user barra o nome do usuário que vai criar, ou barra user. Só que a gente vai mandar um POST, que user.

Vou apagar tudo aqui para começar de novo, só pra você visualizar, que estavam lá para Ajax, new `XMLHttpRequest`. Criei objetos, de beleza. Agora `ajax.open`, vai abrir um método. O método do governo, a gente vai mandar um POST para HTTP localhost 3 mil barra user.

Então, lembrando que só tinha no nosso servidor, e que só tem método GET users, o método GET para o user e ocupação em username, que o cliente mal me deu, e username, esqueci desse objeto users aqui, certo? Então não tem ainda um método, uma chamada POST, só tem GET, GET. Pra isso, um GET para barra users, um GET para barra user barra o nome de usuário qualquer. Eu não tenho o método do POST, tive que tirar daqui a pouco a gente vai montar. Então, como é que vai fazer?

Lembrando que a ordem, quando você vai utilizar, quando você vai criar uma peça chamada Ajax aqui, a ordem importa. Então, primeiro você precisa instanciar o objeto. Você abra a conexão. No caso do POST, você seta o header, `setRequestHeader`, você passe Content, com o seu T maiúsculo, `application/x-www-form-urlencoded`. Basicamente, aquele `x-www-form-urlencoded`. E depois, por último, você faz hoje aquele ponto. Nós já dispondo send, cliente vai mandar os dados, e então a gente vai cadastrar o novo usuário.

Beleza. Então, digamos que eu vou cadastrar um usuário chamado Roberto, mas vou mandar aqui username Roberto, é que vai ser a idade dele, tentando mandar como nome, idade, aqui só para facilitar a visualização e para manter o padrão da CDU. Aqui está o melhor do mundo todo em inglês, já vou botar aqui. O name, idade vai ser quente, ok. O nosso objetivo lá no servidor é aqui também: o nome vai ser o username, a idade vc tá aí.

Então, eles que eu estou fazendo aqui: estou abrindo uma conexão, uma conexão para mandar um POST Express. Olha ele aqui: localhost 2 pontos 3 mil, baixos 8 13 minha porta, né. Aí eu vou acertar o header, `setRequestHeader`. Vou dizer que o tipo de conteúdo, Content, enviando um `application/x-www-form-urlencoded`. Ou seja, é uma coisa esse time, um tipo de conteúdo de formulário, e o dado que eu estou enviando é o nome de usuário Roberto e a idade 32, ok.

Feito isso, é só assistir o evento `onreadystatechange` igual function. Aí, quando `ajax.readyState` for igual a 4, vou colocar o usuário cadastrado. Beleza. Se vamos mandar aqui, ele mostrar pra mim essa mensagem, então: o usuário cadastrado, quando tiver tudo ok lá na minha requisição, está no YouTube aquele mesmo que só ele retornou a resposta dizendo que o usuário foi cadastrado depois que o usuário cadastrou, está aqui.

Antes de cadastrar o usuário, depois que ele fez o send, eu vou mostrar um `console.log` cadastrando o usuário, três pontinhos, porque aqui ele vai está cadastrando logo depois que ele manda, e depois ele vai ouvir o evento com o `readyState`. E cada vez que o `readyState` mudar, quando chegar no quatro, ele vai ter cadastrado o nosso usuário.

Só mudei o front-end, por enquanto. Vou tentar fazer isso melhor do que vai acontecer. Ele vai dar um parecer de quatro, dizendo que eu não tenho users para o método do POST. Se lembra que a gente tinha um GET com o método do POST? Sei que utilizar o GET aqui, por exemplo, ele já não vai dar um 404, né. Ele já não vai acontecer de fato se usar o Ajax. Ponto esse ponto. Aí ele vai mostrar pra gente o que tem barra users, só que estou mandando não GET, mas sim um POST, e quando eu mando um POST, ele não tem aquela onde ele está. Ele não pode mandar um POST para barra users. Essa é a resposta que eu tenho, porque eu não tenho ainda o método no POST.

## A rota POST no back-end

Agora vou criar no meu back-end. Isso aqui você não vai se preocupar, é o cara que vai trabalhar com back-end que a gente vai fazer isso, mas se você se interessar pelo back-end, quem se interessar por não é interesse de aprender, eu recomendo bastante aprender um Node, dia pedir aprender utilizar Express, que ele vai facilitar bastante na hora de você criar aplicações web.

Estava propondo que POST há uma ou outra das premissas também do REST, eu não comentei aqui, que ele sempre vai retornar um JSON. Então, basicamente, isso aqui ele nunca vai retornar. Isso aqui nunca vem sendo direto quando for uma API REST de Fabio F. Posso colocar aqui um JSON só. Aí eu passo o objeto, meu esposo users, para se mandar objeto, ou response aqui, ou qualquer coisa que eu quiser. Só vou mandar o objeto que o abriu, e acho ela sempre vai mandar um JSON no final, tá? Sempre vai mandar JSON só.

Então, vou lá pra tirar um pouco, eu adquiriu a Portuguese pra tirar um POST, e outro POST que façam URL barra users. Você vê que a mesma rota daqui é `app.get`, só vê diferença aqui que o verbo está mudando. Então a função é diferente. Só vai falhar aqui quando eu fizer uma requisição POST. Ele disse que é `req`, que `res`, o request e o response.

Só que a diferença é que você vê que eles estão mandando aqui user, dos dados, não sei, eu não estou mandando na URL, certo? Para mandar aqui no send, eu vou precisar de uma, eu vou precisar pegar esses dados no corpo da requisição. O corpo de requisição mudou e o `req.body`. O `req.body`, ele precisa de um parser para passar isso aqui para o objeto e para que eu possa pegar um pouco o `body.username`. Até que ponto o body para poder pegar esses dados aqui.

## Instalando o body-parser

E pra fazer isso eu vou precisar de um módulo body, fácil de fazer. Então, eu vou para o meu servidor aqui. Vou instalar o body-parser, então `npm --save`, que body-parser, e fazendo isso eu vou conseguir utilizar esse cara aqui no dia que eu vou fazer: vou chamar ele aqui, vai ser igual em qualquer parte, ok.

Aqui eu tenho o `app.use(cors)`. Antes do cors, eu vou setar esse aqui também. Essa ordem também, ela faz, ela interfere em alguma coisa. Aqui, no caso do corpo do body-parser, não interfere tanto porque o outro independe do outro. Mas se você estiver usando, eu acho que é o que se chama noite. Parece que são coisas que, antes de bater na tua rota, ele vai passar por aqui. Por `app.use` aqui, antes de bater na tua rota, tanto GET como você, vai passar por aqui. Então a ordem deles pode importar. No caso do body-parser, do cors, não vai importar.

Então, vamos lá, configuração. Como fazer? `bodyParser.urlencoded`, que é para baixar esse tipo de aplicação aqui. O urlencoded. Só que o parâmetro, o parâmetro é usando esse formato aqui no... Ele está ali para editar. Se a gente usar nesse formato aqui, você vai ver que ele vai dar um erro quando ele for utilizado. Ele disse que depois que eu preciso utilizar o `extended` como falso, porque ele decretou que eu vou passar um vídeo até aqui sendo falso, e ele mostra corretamente, que está ele.

O que acontece é que ele deu aquilo e ele não vai baixar estendeu o objeto para ele aceitar outros tipos de formatos. Ele só vai aceitar basicamente texto e JSON. Basicamente isso. Se você quiser ver depois sobre si, pode ser só procurar body-parser, que você já vai achar a página do que tiramos dele. Você vai poder entender, se isso te interessar mais. Basicamente, a ideia é utilizar esse aqui, utilizado nessa linha. A gente consegue resolver o nosso problema.

## Lendo o req.body

Feito isso, eu vou utilizar aqui no POST o... Então ele vai pegar user. Então eu vou só retornar pra frente. Eu usei mil aí que eu tô passando aqui, só pra você ver que esse POST vai tornar isso. Então, vamos lá: `var username = req.body.username`, e vai até que ponto vale ponto. Aí eu vou dar uma resposta, `response.`, e aí só vou passar aqui user, o age como age. Só vou passar aqui username. Essa variável é o username, que é a idade, o age. Essa variável aqui, ok. Só vou passar pra frente isso por enquanto, para você ver isso aqui funcionando.

Lá, lá, só dizer a minha página no front. E olha só: o usuário cadastrado e o Zé Roberto, idade 32. Se vê que eu não passei na URL, no caso, que eu não passei no Minha; eu passei direto no corpo do body, tá? Então, pra pegar no body, lembra que não é velha a gente pega o `req.params`; no body a gente pega `req.body`. Ok. Só pra você entender a diferença.

E o legal é que o body-parser, ele vai parsear o urlencoded, e quando vier com esse cabeçalho aqui, o urlencoded, com esse header, então ele já vai parsear para o objeto para a gente, e a gente consegue pegar dessa forma: `req.body.username`, nego que ponto baixo ponto, legal, né. Ele consegue fazer isso aqui.

## Usuários num array e o método some

Agora, uma coisa mais interessante mesmo, que é para quem de fato vai servir pra gente, e pra cadastrar um usuário, tão um bom banho, mas o seguinte: imagine que eu tinha esse meu objeto aqui, esse meu objeto é users, e ele está vivo. Ele está funcionando enquanto a minha aplicação estiver de pé. Então eu, por exemplo, posso cadastrar novos usuários nesse cara, que temporariamente ele vai fazer, que se eu colocar, por exemplo, e criar um novo usuário lá, ele é um novo usuário. Eu posso criar aqui, ao invés de criar usuários, o usuário Maria, que eu posso passar um array de usuários.

Então vou fazer o seguinte: vou mudar isso aqui, e o usuário vai se chamar array de objetos, porque ele vai ser um array objetos, porque dessa forma não consigo passar pelo nome João. Aí, username, posso passar como o João mesmo, eu mudo. Eu não fui diferente user. E aí posso colocar aqui 30. Aí eu queria um novo objeto lá, que vai ser a Mari, Maria. Então isso, name users. Maria, name Maria, Leite 22. Ok. Feito isso, então, disse aos meus dois usuários, o João e a Maria.

Então, basicamente, o que vou fazer quando eu for pegar pelo username, ver como é que eu posso dizer... O que eu posso modificar um pouquinho quando eu for fazer o GET dele, que aqui a gente está requisitando pelo username e pegando direto users, o nome do cara aqui, né. Como é que a gente pode fazer? Pode primeiro verificar se seu nome de usuário, se o cara existe, no caso.

Eu posso criar aqui uma var user, fazer `users.some`. Me lembra do método array, para saber se tem algum desses caras aqui, e que eu posso passar o user que ele vai, que ele vai utilizar. Aí eu dou um retorno se o user for igual username.

O que acontece? Estou querendo uma variável de user, que vai receber esse user. Se tiver algum usuário com o nome igual ao username foi passado, o método some, que ele pega um valor, né, se tiver pelo menos um desses valores aqui, ele vai retornar. Ele vai retornar como true. Então, eu posso colocar aqui de user, de senhas de user.

## Trocando some por filter

Então, ele vai retornar o nome de usuário daquele cara. Lista para a gente retornar o nome de usuário daquele cara ali, a gente pode fazer um filtro, de um filtro nesse caso aqui. Então eles podem retornar users, esse outro filtro, que o filtro ele vai filtrar o resultado. Eu vou retornar ao cargo que passar aqui hoje, eu retornar somente se o user for igual ao que estão em user, e que foi igual, e username, eu vou retornar aqui no filter, e assim vai continuar funcionando normalmente.

O nosso, a nossa resposta, se a gente fizer uma requisição de, no caso, para isso ficar aqui, eu vou atualizar. Aqui está tudo funcionando normal. O servidor não caiu, tá tudo certo. Vamos testar uma requisição GET para ver se continua funcionando. Só pra gente ver se está tudo ok.

Então, vamos lá: vou fazer uma requisição GET, que vai criar aqui 7 mil `XMLHttpRequest`, esse ponto. Eu vou abrir uma conexão com o HTTP 2 ponto na barra localhost 3 mil barra user da barra o nome de usuário, para propagar o nome de usuário que existe lá, que é o João, por exemplo. Vou dar um GET ponto para poder enviar send, e vou fazer esse ponto `onreadystatechange` igual function, e se o `get.readyState` for igual a 4, então vou dar um `console.log` no ponto `responseText`, ok.

Então, aqui fiz uma requisição GET Simple, vizinha, só para ver se ele cadastrou, série tinha sido, está, moço, vai mostrar certo. Usuários vão pra gente estar lá, mas o usuário não encontrado: lhe deu erro ao tentar acessar o user João. V foi aqui que ele deu, eu vou tentar acessar o Yusuf Islam.

Então, vamos lá: ele fez um GET e o username. Aqui ele pegou o parâmetro username, imitar ou mandar um `console.log` aqui no blog. Ele retornou do servidor. Se ele deu um erro, não deu nenhum erro no servidor. Não fosse ele contou logo... Lembrando que aqui eu estou vendo o servidor, então posso falar com toda a diversidade aqui no meu servidor para verificar se `hasUser`, uso. Ok, vamos ver se o `hasUser` que vai retornar ou vai retornar falso.

Então, vou fazer um teste novo. Atualizem aqui no servidor. Ele disse que é falso, que ele disse que não existe um usuário com username João, porque, obviamente, não... Olha só o que eu fiz. Olha só, besteira: users, o próprio objeto. Eu tenho que utilizar users, user ponto. Certo? Então, esse user é o ponto de username for igual username passado, e aqui a mesma coisa: que `user.username` for igual a esse user. Então ele vai retornar pra gente o objeto user aqui.

Ok, agora vou começar pressionando, avisei ele. Agora sim: aí ele trouxe o objeto, trouxe um array aqui, como um objeto: username João, name João, 30, está aí. Então ele trouxe o array, trouxe um primeiro item do array, que é, no caso, o filtro retornou um array. Então ele trouxe o primeiro item do array.

Se eu quiser retornar, no caso, como vou retornar só, eu posso passar direto aqui, perpassa retornar ao primeiro parâmetro diretamente, ao invés de, ao invés de retornar ao array. Aí sim, ele retorna só objeto pra gente, e aqui no servidor ele disse porque o nosso `console.log` reagiu já, agora está funcionando normalmente.

Então, a gente viu que agora funciona. Agora a gente tem esse cara funcionando, está? No próximo vídeo, íntimo, ele ver como é que a gente faz pra cadastrar de fato um usuário, que nesse dia acabou o nosso tempo, já passou muito do nosso tempo. No próximo mês a gente vai ver como cadastrar o usuário em memória, para utilizar e pegar cadastros que ele foi cadastrando e foi pegando ele de volta. Beleza, nos próximos vizinhos continua.
