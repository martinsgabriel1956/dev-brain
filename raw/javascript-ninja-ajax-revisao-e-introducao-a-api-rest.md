# Ajax: revisão e introdução a API REST

Olá, voltamos com um curso JavaScript Ninja, eu sou o Fernando Daciuk, que é bom: não temos previsão para fazer hoje, no caso, porque o nosso desafio agora está sendo feito baseado em cima do nosso desafio final.

Então, se você tiver alguma dúvida, eu estou comentando lá diretamente no desafio. Se eu tiver alguma dúvida, você pode mandar um e-mail sobre os desafios. Se você tiver conseguido fazer show, com algum problema, manda pull request, crio baixo no bloco. Eu vou ajudar você a entender melhor como desenvolver, como desenrolar o projeto final. Do projeto final vai ser individual de cada um. Então eu vou ajudar cada um separadamente.

## Revisão do Ajax

Ok, agora ele vai continuar falando um pouco mais sobre o Ajax. Depois, já que a gente já entrou no assunto, a gente viu algumas coisas sobre Ajax, e a gente vai entrar agora no nosso que ainda não viu.

Então, a gente sabe que Ajax significa Asynchronous JavaScript and XML, mas praticamente não vai trabalhar com isso. XML em alguns momentos podemos trabalhar, mas normalmente nós vamos trabalhar com JSON. Ajax devia ser Ajax no Ajax, mas enfim, a gente vai ver também como... De que forma trabalhar com a condição de que foi melhor trabalhar com isso.

Então, a gente viu nas aulas anteriores sobre Ajax. A gente viu que pra fazer uma requisição Ajax a gente precisa utilizar o objeto do XMLHttpRequest, do objeto do, né, que a gente tem no browser. E pra poder criá-lo, a gente precisa instanciar esse objeto com o objeto XML HTTP. Criar um novo objeto, uma nova instância desse cara, para poder utilizar ele e fazer as nossas requisições, certo?

Após fazer isso, o cliente precisa, para fazer uma requisição, abri[r a] requisição com o método `open`, não utilizando o método, e eu errei, o método que a gente utilizou, o formato. 2. O método GET, que é o método que utiliza para obter informações. Basicamente, basicamente o método que para obter informações. A gente consegue também enviar informações através do GET. Eu vou mostrar depois como é que isso funciona.

Mas você viu quem te indicou o método `open`, a gente passando o método, passando esse verbo, que me chama de verbo para não confundir com o método de objeto do JavaScript. Então, tem um método `open`, vamos chamar o verbo GET. Usando o verbo GET, passo a URL, ele vai requisitar, ele vai consultar só nele e vai trazer para a gente o resultado dessa URL.

Depois a gente faz o `ajax.send` para poder, utilizando esse método, a gente vai enviar a requisição. E depois a gente precisa ouvir sempre no método `onreadystatechange` para saber quando o que a nossa requisição está pronta, quando a nossa requisição ainda não está pronta. Quais são os estados dela. Pra saber os estados, em checa a propriedade `readyState`, que ela vai ser zero se ainda não foi enviada a nossa requisição; ela vai ser um logo após o `open`, que quando a nossa conexão foi aberta. Quando ela tiver como dois, significa que foram os headers da requisição foram recebidos; a gente vai ver se depois também como é que isto aqui funciona na prática. Quando eu tiver em três, significa que está carregando o corpo do request. E quando cheguei em 4, significa que está concluída a nossa requisição.

A gente viu também que a gente tinha alguns status HTTP, que são 200 para ok, 403 para não permitido, 404 não encontrado, 500, né, quando deu algum problema de servidor, etc. Esse status, a gente consegue pegar os estados que vêm do servidor. A gente consegue pegar através da propriedade e `status`.

E para fazer a manipulação de resposta, a gente pode utilizar o `ajax.responseText`, né, que ele vai trazer a resposta em formato de string, ou, se a gente estiver manipulando um XML, a gente pode pegar através de um `responseXML`, que ele vai trazendo um objeto do XML montado pra gente poder trabalhar em cima desse objeto XML.

## Como isso funciona do lado do servidor

Mas como é que tudo isso funciona do lado do servidor? Porque a gente viu que a gente consegue trazer as requisições utilizando o método GET. A gente consegue bater no servidor, ficar ouvindo ali o evento `onreadystatechange`, e a gente consegue pegar as informações que o servidor manda, mas como é que isso funciona lá do lado do servidor? Como é que o servidor envia essas informações para a gente?

Bom, o nosso foco não é o servidor. Nosso foco não é o JavaScript do lado do servidor, e nem uma linguagem de servidor; é a linguagem JavaScript, neste curso específico. Mas eu vou mostrar para vocês um exemplo de uma API REST utilizando Express, o Express JS. A gente vai utilizar o Node do lado do servidor. Obviamente, dá para ver algumas coisas de JavaScript do lado do servidor, mas o nosso foco não vai ser esse exemplo do servidor.

Eu vou mostrar para vocês, tenho uma ideia de como o servidor envia os headers, de como o servidor trata as informações quando a gente manda no front, quando a gente requisita uma informação de fora. Eu vou mostrar para vocês como é que tudo isso funciona e como é fácil você fazer um servidor utilizando o Express.

Você pode, nos exemplos que eu vou mostrar, você pode fazer um servidor próprio seu, se você conhece alguma linguagem de back-end, de PHP, Python. Se você conhece qualquer linguagem de banco, onde você conhece a arquitetura REST, você entende o que é o... Você pode fazer o próprio jogador e usar JavaScript do lado do cliente, do lado do browser, no site, para poder fazer esses requests. Eu vou mostrar aqui uma API REST para ver como é que tudo isso aqui vai funcionar.

