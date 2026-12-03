# Ajax: POST e cadastro de usuários em memória

Olá, olá, voltamos com um curso, e já disse que o Ninja, já mandou Fernando Daciuk, e nós estamos vendo como faz uma requisição POST, de requisição Ajax, no formato de POST. HBO empolgou no último vídeo, acabou passando um pouco de tempo. Mas foi legal: a gente mostrou que já conseguiu ver funcionando o GET e o POST juntos aqui, no perceber que as respostas retornam independente uma da outra, história, independente uma da outra.

## Cadastrando com push

Bem, um método aqui que tem o Ajax, que faz o método no POST aqui em cima, users, porque quem tem que fazer agora... agora, basicamente, vai fazer: cadastrar esse usuário. Como cadastrar esse usuário Roberto? E depois a gente vai ver se esse usuário Roberto existe, pra trazer esse, esse cadastro do usuário, do usuário Roberto pra gente.

Como que eu faço para cadastrar o usuário Roberto? Vou esconder aqui, então, esse GET. Estava o GET. Ai, que beleza. Ou então, melhor deixar o GET aqui. Eu vou tentar pegar o usuário, o Roberto, e você vai ver que ele disse que o usuário Roberto não foi encontrado. Está de um 404. Beleza. Então vou deixar comentário, dizem que por enquanto, quem vai montar aqui. Vamos lá voltar para o POST.

A gente fez o POST, e agora entendo como é que você pode fazer para cadastrar. Dar um exemplo bem simples, bem básico, e colocar direto nesse array users aqui, o próprio objeto que tá vindo aqui do front. Então, vou colocar username como Roberto, o usuário como o Roberto, aqui com letras maiúsculas, e o age igual a 32.

Feito isso, que eu vou fazer: num POST, no método do POST, que vou fazer, ao invés de só enviar direto aqui, eu vou pegar e vou dizer que eu `users.push`, está? Aí eu vou colocar aqui, vou criar um objeto que vai ser o novo usuário que vai ser enviado. E aqui eu vou retornar onde ele soube que é o próprio objeto de users que vai vir. Já falou com o Roberto para encher ali.

Então vou mandar: e você nem me pareceu e nem ele vai ser o age, e hoje vai ser avaliado. E eu vou criar agora feriado e uso. Vai ser o req, quanto vale dizer que eu estou mandando e o Zé Roberto e o Zé Roberto e 32. São os 3 para muito que a gente tem aqui no objetivo. Uma vez aqui em cima: users, o username, nem me queixo para cada elemento do array, né.

Então, esse é o primeiro array, o índice zero, que é um objeto; esse que é o segundo, que é o objeto; eu vou adicionar mais conforme eu fui fazendo requisições, estado. Então, aqui o índice onde é retorno o próprio objeto da...

Fiquei impressionado: atualizando aqui, olha só que legal, o usuário cadastrado. Olhe, mostrou que o usuário João, a Maria, e ele mostrou também o Roberto Alencar na hora. Ele mostrou o Roberto, está? Se atualizar aqui, Roberto sempre vai existir, e ele sempre vai cadastrar mais um Roberto, que eu não estou verificando se o usuário já existe ou não. Está cadastrando vagas em aberto. Olha só, por aqui, porque o servidor está em pé, ele vai manter em memória esse valor.

Eu posso utilizar agora. Agora eu comento o código do POST, pois vão cadastrar mais nenhum objeto, e utilizo aqui o método GET para tentar pegar do Roberto mesmo, aquele que estava dando erro. Olha agora o que vai acontecer. Agora ele trouxe o usuário Roberto, porque eu quero usar o Roberto através de um POST.

## Evitando cadastro duplicado

Dá pra gente não ter o problema dele ficar cadastrando toda vez, como está acontecendo aqui nesta hora, cadastrando Roberto, Roberto, toda vez. A gente vê que a gente pode verificar se o usuário estiver cadastrado, ele pode fazer essa mesma verificação quem fez aqui de user, está chamando o Rio de Janeiro para saber se o usuário existe ou não, está?

