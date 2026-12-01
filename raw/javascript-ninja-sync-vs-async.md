# Sync vs async: a natureza assíncrona do JavaScript (thread única, bloqueio, event loop e callbacks)

Voltamos com o curso JavaScript Ninja. Eu sou o Fernando Daciuk, que, após a revisão do desafio da semana 20, agora nós vamos conversar um pouco sobre sync e async.

Basicamente, o que é isso? Na semana passada ele conversou sobre eventos, entre eles Taiti, e começamos a falar sobre eventos. A gente vai falar mais sobre eventos em breve, mas antes [de] a gente continuar o assunto sobre eventos, a gente precisa entender como é a natureza assíncrona do JavaScript, e por quê assíncrona, e o que é esse tal de async. Tá bom? Basicamente, como tudo funciona dentro do JavaScript.

## Síncrono

Vou mostrar como exemplo pra vocês um exemplo mais prático. Eu tenho aqui, então, o meu arquivo. A minha index.html, certo? É o meu dia de escrever, como na semana passada, estava na minha vida, que se só estou incluindo aqui um script. Beleza, eu não tenho nada mais. Eu vou colocar o script aqui para criar um script pra você entender o que é o síncrono. Assim, eu vou criar aqui minha IIFE com o use strict.

O que acontece? O que é isso? O que é uma plataforma quando ela roda de forma síncrona? Sincronismo, na verdade, significa quando você tem um evento, ou um comando, ou algo que está acontecendo no teu programa, que acontece um comando após o outro.

Então, por exemplo, se eu colocar aqui o console.log, logo um, console.log, logo eu colocar aqui dois, ou colocar aqui três. Eu sei que, como esses caras, eles, eles executam de forma síncrona, eles vão executar um após o outro. Então a ordem que vai ser mostrado pra mim no console vai ser exatamente essa. Eu vou, eu vou, eu vou ver o número um, ver o número dois, e depois eu vou ver o número três.

Olha só, mostrando no console, que acontece exatamente isso que eu montei ali. É exatamente essa resposta, retorno que eu vou ter. Por quê? Porque o console.log, eu sei que é síncrono, é um comando síncrono.

Então, assim, a maior parte dos comandos no JavaScript funciona de forma síncrona. E o que é a assincronia no JavaScript? Assim, quando nós precisamos trabalhar com eventos, e quando nós precisamos aguardar uma ação do usuário, ou quando nós precisamos fazer um temporizador na tela.

## Uma única thread

Porque é assim: o JavaScript, ele trabalha somente com uma thread, o que significa, significa que, imagina ter um processador. Digamos que ele tenha quatro cores. Num desses cores, o processador está executando o JavaScript. O navegador ali, a, através do navegador, ou com o JavaScript, segue. O que acontece com o JavaScript? Como ele funciona somente em uma única thread, ele não volta em mais uma thread, ele precisará executar os comandos um após o outro. E se tiver um comando que bloqueie, todo o conteúdo, qualquer tipo de ação nessa até aquela, até ficar completamente bloqueada.

Um exemplo disso é, digamos que eu vá, vou te dar um for aqui, só para você ter uma ideia do que acontece. Vou colocar aqui um console.log, um igual a zero, fazer igual, enquanto ele for menor que 10, vai ser bem mais mais, do que primeiro console.log vai ser zero. E o segundo console. Ele logo vai ser aqui dentro, eu vou usar um console.log.

O que acontece? Ele vai primeiro mostrar o zero pra mim, depois ele vai fazer essa iteração do for e vai mostrar os números de 1 a 10, e quando ele finalizar isso aqui, ele vai mostrar o número 11. Isso aqui funciona exatamente dessa forma, como a gente está esperando.