Então, vamos lá. Eu tenho aqui o meu terminal aberto. O novo terminal que eu tenho, basicamente, nesse dia tem um diretório JavaScript Ninja exemplos, e aqui eu tenho dois diretórios, que é o front. Eu estive aí abrindo aqui no meu editor, se vê que o STF e aí não tem nada; é o front, que tem aqueles arquivos que a gente já estava usando nas últimas aulas, que é um index, que está em branco aqui, e o mesmo está escrito em branco. Esse aqui vai ser a nossa aplicação de front. Eu acho que aí vai ser a nossa aplicação de back-end.

A gente vai deixar as duas separadas, subir separadas, como se, como se estivesse utilizando essa aplicação de fato em dois servidores diferentes. Eu vou mostrar para vocês como é que tudo vai funcionar dessa [forma]. Eu vou morrer aqui, você acessar aqui o diretório, eu estive aqui. A primeira coisa que vai criar foi um arquivo chamado `index.js`, que é o que vai iniciar a nossa aplicação, e o arquivo... Acredito que esse arquivo diz paraquedismo mod precisa para poder guardar informações dos pacotes dele.

## O que é uma API REST

Então, basicamente assim: arrumei uma explicação rápida sobre o que é API REST, para quem não conhece API, quem não sabe o que é uma API REST. Basicamente, é uma API que você vai utilizar. Imagine uma aplicação de servidor onde ele responde através de um endereço. Ele pode através de rota. Então, a gente vai ver um exemplo aqui, mas só para você entender mais ou menos como é que funciona.

Digamos que você faz uma requisição GET. Lembra aquele exemplo que a gente fez do CEP, onde você acessava uma URL barra CEP e barra o número do CEP? Então você estava pedindo aquele número de CEP, e o servidor pegava aquela informação, aquele número do CEP, e retornava pra você o endereço completo daquele CEP. É mais ou menos isso que é, mais ou menos assim que funciona uma API REST. Então, ela responde através de URLs e através de verbos HTTP.

Por enquanto, só vi o GETzinho. Daqui a pouco vai vir também sobre o POST, o PUT, o DELETE, vai vir sobre outros, outros métodos, outros, outros verbos HTTP. A gente vai ver GET primeiro, vai entender como é que o servidor trata essa requisição que a gente faz com GET. E depois a gente vai ver outras, de outros tipos de verbos, e como o servidor trata também de outros tipos de verbos. Ok.

Basicamente, aqui, como API, é uma API back-end, no caso, que ela vai responder através de um endereço, certo? Então, dependendo da URL que você requisitar, ele vai te dar uma resposta, e dependendo do verbo que você utilizar também, ele vai te dar uma outra resposta. Então, se você utilizar GET com uma URL, ele te traz uma resposta. Se você usar o POST com a mesma URL, ele pode te dar uma resposta diferente. A gente vai ver mais ou menos exemplos disso.

Se você não conhece API, eu recomendo bastante que você estude, que você procure entender o que são as mães e pais que, com conhecimento de Ajax, se quer mostrar para vocês aqui. Se alguém conseguir ter mais ou menos uma ideia de como utilizar o chip de forma correta, e de como talvez montar sua própria, com esse exemplo básico que eu vou passar aqui de back-end utilizando Express, beleza?

## Node.js

Ou então, vamos lá: criar do meu endereço do meu pai aquele dinheiro dentro da web chips. Da primeira coisa que eu vou fazer. Vou fechar aqui o front, que eu não vou fazer nada na minha aplicação informática ainda, estava fazendo meu teste aqui.

Basicamente, o que você precisa ter instalado no teu, na tua máquina para poder fazer funcionar aqui: o Node.js já resolve o problema, só você um %1 Modiano. Se você quiser, você pode instalar o nodemon, sabe que o... Ele é um daemon. Lógico que ele mantém a aplicação sempre rodando. Se você atualizar, ele automaticamente atualiza, derrubou servidores, sobe de novo, para você não precisar, você fica atualizando sozinho. Mas, se você tiver só o Node, você já consegue resolver o problema.

Aí, o comando que você vai utilizar para subir o servidor é `node index.js`, e ele vai subir no nosso servidor. Por enquanto não tem nada, então, obviamente, ele não executou nada de útil. No início lado, como utilizar o Node para testar os nossos códigos e como utilizar o REPL do Node, usando seu comando. Ele abre o REPL, que consegue fazer alguns comandos em JavaScript, e ele traz para a gente um retorno desses comandos.

Agora, quando você tem um arquivo, você consegue utilizar também. Quando você tem um arquivo JavaScript, você consegue executar também o código daquele arquivo utilizando o novo editor. Então, por exemplo, digamos que eu coloque um `console.log` aqui e ali executar `node index.js`, ele vai executar o que tenho naquele `console.log`.

Como a gente vai criar um servidor HTTP, subiu no servidor HTTP para criar nosso, eu achei esse vídeo vai ficar sempre bem... A gente vai ver daqui a pouco mais, e por enquanto, no nosso tempo já acabou por esse vídeo. No próximo vídeo nós vamos, vamos continuar a, e vamos criar então o nosso servidor e ver como é que funciona as requisições Ajax do lado do servidor. Beleza, até o próximo vídeo.
