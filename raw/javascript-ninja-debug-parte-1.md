# Debug, parte 1: console, aba Network e breakpoints

Olá, voltamos com o curso JavaScript Ninja. Eu sou o Fernando Daciuk, que posso fazer a revisão do desafio 22. Agora nós vamos dar continuidade à nossa aula 23.

A gente já falou bastante de código até aqui, a gente mostrou bastante coisas novas, a gente já viu bastante coisas novas, a gente ainda vai ver bastante coisas novas. Mas antes que a gente continuar, a ideia [é] entender como debugar nossa aplicação, que é debug, debug: como debugar a nossa aplicação.

Eu vou mostrar pra vocês que isso na prática é bom, porque basicamente é você pegar o teu código e entender o que está acontecendo com ele, entender o que está acontecendo em cada ponto, em cada linha do código, para poder saber quando acontece algum erro, quando acontece algum problema. É bastante importante a gente ter na cabeça essa ideia de saber debugar, buscar saber como utilizar ferramentas para fazer debug, para que a gente possa fazer o sabor da melhor forma possível, resolver os problemas que forem surgindo no dia a dia, no nosso dia a dia.

Enquanto eu estiver escrevendo código JavaScript, está bem? Serve para qualquer outra ferramenta, para qualquer linguagem de programação. Você vai precisar saber debugar essa linguagem para poder entender onde estão os erros. Eu vou mostrar isso na prática pra vocês, porque é tão importante a gente saber debugar, porque é tão importante a gente entender essa parte da linguagem.

## A função sum

Eu tenho aqui o meu HTML, como HTML básico. Aqui tem um JavaScript meio que está inserido aqui no meu HTML. Eu vou aqui no meu main.js, já comecei a escrever um pouco de código JavaScript para a gente poder debugar isso aqui.

Para começar, vou criar uma função chamada myFunction, ou vou fazer... o melhor, vou fazer o mesmo exemplo que fiz na aula, na revisão do desafio, que é o que é uma função soma, uma função chamada sum, que ela vai mostrar aqui. O melhor: ela vai retornar todos os argumentos somados. Array.prototype construídos com do. E aqui na função eu vou passar o valor acumulado, o meu item atual, pode retornar no valor acumulado mais um item.

Então, basicamente, é um console.log aqui, é chamar, por exemplo, essa função. Então ele vai somar todos os meus argumentos. Essa é a ideia, que vai mostrar aqui no console todos os meus argumentos somados. Essa é basicamente a ideia da função sum.

Agora, como faço para saber como ela realmente está funcionando? Como ela funciona? O que está acontecendo a cada iteração, a cada momento? Que terá como saber que cada item está sendo encarado, como saber o valor acumulado aqui? Eu sei, a gente sabe que a função de funciona dessa forma, que o método do reduce: você simplesmente passa uma função de callback, e essa função ela vai ser executada para cada item do passado.

No caso, nós estamos usando, enganando o JavaScript em Python, usando aqui o construtor Array.prototype para poder chamar um método reduce, usando call para chamar o arguments. Como disse desci do meu reduce, para que o arguments seja rei nesse dia como editor do array, eu posso utilizar o método reduce pra ele.

Mas como saber realmente o que está acontecendo aqui dentro, por exemplo, né? Como faço para saber isso?

## Mantenha o console aberto

Bom, a primeira coisa que você tem que saber é manter o console do teu navegador aberto toda a aplicação, toda esta aplicação. Sempre que você tiver desenvolvendo, mantenha o console aberto, porque você vai precisar debugar. Você vai precisar ver o que está acontecendo nos arquivos, você precisa saber tudo [o que] está acontecendo, e tudo o que está acontecendo na aplicação, de tudo o que acontece por trás desta aplicação, você sabe através do console.

Então vamos lá. Eu já mostrei pra você isso, mas eu vou mostrar mais uma vez: que cada resultado no console acaba visto que você loga no console usando o console.log. A cada vez que você loga aqui no console, é que ele mostra. Ele mostra também que, sempre que tem uma mensagem aqui, ele mostra o arquivo onde tem aquela mensagem, dois pontos, a linha onde foi chamado. Então esse 58 aqui está vindo do meu arquivo main.js, da linha nove.

Se eu clicar aqui, você é direcionado para abastecer, abri o meu arquivo main.js, vai abrir um arquivo main.js na linha 9. Ele vai dizer que o que está é a linha nove que está imprimindo pra mim esse valor de 58 que você vê. Quem são esses? Eu posso ver que na linha 9 eu tenho um console.log, que é isso aqui que está imprimindo pra mim o valor de 58.

