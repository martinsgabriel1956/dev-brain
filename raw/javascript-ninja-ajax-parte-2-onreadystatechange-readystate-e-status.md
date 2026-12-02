# Ajax, parte 2: onreadystatechange, readyState e status

Voltamos com um curso JavaScript Ninja, eu sou o Fernando Daciuk, que nós estamos falando sobre Ajax.

Bom, no vídeo nós vemos como submeter uma requisição Ajax, como enviado com ajax.send, no caso. Então, só aqueles três passos: que primeiro você instancia o objeto XMLHttpRequest. O segundo passo é você abrir uma conexão, enviando o protocolo, ou melhor, o método HTTP, o método, o método GET ou POST, passando a URL para esse objeto. E depois enviando os dados, quando tiver dados. No caso do GET, a gente não vai enviar dados, e então passa o que... chamo send sem passar parâmetro nenhum, ou null.

Dessa forma, a gente consegue fazer uma requisição Ajax. Mas como é que manipula esses dados, as informações que retornam para a gente do servidor?

## O evento onreadystatechange

A gente tem um evento chamado onreadystatechange, que ele vai ver quando o estado mudou. O estado dessa requisição mudou, e ele vai responder pra gente nesse evento. Como é que funciona, então, nesse evento?

A gente viu que a gente faz esses três passos aqui. Teoricamente, ele faz uma nova requisição lá pra gente. Então ele faz a requisição do documento, explica, padrão. Ele faz a requisição do script que tem na nossa tela, e depois ele faz uma requisição de xhr, que essa requisição que ele tem aqui. Dá pra gente manipular esse cara: tem duas formas.

A gente pode manipular através do evento ajax.onreadystatechange, dessa forma aqui, passando uma função aqui, uma função anônima. Lembrando que essa é aquela forma que a gente tem, que a gente consegue ir pessoalmente passar um único evento para esse cara. Ou ele pode utilizar também esse mesmo evento como... como ele está nesse caso, com o evento. A gente não utiliza. Como é que ficaria? ajax.addEventListener, passando isso. Tem gente comum, como no caso aqui, a função. Aqui eu falo para ele fazer aquele esquema de manter o padrão de onde ele vai fazer o evento. Então ele pode utilizar o evento normalmente, que, como ele no evento, ele vai funcionar de forma normal.

Essa função anônima, que não recebe nenhum parâmetro, nenhum parâmetro é mandado quando termino de fazer requisição. Então a gente consegue pegar ele, caia nessa... nesse método aqui. Então vou colocar um console.log "terminou a requisição", de poder visualizar se ele vai entrar realmente nesse evento aqui.

Então, quando atualizar dela, você percebe que ele entrou três vezes nessa requisição aqui. Quando ele fez três chamadas, "terminou requisição", porque ele fez três... ele fez três chamadas, ele entrou três vezes no mesmo lugar. Mas aqui ele fez uma única requisição. Se você olhar, ele fez uma única requisição de xhr. Porque ele deu três respostas iguais. Porque o que ele fez? Isso porque o evento onreadystatechange, ele verifica exatamente quando o estado mudou.

## readyState: os estados de 0 a 4

Dá para verificar o estado atual da nossa requisição. A gente pode utilizar a propriedade o... dá pra saber qual a propriedade atual que está pronta. Então, por exemplo, tem um nome em que ele só pode passar aquele ponto readyState. É esse o erro, e sei que ele vai dizer pra gente que ponto da requisição ali está.

Então você viu o que ele faz: uma lei aqui são dois, três e quatro, né? Que significa 2 ou 3 e o 4. Bom, a gente vai ver que esses números significam basicamente o seguinte.

O primeiro estado é 0. 0 significa não enviado, ou seja, a requisição não foi feita. Por algum motivo deu algum problema de requisição, não foi feita, e ele não vai cair naquela... naquela... naquele nosso evento. Basicamente, o 0, ele... ele acontece quando o open não é chamado. Então nós temos aqui esse ponto open, e quando o open não é chamado, nós estamos ainda no método... tudo do zero. A partir do momento que o [open é] chamado, a gente tem o método.

A gente pode até verificar aqui se ele vai mostrar de forma correta, que você usar, por exemplo, o console.log aqui: ajax.readyState antes do... do open e depois do open, para verificar se ele vai mostrar os estados 0 e 1. Ora, nesse caso, zero, porque ele não abriu conexão. E depois que ele abriu a conexão, quero que a gente vai ver: depois que a conexão [está] aberta, ou seja, ele abriu a conexão, ele começou a conexão. Então você pode ver aqui: se da conexão, como ele está zero. Quem solicitou, se objetar, ou ele, o objeto XMLHttpRequest, conhece aqui a gente, estou chocada. Então o readyState dele é zero, ou seja, ainda não foi feito nada. Depois que a gente abriu a conexão, o utilizador já disputou até então. Se a gente chamar de novo ele, aí a gente vai ver que ele já mudou para um, ou seja, a conexão foi aberta por todo o site.

