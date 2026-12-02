# Ajax, parte 4: tratamento de erros com throw e try/catch

Olá, voltamos com o curso JavaScript Ninja, eu sou o Fernando Daciuk, que nós estamos falando sobre Ajax. E agora nós vamos começar um pouquinho sobre a questão de tratamento de erro. Bom, esse é um assunto que nós não vamos entrar muito a fundo, mas é interessante vocês sabem. É interessante você conhecer e entender como é que isso funciona no JavaScript.

## Quando o JavaScript dispara um erro

Então, basicamente, quando [o] JavaScript... quando esta aplicação dá um erro, quando acontece algum erro, o JavaScript dispara esse erro, certo? Um exemplo disso é lá na nossa requisição Ajax.

Atualizar aqui, pegar esse responseText, certo? E o que acontece? Pegar... vou pegar esse responseText que chegou, a ele, para JSON. Eu sei que a resposta é JSON, então vou... vou usar o JSON.parse para parsear. Essa é a resposta para isso, porque eu estou buscando de um ponto JSON. Eu sei que esse ponto JSON retorna pra mim um objeto de JavaScript, que é, na verdade, um JSON, só tem o formato de um objeto, digamos, JavaScript. Então eu consigo parsear ele, destruindo o objeto JavaScript, utilizando JSON.parse. Se eu fizer isso aqui, JSON, ele vai trazer o objeto, que eu posso utilizar aqui o .message, para trazer pra mim somente a mensagem. Beleza? Até aqui, tudo certo.

Que eu, por exemplo... se eu, por exemplo, ao invés da requisição chamar o data.xml, e tentar parsear o data.xml para JSON, o que é que vai acontecer aí? O que acontece? Data de edição, o JSON.parse... era só clicar aqui para abrir, e clicar aqui no main, na linha onde deu erro. Ele vai dizer que o JSON.parse não conseguiu parsear o responseText, porque esse responseText é um... e um JSON isso. Ele vai dizer que tem um token que não é esperado, "Unexpected token", ou seja, que token? Finalzinho aqui: é o primeiro sinal de abertura aqui do XML, que ele não conseguiu parsear isso para JSON.

Então o JSON.parse não conseguiu parsear para JSON porque isso não é um JSON. Quando ele não consegue parseá-lo, e o que ele faz? Ele dispara um erro. Então ele disparou um erro de sintaxe, um SyntaxError. Então você pode ver aqui o erro de sintaxe. Então aqui dá uma dica de que tipo de erro está acontecendo. Então, quando você tenta... quando você clica no erro, que você já tem mais ou menos uma noção do tipo de erro que é, aquele está dizendo que é um erro.

## throw new Error

E como é que você pode disparar um erro [em] JavaScript? Você consegue disparar um erro, digamos assim. Vou retornar aqui, fazer um vídeo desse cara aqui. O melhor que vou fazer: vou comentar a escolha múltipla. Depois eu vou disparar um erro, que não é o... melhor, vou deixar que, ao invés de dar o console.log, eu vou disparar um erro, que cometeu o erro.

Eu dou um... usando a palavra-chave throw, que vai disparar o erro. Aqui é como se fosse um retorno aqui, mas se ele serve para disparar. Eu vou usar new Error, eu não... vou colocar uma mensagem de erro. Então o objeto [Error] é o objeto [de] JavaScript que está ali, te disse, parecido com o throw, que ele vai criar um novo objeto de erro e vai passar a mensagem. Se eu fizer isso, quando terminar essa requisição, que ele deve fazer, ele vai disparar, então, o erro: "Mensagem em dia".

Da mesma forma, se fosse um erro de sintaxe, eu poderia utilizá-lo. Eu acho que ele disse para ele um erro de sintaxe. E assim existem alguns outros tipos de erro também que podem disparar. E aqui ele vai dar uma dica dizendo hoje que deu erro. Então, assim, essa é uma das formas de disparar erros no JavaScript.

## try/catch

Como quem te captura esses erros, para não deixar mostrar para o usuário esses erros? A gente pode utilizar o try/catch, que é o try... do catch. Ele vai tentar fazer alguma coisa; se ele não conseguir, o catch... caso ele tentasse, não conseguiu. Essa... dentro dessa tentativa, então, ele vai tentar, e disse, ele vai cair na cláusula catch, para resolver o problema do erro.

Então, por exemplo, imagina, como vai disparar esse erro de sintaxe aqui, ou muito para um erro normal, como aqui, aqui, qualquer. Eu vou fazer o seguinte: vou utilizar [a] cláusula [try], que é como se fosse um if. Basicamente, você vai fazer... ele vai tentar resolver isso aqui. Como eu estou disparando um erro, isso aqui vai sempre disparar um erro. Quando dá um erro, o que acontece? Ele cai... ele cai sempre na cláusula catch, e aqui ele diz qual foi o erro que deu. Para retornar, como isto, ao invés de retornar, como eu vou dar um console.log, alguém que tivesse, que vai ser o nosso objeto de erro.

