# Ajax, parte 3: manipulando a resposta com responseText, JSON.parse e responseXML

Olá, voltamos com um curso JavaScript Ninja, eu sou o Fernando Daciuk, que nós estamos vendo sobre Ajax. Agora nós vamos aprender como manipular a resposta da requisição Ajax.

## Quando a requisição está OK

Bom, a gente viu que, quando a nossa requisição está pronta, no caso, quando a nossa requisição termina, ajax.readyState é igual a 4, e o ajax.status é igual a 200. Quando nossa requisição... quando está tudo OK. Eu sei que ele está certo.

A gente vai fazer... vai fazer um if aqui para verificar se o Request [está] OK. Vamos fazer o seguinte: a requisição, que a gente vai manipular [a] resposta, o console.log "Requisição OK". Senão, faz console.log "Deu algum problema". Então, basicamente, é isso aqui que vai acontecer agora.

Quem vai fazer? A gente vai criar esse método isRequestOk, que ele vai verificar o ajax.readyState: se readyState for igual a 4 e ajax.status for igual [a 200], ele vai retornar true; senão, ele vai retornar... posso dizer que deu problema, ainda carregando.

Aqui, duas vezes ele disse que deu problema ou ainda carregando, e depois que só aqui, ou seja, ele carregou normalmente. Então talvez a gente nem precise desse else aqui, só esperar mesmo. A gente pode colocar aqui um console.log "carregando", só pra gente saber que ele está lá. Sei que ele só vai começar a carregar, certo? E depois que é isRequestOk. Beleza, vou tirar esse status daqui, que [não] vai precisar deles.

Então, basicamente, acontece: coloquei um console.log "carregando", o que é o momento de fazer a nossa requisição. Começou do zero, que ele vai começar a carregar. Terminou a requisição, que vai acontecer: ele vai dar "requisição" aqui, se estiver OK. Quando é que ele vai dar OK? Quando readyState for igual a quatro e status for igual a 200. Basicamente, esse é o momento em que a nossa requisição está OK. Sei que ele só vai estar pronta para ser manipulado, e quando você estiver pronta para ser manipulada, a gente vai manipular esse Response através desse responseText.

## responseText e JSON.parse

Então, basicamente, vamos chamar o ajax.responseText. Isso aqui vai me trazer a resposta da requisição. Isso tinha imitando o formato. Então, olha só: a resposta que veio do formato, e sim, como um documento HTML. Eu posso manipular ele como eu quiser.

Eu posso, por exemplo... como um exemplo, imagine uma requisição onde você está recebendo dados de um servidor que responde como JSON. Então eu vou criar aqui no diretório... criar um diretório data, que vai dar onde vai ver esses dados. Vou criar um arquivo chamado data.json, e só vou subir o servidor novamente aqui no diretório data.

Então eu vou pegar esse arquivo data.json e vou colocar que o meu "ok" com o meu JSON. Então eu preciso utilizar aspas, aspas duplas aqui. Por padrão, esse é o formato do JSON. Então ele coloca a propriedade e o valor com aspas duplas para ficar tudo correto. É basicamente buscar, então, essa informação do servidor. Digamos que o servidor responda isso aqui pra gente: message: ok.

E agora [a] gente vai buscar, então, onde vai: a data, barra, a data.json. Vou fazer uma requisição, garanti-la, para a data barra data, só pra poder pegar essas informações. Quando eu abri aqui no browser, tentava fazer um "carregando", "requisição" aqui, ele trouxe pra mim aquele objeto JSON.

Como eu sei que ele é um JSON, eu não posso fazer... eu posso pegar esse cara e manipular ele pra pegar só o valor de message? Como é que eu pego o valor de message? Como eu disse, ele é basicamente um objeto JavaScript. Eu posso utilizar o ajax.responseText. Comecei a estudar, porque ele nada mais é do que... eu já tinha escrito. Olha o que vai acontecer agora: ele diz que é undefined.

Como assim? Ele [é] isso porque quer um default. Quando eu falo isso, porque, na verdade, esse arquivo é o comecinho pra elite. Antes de manipular isso aqui, a gente precisa parsear esses dados. Então a gente vai querer uma variável data aqui, colocar o ajax.responseText, e vamos transformar ele em um objeto JavaScript. Então eu vou dar um parse, usar o objeto lá, o JSON, JSON.parse, para parsear esse JSON aqui, que essa string no formato... Só que o formato do objeto JavaScript, para transformar no objeto. Fazendo isso, eu consigo pegar, manipular ele com um objeto JavaScript mesmo. Se agora funciona? Olha só, agora nós temos a nossa resposta: ok.