Ele faz: se o usuário já existir, a gente mandou um texto com as fotos do dinheiro users, isso, dar retorno aqui. Senão, ele vai fazer um lanche aqui, adicionar o usuário, depois que ele vai mandar Wi users. Ok. Não, posso simplesmente não duplicar o código: colocar esse cara aqui dentro do if, inverter o if, dizendo: se não tem usuário, que fosse de user. Aí ele adicionou usuário, e depois já mandou no final todos os usuários lá.

Como esse aqui funciona? Como reiniciar o servidor aqui, pode limpar a memória. Reinicia o servidor, ele vai limpar a memória e cadastrou Roberto. Se atualizar, pode ver quem não vai cadastrar de novo Roberto, que já está cadastrado.

Agora vou mudar, que vou mudar aqui esse usuário para Fernando: o nome de usuário vai ser Fernando, e a idade vai ser 27. Atualizando, que ele cadastrou Fernando. Só posso atualizar quantas vezes eu quiser, que ele vai cadastrar só uma vez o Fernando, porque eu estou no back-end agora verificando se o Fernando existe.

Agora eu posso verificar, pegar no GET o Fernando, para verificar se ele vai trazer a resposta do Fernando pra mim. Olha só, ele entrou corretamente esse usuário Fernando, que mais tinha, obviamente, mais o que eu posso comentar. Isso aqui é só um ponto passo para tirar esse cara, e eu tenho um objeto para poder utilizar, entendeu?

Então, olha só, olha, olha quanta coisa legal a gente consegue fazer com o Ajax. Ora, quanta coisa bacana ele consegue fazer, ainda mais com o método do POST, que vai dar, que vai dar o mote legal pra gente aqui do que a gente precisa fazer.

## Desafio da semana 32

Então, era isso que eu queria mostrar nessa aula. O desafio da semana 32 já está no vídeo voando baixo. Faço o desafio da semana de 32, que é a continuação do nosso desafio final. E essa aula vai te ajudar bastante a resolver o desafio da semana de 32. Sabe que vai ser: eu vou deixar um servidor pronto para fazer isso, que a gente vai precisar utilizar para a Semana de 22. Mas, se você quiser, você pode utilizar o teu próprio servidor.

Você vê que é bacana a ideia do REST: é que você, independente da linguagem de back-end que você está utilizando, você consegue manter o mesmo front-end. Então, para dizer: você viu que eu usei Node e estou respondendo através de uma rota, sempre a resposta via JSON, né. Então, se você estiver utilizando qualquer outro back-end, PHP, Python, e ele respeitar esse idioma, esse modelo de sempre responder uma rota e sempre devolver um JSON como resultado, independente do teu back-end, o front-end não precisa mudar.

Você pode mudar a linguagem de back-end, você pode escrever um outro back-end de novo, o front-end não muda, continua sempre o mesmo, entendeu? Você consegue manter essa confiabilidade no front-end. É isso que é bacana.

Então, eu vou deixar um back-end pronto para esse desafio da Semana de 22, que você vai poder utilizar. Vou deixar as instruções de como utilizar certinho, dado que é basicamente você subir, você vou o `node index`, como eu mostrei aqui. Subi o servidor para que você possa salvar os carros, que é o nosso desafio lá, salvar os cavalos desse objeto, e poder consultar ele, e depois utilizando o método GETzinho, método do POST, ok.

Bom, era isso, por enquanto, eu queria mostrar. Na próxima semana nós vamos continuar, então, com a nossa... Ainda faltam algumas coisas para mostrar, que estamos quase, quase no fim. Agora falta bem pouco. Bem pouca coisa pra finalizar nosso curso. Não chore, não chore, eu sei que vai ser triste quando acabar, mas eu tenho certeza que em breve terá mais cursos, a gente vai ter mais cursos legais e interessantes, dá pra você poder aprender muito mais JavaScript, muito mais de algumas outras coisas bacanas, ok.

Então, faça o desafio. Já sabe: se você tiver alguma dúvida, entre em contato comigo, mando e-mail, abro mão no ramo e comento, estou um pouco et la comentando que reconhece, que eu vou ajudar você a resolver um problema e entender a tua dúvida, ok? E vamos rumo ao nível de beleza. Um abraço, uma ótima semana, e até semana que vem.