Como é que eu sei esse valor que está sendo chegado aqui, no valor de 58? Aqui no Chrome e do Firefox também, tem cara de navegador, tem essa forma de debugar. Acabou mostrando o Chrome. Como fazer isso no Firefox? Você também consegue fazer. Você também consegue fazer no meio de uma forma um pouco mais complicado. No Edge da Microsoft, Band, você consegue ter medo de mudar, e pode ser um pouco diferente, mas a ideia principal base é a mesma.

## A aba Network

Então, assim: aqui eu tenho uma lista de todos os meus arquivos, todos meus arquivos que foram baixados. Se você começar aqui pelo elemento, pela aba Elements, aqui você vai ver o que o HTML, certo? Aqui na aba Network que você vai ver tudo o que foi baixado. Então, por exemplo, tudo o que causou, tudo aquilo que foi baixado ou utilizou a banda da rede vai ser colocado aqui.

Eu, por exemplo, carreguei a tela, ele baixou aquilo roxo, no caso meu documento, que é onde eu estou acessando aqui pela porta 9 mil. Baixou o meu JS é assim. JS que é de uma extensão do Chrome; ignore esse cliente. Ele baixou aqui, então sumiu. JS: ele disse que o status é 200, ou seja, o status OK, eu baixei.

Só que a gente vai status HTTP. A gente vai ver um pouco mais sobre isso quando tiver estudando Ajax, mas o que 200 significa: que baixou com sucesso. Foi utilizado o método GET para baixar o arquivo aqui. Ele foi feito uma requisição GET no servidor. O status OK. O tipo dele é um script. Ele foi iniciado no arquivo index, na linha 9, que é o script na linha 9. Aqui o tamanho dele, e que o tempo que ele demora para baixar está aqui. Aqui você consegue ver uma timeline dos momentos em que os arquivos foram baixados, os momentos específicos em que eles foram baixados.

Se você clicar no nome do arquivo, você vai para fechar aqui. Se você clicar aqui na linha do arquivo, você vai ver o preview aqui, o que qualquer outro arquivo está aqui. Tem todos os recursos que foram feitos, um endereço remoto, e várias coisas de rede que você consegue visualizar: o status 200 OK, 404 não encontrado, etc. Aqui é impossível, você consegue visualizar o conteúdo aqui.

## A aba Sources

Basicamente isso, vai utilizar e visualizar os arquivos aqui na Barra da salvação, esses. Você pode esconder que usando essas setinhas aqui: escondeu, mostrar que sabia onde tem um arquivo. Você pode clicar duas vezes aqui no arquivo, foi aberto. Se você estiver carregando muitos arquivos, você clica aqui nessa partida, aperta Ctrl+P, ou Cmd, se tiver no Mac, você pode digitar aqui para abrir algum arquivo, procurar, mais ou menos como funciona no seu bairro. Ele vai abrir pra você o teu arquivo, o conteúdo da cria aqui. Você pode diminuir aqui para facilitar a visualização.

É aí que a gente consegue visualizar o coisas que a gente consegue fazer aqui na aba Sources, que é interessante, [que] a gente vai utilizar para debugar o nosso código.

## Breakpoints

Bom, a gente vai utilizar um esquema chamado breakpoint. Breakpoint é um ponto de parada, para você ver breakpoint. Então é basicamente um ponto de parada, para quem quiser, esse ponto de parada. Esse ponto de parada vai fazer com que o nosso código conduta quando a aplicação estiver fazendo a leitura do nosso código, quando o JavaScript estiver fazendo a leitura do nosso código. A gente consegue parar exatamente nesse ponto.

Então vou colocar um breakpoint na linha 5, clicando em cima da linha. Ele vai colocar a linha 5 em azul também. Quando você faz isso, você cria um breakpoint. Aqui do lado direito você consegue ver: breakpoint incluído. Então eu tenho um breakpoint aqui no main.js, na linha 5. Então ele coloca sempre dois pontos para separar; então aqui está dois pontos cinco. É essa a linha que ele para. Então, quando a minha aplicação chegar nesse ponto aqui, ele vai parar.

Então aqui eu tirei o breakpoint, ela pode ver que ele mesmo removendo aqui no meu iPod. Se eu clicar aqui, ele adicionou um breakpoint nessa linha, o que quer que signifique quando eu não atualizar minha página, só que vai acontecer. Opa! Ele chegou aqui na linha 5 para fazer a leitura da linha 5. Ele fez a leitura e ele deu uma mensagem aqui: pausa, pausa para ver.

Ou seja, significa que ele pausou a minha aplicação. Tá vendo, está rodando aqui, tá vendo que fica rodando aqui, porque ele parou completamente a minha aplicação. Ele não está... ele não está executando, mas ele parou exatamente nesse ponto aqui. E aqui, nesse ponto, eu consigo visualizar várias coisas do meu código, o que está acontecendo aqui.