Olha só, ele começou com 0, 1, 2, 3, 4, 5, 6, 7, 8, 9. Aí o i é menor do que 10; quando chegou a ser igual a 10, ele saiu e depois retornou. Então aqui ele não mostrou o 10, porque eu não coloquei ele igual. Se eu colocar aqui: ele for menor igual a 10. Então ele vai mostrar o zero, depois e mostrar os números do modesto, e depois eu mostrar o 11. Você vê que ele mantém a sequência, ele não pula nada. Ele não vai executar o console.log zero depois de mostrar o 11 e depois de fazer um for. Não, ele faz exatamente nessa hora.

## O bloqueio

Onde é que tem um problema nisso aí? Que mora o problema. Quando eu faço, por exemplo, aqui, digamos que eu vou fazer uma iteração com mil itens. Olha só. Quando eu faço uma iteração com mil itens, você percebe que ele demora um pouco mais para executar, pois saiba que ele já demora alguns poucos segundos. Ele, se eu faço uma execução com 10 mil itens, ela, só que acontece: você percebe que ele está fazendo iteração aos poucos, e ele fez que os 10 mil itens, que ele fez aqui iteração com os 10 mil itens e mostrou a música no final.

Mas você percebe o tempo que ele demorou para fazer isso. Ele vai mostrando no console, ele vai mostrando aos poucos no console. Resultado assim, 150. Aos poucos ele vai executando, porque isso é um evento síncrono, ele consome muito do navegador. Olha só. Ele fez toda a iteração, mas ele demorou um bom tempo para fazer toda a iteração com os 10 mil itens, que você percebeu que no console a barra de rolagem, ele só está fazendo mil horas de subida. Aqui você pode ver que isso aqui está travando toda a minha navegação. Olha só como ele fica travado, como ele trava o navegador.

Então você imagina o seguinte: imagina você trabalhando com uma aplicação grande escrito em JavaScript, e você escrever todos os teus métodos há cinco anos. O que acontece quando você faz isso? Você vai bloquear todo o acesso do usuário. Se você, por exemplo, tiver um campo para preencher, ou tiver fazendo qualquer coisa na tela, tiver um preenchimento do que precisar fazer, quando você bloqueia a tela, o usuário não consegue fazer mais nada. Você não consegue fazer, mas você não consegue tomar mais nenhuma ação na tela.

Vou dar um exemplo para vocês mostrando um texto, algo bem simples. Colocar um parágrafo aqui: texto do meu melhor conteúdo do meu parágrafo. Coloquei um texto simples aqui, e ali, que acontece? Vou atualizar a tela. Ele mostrou aqui. Eu vou tentar selecionar, estou tentando selecionar o texto. Você percebe que eu não consigo selecionar o texto, ou não consigo interagir com a página, enquanto não termino aquelas iterações. Você percebeu que só depois que terminou as iterações é que eu consegui fazer a seleção do meu texto.

Olha só de novo. Atualize a tela. Vou tentar selecionar. Ok, ok. Eu não consigo fazer a seleção do texto enquanto ele não termina de fazer aquelas iterações que eu fiz, estava fazendo.

Por que isso acontece? Porque o for é o método síncrono do JavaScript. Ele bloqueia a ação enquanto ele não termina de fazer as iterações. Ele não para, ele não deixa de liberar, ele não libera [a] thread.

## O event loop

Então, o que acontece? Em JavaScript, como o que eu já vi esse tipo de trabalho, então, de forma assíncrona, como eu faço para trabalhar de forma assíncrona? Bom, o JavaScript tem algo chamado tido como, que funcionava mais genericamente como um círculo, já que ele fica rodando numa thread separada. E aqui está a thread principal. Digamos que esse retângulo aqui é a thread principal, que está executando os teus arquivos, está executando o teu site, o formulário para o usuário preencher, aquilo, e esta thread principal.

O que acontece quando você cria um processo síncrono: ele fica executando o método principal, e automaticamente, se esse processo síncrono demora muito tempo, ele vai automaticamente bloquear totalmente e não vai deixar o usuário fazer nada enquanto o processo de não terminar de executar.

Para que serve, então, o event loop do JavaScript? A gente viu que, quando você cria um listener de eventos para algum elemento do DOM, quando você cria um laço de evento, que eu já vi escrito faz, ele simplesmente pega, que ele diz ter exatamente, que ele faz aquilo. Ele pega o listener, ele coloca numa fila. Essa fila, ela fica no ambiente.