Se eu quiser mudar a mensagem aqui para "requisição feita com sucesso", estou a dizer que ele deu a requisição aqui, para a "requisição feita com sucesso". Então conseguimos fazer a nossa requisição. Se eu for vir aqui na minha Net, eu vou ver o que tenho escrito: data.json, certo? Do que ele mandou como application/json. Ele mandou esse recado, ele aqui, como expliquei, que ele diz eu, ou seja, eu consigo manipular esse enredo como um JSON.

## responseXML

Só que nós temos também a opção de manipular de uma outra forma. Que só... você viu que a nossa requisição veio como... ela veio como o texto, e depois nós pegamos essa requisição bem como o texto, porque eu utilizei esse responseText. Por ele ter vindo com mais esse responseText, que a gente manipulou ele passando para isso. Esses dados fazem com que eles viessem... com que ele fosse passado para o objeto.

Mas a forma padrão tinha exposta no Ajax, que teoricamente deveria haver, seria... a gente tem uma ou outra... outra forma de manipular, que seria responseXML, ou responseXML, ele converte a resposta que vem de um documento XML em um documento. Então, por exemplo, se eu tentar pegar aqui a resposta como responseXML, por exemplo, usar o ajax.responseXML aqui. Vou deixar esse responseText, mas aqui eu vou lá, vou mostrar aqui no console. Então eu, que eles são OK, tudo, quebra de linha, e vou mostrar o responseXML.

Então, quando eu tento fazer isso, olha quem disser que acontece: ele vai trazer [null], porque o Request não é um XML. Então você vê aqui o recorte de uma Application, um ponto de Application, o dinheiro, não é o XML. Então, fazer isso, ele [não] vai trazer um XML pra gente.

Como vai fazer isso? Você irá, então, mudar o arquivo XML. Está lá um teste XML, por exemplo, ou data.xml. Você subiu no servidor novamente aqui. Vou editar o meu arquivo data.xml para trazer a minha informação como XML. Então eu vou colocar o cabeçalho do XML, que é um XML. Vou fazer como se fosse mandar o XML mesmo. Vou colocar aqui mais de 100 ml, fechar aqui, até que vou criar uma tag. Aqui o conteúdo, está fechado. Então, basicamente, esse é o arquivo simples do tipo XML, que ele está mandando esse cabeçalho aqui pra dizer que esse arquivo, ele, de fato, é um XML.

Então eu vou agora pegar esse data.xml. Vou fazer a requisição pra ele e vou ver como é que vai unir esses dados. Então, quando eu faço um site lá para XML, ou para algum problema aqui, porque ele tentou parsear para JSON aqui. Vou remover. Então a resposta que ele tentou parsear para JSON... deu o erro, porque o JSON... ele disparou a mesmo, quando o que está manipulando, o que está dizendo: não vamos permitir, que o JSON.parse [está] tentando parsear um responseText que, na verdade, está vindo como XML.

Vou atualizar aqui agora, e ele trouxe como um documento pra mim. Ele trouxe XML aqui como um documento já baixado. Não precisei fazer nada.

Se a gente olhar aqui somente [o] objeto ajax, a gente vai ver que tem várias coisas aqui dentro desse objeto. Tem alguns... alguns eventos aqui, 1074. Tem esse responseText, ou response também, que é o mesmo do responseText. E aqui o responseXML como document, que é aquele nosso arquivo XML que a gente criou.

Só que, se chamar o JSON, para isso ou aquilo, por exemplo, e carrego ele, então o responseXML, ele vem com null. Significa que não é o XML. Ou seja, sempre que você tiver mais exposta como XML, ele vai trazer pra você já parseado como documento, pra você poder manipular. E você pode manipular mais ou menos como você manipula o HTML.

Normalmente, você vai utilizar Ajax para manipular dados de JSON. Dificilmente você vai utilizar para manipular especificamente XML, mas pode ter alguns momentos que você vai precisar fazer isso. Ok? É através do responseXML [que] a gente consegue obter a requisição com os dados em formato XML. Tá bom? Dá pra ser obediente, e vai continuar havendo, então, mais algumas coisas sobre Ajax antes de finalizar a aula de hoje. Beleza? Até o próximo vídeo.