Por exemplo, eu estou cuidando da minha função sum e eu consigo visualizar o que é, o que é esse momento, o array. O que ele tem esse prototype, o que ele é, o que ele tem aqui. Ele só tem esse que vários métodos do array, que eu consigo visualizar somente passando o mouse em cima. Passou o mouse em cima, se passou por alguns segundos ali, ele vai mostrar essa caixinha em que tem todos os métodos disponíveis pra gente. Vários deles já viu que o método com cara de carregamento do construtor, método entre Apple e Filter, foi ainda que sofre com isso. Lembre-se de que só falei propriedade lei, map, baixei duas do seu site, o reverse, shift, light.

## Call Stack e Scope

Então aqui ele vai mostrar tudo o que tem em específico desse cara aqui. Aqui no Call Stack, ele vai mostrar tudo o que, todos os outros. No caso da pilha de... a pilha de execuções que vão ser feitas, ou que isso está sendo feito nesse momento. Então estou parado aqui na linha, na linha 5. Depois ele vai pular para a linha 9, pois vai pular aqui para a linha 10.

Então ele vai pular daqui da linha 5 direto para a linha 9. Ele não entra aqui na linha 6. A linha 6, ela faz parte de um callback, e o callback não é executado logo depois da linha 5. A linha 5, que ele executa 5 a 6 e 7, é um comando só, porque eu tenho o reduce, e aqui eu tenho a minha função de callback, que ela significa que é um comando só. Logo depois ele vai pular o próximo, manda a linha nove, que ele vai mostrar o console.log, porque ele já vai sair da função, vai finalizar aqui, executando a função fantoche. Essa fala no chão. Essa aí enfia, no caso ele vai fechar aqui.

Então a parada aqui na minha nomeação que eu tenho. Interessante é que você vê que eu tenho essa... sabe o que eu posso ver, de visualizar todas as variáveis que estão no meu escopo no momento em que eu parei o meu breakpoint. Eu, por exemplo, coloquei o breakpoint aqui no 5, e eu tenho um objeto arguments, que é o objeto da função. Vou fechar aqui com destaque para você poder visualizar, fechar o buraco pode também.

Olha só: eu tenho o meu objeto arguments, que são os argumentos passados para a função. Olha só, que foi depois que ele executou o console.log, ele chamou essa função sum, porque ele entrou na função. Isso significa, olha só mais uma coisa: se ele entrou na função sum, significa que ele passou pelo console.log. Ele passou pelo console.log e chamou o sum, executou, aí ele entrou aqui. Daí que ele caiu na linha 5. Então, se ele executou ali, já passou esses caras por parâmetro.

Então eu tenho aqui o parâmetro do zero, né, como o valor que é esse aqui, como o 21, que é esse aqui, o 2 com 32 e o 3 com 4, como você está vendo aqui.

Eu tenho aqui também o this, que é diferente. Ele não está representando o window, porque eu estou usando isso aqui. E eu tenho aqui alguns, alguns, algumas propriedades e métodos globais. Então aquilo que é o Local, que é o Local, é aquilo que eu estou usando dentro da minha função, tudo que está dentro da função que eu possa acessar. É o arguments, que ele não está implícito aqui, mas eu consigo visualizar ele. Eu sei que eu posso usar, tanto que ele está usando ele aqui. E o this, que a gente também não está usando, mas ele está dentro da função, como falha de.

## Avançando linha a linha

E assim ele consegue mudar alguma coisa. Se eu clicar nessa setinha, ele vai passar para a próxima linha do nosso código. A próxima linha, deixar aqui a função. Clicando de novo, ele vai passar no console.log. Clicando mais uma vez, e ele vai fechar. Aí, clicando mais uma vez, ele entrou na abertura da minha filha. E assim ele vai empurrando nosso código. Ele vai passando, e ele tem que passar aqui, descobre que ele abriu, porque é uma extensão do Chrome que ele passou aqui, foi que caiu nesse evento específico, mas pode ignorar isso aqui. Estou sempre que você vai pra isso.

Se você quiser saber linha a linha o que está acontecendo na aplicação, o que está acontecendo, cada comando está acontecendo um depois do outro, você vai clicando aqui nessa setinha, ou apertando F10, ele vai precisar dessa data, ainda vai passando para os próximos, pelos próximos, separamos aqui, até ele sair do debug e não atender mais. Tá bom?

Espero ter ficado claro essa parte, que a gente vai continuar vendo no próximo vídeo, tá? No vídeo agora acabou nosso tempo, a gente vai continuar vendo no próximo as funções de debug do browser. Beleza? Um abraço, até lá.