Então, o que acontece: esse cara fica girando aqui dentro, numa fila. Na hora em que eles foram adicionados aqui, eles ficam girando nessa segunda thread, e o teu thread principal fica liberada, né? Se isso aqui não acontecesse, o que iria acontecer? Se você criasse, uma, criasse um novo evento, por exemplo, digamos que você, você adicione um novo evento no elemento, você adicionasse um listener, melhor, ele não fosse assíncrona: simplesmente a thread fica bloqueada, a tutela vai ficar bloqueada, bloqueada até que o usuário, ele fizesse alguma ação.

## Eventos e callbacks

Então imagine o seguinte, eu tenho aqui. Digamos que eu vou mostrar o console.log, que console.log no início, console.log no fim, e entre eles eu vou criar, vou colocar um elemento novo no documento mesmo, só para você. Isso para você vetar tal: document. eletrônico terminando com meu ponto de vista. Click, vou colocar dentro de click. Vou fazer executar uma função de callback. Essa função de callback vai mostrar "clicou no documento".

Então, basicamente, o que acontece: se ele vier aqui na minha aplicação, você verá que ele executou até o início, executou o fim, mas ele não executou esse console.log "clicou no documento". Porque quem não executou? Porque, quando ele adicionou o listener de eventos no documento, que esse evento ele falhar por 20 anos, ele está numa segunda thread, separada dessa thread principal que eu estou executando aqui o browser. Eu posso carregar, que o selecionou meu conteúdo e tal, mas que eu não faço clique no documento, era só. Aí sim ele vai mostrar aquele callback. Quantas vezes eu clicar aqui, e quantas vezes ele vai mostrar pra mim que ele começou logo.

Então é isso que está acontecendo aqui. Aquele evento foi jogado aqui numa fila, e 21 e 28 ele ficou ouvindo esse evento, quando o evento dispara, né? Ou quando eu faço a ação naquele evento, nesse caso, o clique no documento, o event loop joga pra minha thread principal aquela função de callback, executa ela, tá?

Então é isso que acontece com os eventos, e com algumas outras coisas que eu vou mostrar pra vocês também daqui a pouco. Mas o evento é assim que acontece. Então você pega algum evento, você colocou [o] listener no evento, ele cai lá nessa segunda thread no evento, ele fica lá rodando, rodando, rodando, rodando, até que você faça a ação do evento, do evento, e o que é o clique, na ação do evento, clique no documento.

Então, quando eu clicar no document, automaticamente o JavaScript pega essa function aqui que eu passei de callback, uma função de com, o que significa callback? Callback, que significa um retorno. Uma função de retorno. Essa função que [a] gente passa aqui, chama, o, chamo a função de callback porque ela é uma função de retorno. Quando eu clicar no link, ou no documento, nesse caso, quando eu clicar no meu documento, essa função aqui vai ser lançado para minha thread principal e vai ser executado, não exatamente na hora em que ela estava declarada, que você vê. Pra você ver que eu coloquei um console.log "início", um console.log "fim", e o console.log "clicou no documento" foi mostrado somente depois que eu cliquei no documento.

Então isso é a natureza async do JavaScript. A gente vai aprender algumas formas melhores de trabalhar com o assincronismo em JavaScript, a gente não deixava que a nossa thread, quando a gente tiver muita informação para tratar, e a gente não tratar diretamente na thread principal, como a gente faz para tratar essa informação aos poucos, como a gente faz para utilizar melhor o uso de JavaScript. Mas é bastante importante você entender isso.

Sempre que você cria um evento, ou qualquer, qualquer tipo de evento assíncrono, o que você cria, a gente vai ver que não é só com o listener no evento, com ela. A gente tem outras formas também de criar eventos assíncronos com o JavaScript. A gente vai ver isso no próximo vídeo, beleza? Um abraço, então. Até lá.