Então, o que acontece? Forçando o try/catch, o throw, ele vai tentar executar. Quando tem uma cláusula [try], ele tenta executar o código que está aqui dentro. Se esse código disparar qualquer tipo de erro, ele pega esse erro, como ele manda, como vende para o console. Ele manda esse objeto direto, no caso, para o catch, para que não dispare o erro aqui no browser do usuário, como dados para daqui, porque isso aqui pode parar a execução do código do usuário. Tal pode não carregar por completo quando ele dispara um erro. Então você utiliza o try/catch para não deixar com que o teu rode... para fazer isso aquilo.

Que vai acontecer quando vai carregar aqui? Ali, o que ele vai fazer: está vendo que agora ele não disparou um erro. Ele simplesmente deu uma mensagem de erro aqui. Ele deu uma mensagem, a mensagem dizendo... ele mostrou o objeto Error, mas ele não mostrou como erro mesmo a mensagem. Ele só mostra como o objeto, com uma mensagem, que ele caiu no catch. Ele não... não deu. Ele pegou esse erro aqui e jogou pra esse objeto, que está aqui passando como parâmetro do catch.

## try/catch para o JSON.parse

Então, basicamente, isso que vai acontecer. Então, porque eu explico tudo isso? Porque, basicamente, o que vai acontecer: se eu tentar fazer uma requisição, eu posso criar aqui uma variável response, que vai ficar em branco. Eu posso fazer o seguinte: eu posso tentar fazer essa variável receber o valor do JSON.parse do responseText. Se, por acaso, ele conseguir pegar o valor do responseText, está tudo certo. Se ele conseguir pegar o valor desse responseText, tudo certo. Se não, o que eu vou fazer? Eu vou fazer com que response, ele receba o próprio ajax.responseText, que ele vai mandar como [está], desde então.

Primeiro, que ele vai fazer: ele vai verificar o try/catch. Então ele pega o response, a variável que eu queria aqui em cima, e eu tento parsear ele. Eu tento parsear ele pra JSON. Se, por acaso, a resposta não for JSON, ele vai parar num erro. Ao invés de mostrar para o usuário o erro, ele vai cair na cláusula catch. E na cláusula catch, eu simplesmente passo esse responseText direto aqui para... por vezes, posso vir aqui no final, posso manipular o response como eu quiser. Posso mostrar a resposta aqui.

Então, você não conseguiu manipular ele como JSON, ele vai trazer pra mim, então, como pouco mais indicado... vai trazer o programa de post, como esse tipo. Ok? Você vai chamar aquele JSON, só que você vai ver que ele vai conseguir parsear normalmente. Ele vai trazer um bilhetinho pra mim, porque ele caiu no try e não respondeu nenhum erro. Então ele não entra no catch, ele simplesmente ignora o que a gente passa direto.

Como ele entrou? Foi quando a gente tentou com o XML. Ele entrou no catch e gerou um erro. Isso aqui disparou um erro, porque o JSON.parse não consegue parsear para objeto JSON o XML. Então ele caiu aqui no catch. Eu não... eu não disparou. Eu simplesmente atribuo o responseText, e o responseText resolve o problema. Aqui a gente consegue resolver esse problema trazendo, então, o próprio XML, como mais tinha aqui, para manipular da forma como quiser, [como] a gente precisar manipular. Beleza?

## Erros no MDN e o que vem pela frente

Era isso que eu queria mostrar para você, usar o que a gente não tinha visto durante o curso ainda, que era tratamento [de erros], digamos, em JavaScript, né? Isso é importante. Talvez em JavaScript no browser a gente não vai utilizar muito isso. Estava sendo bem pouco uso de algo que vai lançar, assim. Talvez a gente utilize isso mais do lado do back-end. Acho que isso seria um curso específico de Node, que a gente iria ver, não caberia para esse curso de JavaScript aqui no browser. Mas é interessante você conhecer os tipos de erro.

Se você quiser, você pode dar uma olhadinha no repositório lá no... na página da MDN, em que você vai ver. E procure por erros no MDN, que você vai ver os tipos de erro que tem [em] JavaScript, em termos de sintaxe. Esse erro comum tem vários outros tipos de erro. Lá você pode visualizar vários tipos de exceções também que você pode usar.

Então era isso que eu queria mostrar para vocês como tratamento de erro. O desafio da semana 28 já está lançado, da baixa do lado de TI também, já sabe. Se tiver alguma dúvida, mande um e-mail para mim, comentá-la no teu post, continua lá, me manda, eu abro mais cedo para comentar, que eu vou responder você aí. Vou tentar ajudar você a entender o teu problema. Ok?

Se eu queria mostrar para vocês essa semana. Na semana que vem, nós vamos ver mais algumas coisas sobre ele, já que vamos entrar em mais alguns assuntos um pouco mais avançados agora da linguagem. Finalizando aqui, finalizando, pode, nos custos das duas últimas aulas do nosso curso, que são as próximas aulas. A gente vai entrar [em] alguns assuntos mais avançados: modularização de código, está com design patterns e testes. Ok? Vamos aprender a testar e fazer as nossas aplicações testadas. Beleza? Era isso que eu queria mostrar para vocês. Um grande abraço, uma ótima semana pra vocês.