Depois que ele envia a conexão, aí aqui dentro, no onreadystatechange, a gente tem os outros eventos, que são 2, 3 e 4. O que significa o quê? O 2 significa que os headers foram recebidos, ou seja, os cabeçalhos, que é a primeira coisa que é recebida de uma conexão. A primeira coisa, quando você fala [com] uma conexão externa, você recebe os cabeçalhos, está? Para dizer o tipo de arquivo, para dar algumas informações dele sobre o tipo de arquivo pra gente.

## Os headers na aba Net

Então, por exemplo, se você for olhar aqui na Net e ver aqui na conexão xhr, você vai ver que deu o Response dele aqui. Então ele manda o tamanho do Red, 146, cadê você. Você disse: eu testei de baixo, no caso. Content-Type como text/html. Então você estou mandando o HTML, porque eles estão fazendo requisição direta aqui na raiz. Então eu estou recebendo uma HTML; a data que está sendo feita a requisição; a última modificação desse arquivo é o tipo de servidor que tem esse arquivo. Dependendo do servidor, ele pode enviar mais informações de header ou menos informações. Se você clicar aqui, eu passo, ele vai me mostrar como o que vem lá do servidor de informações. Dessa forma, eu, como o Chrome, baixei essas informações. Então, basicamente, os headers vão servir [para] você ver dessa forma.

Aí sim, chamar o main.js, por exemplo, já está em cima da gente. Quando você atualizar aqui, você vai ver que, eu acho que ele vai fazer esse xhr, o Content-Length dele, 316, 13 de 16 bits. No caso que ele mostra, ele só vai mostrar lá mesmo para 316, quando a gente lê o tamanho do conteúdo. E o Content-Type, ele mudou pra application/javascript, ou seja, eu escrevi a bicicleta. Então ele mudou quando ele está... dele dizendo que é uma aplicação em JavaScript. E voltando aqui pra raiz, ele vai fazer uma requisição, aí vai trazer o resultado como HTML. Ok.

## Os estados 2, 3 e 4

Então, o 2 é quando você vê esses headers estão prontos e foram recebidos. O 3, enquanto está fazendo o load: então ele está carregando o corpo do Request, o corpo da requisição. Você fez a requisição, ele vai carregar o corpo daquela requisição, carregar o conteúdo para que você possa manipular o conteúdo. 4 é quando o conteúdo está concluído com sucesso, ou seja, se a gente chegar na linha de 4, significa que concluiu a requisição com sucesso.

Lembrando que, se a gente colocar dois pontos JS, a gente não tem esse arquivo, nem dois pontos. O que acontece quando a gente faz a requisição pra esse cara? Você vê que ele não... 4, 6 de 4. Você leu aqui no post, olha: ele faz o 1, 0. Ele radar é 4, x e 4 modelo. Ele faz ele, que são 2, 3 e 4. Você vê que ele continua fazendo ali, que eles estão aqui tentando buscar o Zé, descarregando, carregando arquivo e finalizando, em que eles são. Ou seja, ele consegue chegar até o final.

## A propriedade status

Então, basicamente, aqui, quando... quando termina a requisição, terminando em que ele só, você consegue verificar também o status. Então, por exemplo, o status... os status HTTP mais conhecidos são 204, entre eles 404, 500 etc. Tem vários HTTP status. Você pode pesquisar quais são os HTTP status, se você quiser conhecer melhor um pouco sobre isso, que você consegue pegar através do atributo, da propriedade de status.

Basicamente, aqui você pode passar ajax.status, que você vai conseguir visualizar qualquer status da requisição. Então, ele só aquele GD de status 404, ele mostrou status de posse de quadro, ou seja, o arquivo não foi encontrado. Se eu passar ao aqui, ele vai mostrar o status 200, que foi uma requisição OK. Se você vê na aba Net, o status 200 quer dizer OK, significa que a requisição aconteceu com sucesso: 200 OK. E se você coloca qualquer coisa lá que não... não é... que não tem acesso, ele vai dar um 404, dizendo que o arquivo que ele tentou acessar não foi encontrado.

Por enquanto, era isso que eu queria mostrar. Do que a pouca gente vai ver mais algumas coisas sobre como fazer nossas requisições Ajax aqui, como tratar de verdade esses dados, como manipulá-los, como quem pede os dados agora da Record, como que eles vêm pra gente para poder tratar de... Beleza? No próximo vídeo nós vamos ver. Um abraço.
