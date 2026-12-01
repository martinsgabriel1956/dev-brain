# setTimeout e setInterval: callbacks na fila do event loop, setTimeout recursivo e condição de parada

Olá. Voltamos com o curso JavaScript Ninja. Eu sou o Fernando Daciuk, que é bom, e nós estávamos falando no último vídeo sobre o event loop do JavaScript. Espero que tenha ficado claro essa parte da aventura. Bom, se você não entendeu ainda, mais explico mais uma explicação rápida, tentando mostrar melhor, ou melhor, não vou explicar mas de forma teórica. Vou dar alguns exemplos práticos agora para entender melhor como funciona esse negócio do Lucas e jogar eventos ali na fila do JavaScript.

## setTimeout

Pra mostrar isso pra vocês, eu vou mostrar um cara chamado setTimeout, que é o que vai nos ajudar a criar eventos assíncronos JavaScript. Além de utilizar o Word tiles, então, além disso, ele vai criar eventos para gente, mas o setTimeout, ele vai ajudar a gente também a fazer o Buzz eventos assíncronos, sendo utilizado como temporizador. Então vamos ver como que isso vai funcionar.

O que acontece aqui é o seguinte. Bom, eu tenho aqui na minha index, e aqui eu vou isso para ele foi aqui, que eu não preciso mais dele aqui. A gente tem os consoles logo que vão passar o window e o document, para manter boas práticas que nós vimos na última aula. O rio DOC é o que acontece aqui no blog.

Eu tenho console.log "início" e um console.log "fim". Se eu utilizar a função setTimeout... Na verdade, ele é um método de window. Eu poderia pendurar ele assim, maluco, como o método de treino, como método global, não há necessidade, ou posso chamar direto de setTimeout, dessa forma, que é o setTimeout.

Ele recebe basicamente dois parâmetros: o primeiro é uma função de callback que vai ser executada, e o segundo parâmetro é um tempo em milissegundos. Então, por exemplo, mil milissegundos significa um segundo.

Então, o que acontece depois de iniciar a minha aplicação? Quando ele começar a fazer a leitura do meu código aqui, ele chegará no setTimeout. Um segundo depois de ele fazer a leitura, eu quero aqui dizer que foi isso, que executou setTimeout.

Então isso aqui é para você entender a natureza assíncrona do JavaScript. Dá pra você ver que o JavaScript, ele, ele começa a fazer leitura aqui de uma forma assíncrona. Ele faz a leitura do início. Depois ele faz a leitura do setTimeout, mas ele só vai executar isso aqui depois de um segundo. E depois o segundo. Aí depois ele vai executar esse cara aqui.

Então, pra gente entender como funciona, pra gente ver como o setTimeout tinha um método assíncrona, a gente vai ver como ele vai executar. Então, teoricamente, se um for, por exemplo, ou qualquer outro método síncrono, que fizesse uma leitura síncrona e bloqueasse a nossa thread, o que aconteceria? Ele iria mostrar o início, e esperar um segundo para mostrar essa frase, e depois eu mostrar o fim.

Mas olha só o que acontece aqui. Ele mostra o início, mostra o fim, e depois ele mostra "executou setTimeout". Por que ele mostrou setTimeout depois? Porque ele estava fazendo, ele executou esse código, mostrou o console.log "início", o setTimeout como o método assíncrona. O que ele fez? Ele colocou, o JavaScript pegou esse método aqui, essa, essa função, no caso de callback, nessa função anônima que passou como o primeiro parâmetro ali, percebe que tem Maud, e colocou lá no ambiente, lá naquele ano, naquela segunda thread. Ele fez isso porque o setTimeout uma função e o método que faz o retorno assíncrona.

E eu disse que, após um segundo, ou seja, a ação desse evento, e após um segundo, eu quero que ele execute essa função. Então, dê um segundo depois que o JavaScript fez a leitura de esse código, ele fez a leitura do código e jogou no dia 21 e ficou rodando lá. Um segundo depois, foi 21 e jogou de volta para a thread principal, e devolveu aqui o console.log com a frase "executou setTimeout".

Então isso aqui é pra você entender, pra você ver como funciona essas questões de métodos assíncronos JavaScript. Espero ter ficado claro, é bem claro essa parte aqui, porque vai ser bastante, pois a gente tem que entender isso aqui.

## setInterval

E existem outros métodos que a gente pode trabalhar de forma assíncrona JavaScript, fora com o cálice vivendo fora de tempo. Sim, você vê que o setTimeout, ele executou apenas uma vez. Ele executou apenas uma vez, assim que o nosso código foi lançado; ele executou após um segundo, e acabou.

Tem um outro método chamado setInterval. O setInterval funciona de forma parecida com o setTimeout. A única diferença entre o setInterval e o setTimeout é que o setInterval não para: ele continua infinitamente rodando, e a cada tanto tempo ele fica jogando aquela função de callback. Vamos ver como isso funciona.

Se eu mudar de setTimeout para setInterval, vou mudar aqui também, só para você poder visualizar melhor. Mudei aqui, certinho. E quando ele executar, após um segundo ele vai executar certinho. Só que isso aqui ele fica executando infinitamente, até que ele mande para ela. Só: início, fim, "executou setInterval". E a cada um segundo, a estrela que está incrementando aqui, ele vai, ele vai executando mais uma vez, e mais uma vez, e mais uma vez, até aqui eu vou carregar, ou até cansar dela. O que acontece: cada vez que um evento desse ser adicionado no...

É claro que você tem que tomar muito cuidado, porque se você utilizar isso de forma, por exemplo, vou colocar a cada 100 milissegundos: eu quero que ele coloque essa função de callback no meu estado. E você vai ver que ele vai executar muito mais rápido. Porque quem está executando mais rápido? Porque eu estou dizendo que a cada 100 milissegundos eu quero que o setInterval adicione no meu e 29 aquelas funções callback.

O problema que a gente tem aqui com o setInterval é o set... Que o setInterval, ele vai colocar a cada 100 milissegundos, por exemplo, uma cada vez, a cada tempo te colocar aqui, ele vai colocar essa função aqui dentro do site do evento. Não significa que após exatos 100 milissegundos ela vai executar. Não significa isso; significa que a cada 100 milissegundos eu vou colocar um método desse.

E, assim como a gente viu, não é mentira que ele tem uma fila, né? Ele tem uma fila de eventos, e colocado na fila cada vez que há uma função de callback. Então ela é colocada várias vezes aqui nesse evento, ou nessa fila de eventos. E como você coloca muitas coisas na fila de evento, isso também pode deixar essa aplicação lenta. Olha só.

Então isso quer dizer que eu já coloquei mais de 600 vezes a mesma função de callback para executar no meu event loop. Isso aqui, com o tempo, com certeza pode deixar o teu código mais lento. Eu vou remover aqui, vou dar um reset, não travar no navegador, então sim. Isso aqui não vai travar porque é só um [console].log, eu estou dando um comando básico, um comando simples, que teoricamente não deveria travar do meu navegador, não vai travar o meu browser. Eu vou poder continuar navegando normalmente, vou poder continuar fazendo as ações que eu estava fazendo na minha navegação. Com a diferença que o site tem maldito sentido eu vão pegar a minha função de aqui, jogá-la no mundo dia 29.

## setTimeout recursivo

Qual que é a diferença básica entre o setInterval e o setTimeout? Eu posso fazer o setTimeout de, por exemplo, executar várias vezes repetidas. Posso. Como eu posso fazer isso? Bom, eu vou criar aqui uma variável, um contador, uma counter, porque vai ser zero. Vou fazer um setTimeout, vou chamar uma folha Excel aqui, porque eu quero que cada um segundo ele mostra que o console.log... counter mais mais. Tarde acontece isso, aquilo vai somar ao contratado.

O que eu posso fazer? Eu posso nomear essa função aqui e dizer que eu não me dava esse plano de minha função é, e eu quero dizer que, quando eu entrar aqui no setTimeout, eu vou executar essa função está mim novamente. Isso aqui você vai ver que tem um efeito parecido com o setInterval. Está algo parecido. Você vai entender que não é igual, mas é parecido.

Acontece: setTimeout. Ele vai fazer a leitura em JavaScript, que vai fazer a leitura do meu olho. Vamos pegar essa função e vai jogar no novo. Quando você passar um segundo, ele vai pegar essa função e vai executar essa função. Executada, faz o quê? Mostra no console o counter somando mais um, e executa novamente essa função aqui. Quando ele executar essa função está em mente, ele vai ficar executando infinitamente essa função, e vai executar ela milhões de vezes.

Na verdade, desculpe, sei que é uma forma errada, porque aqui ele vai chamar se sim para a função. Eu, na verdade, vou criar uma função. Na minha função, eu vou chamar o setTimeout, que vai executar o que tema novamente, errado. O segundo é mostrar que o console.log... vou mostrar que o local ter mais counter, porque eu vou criar fora do timer, porque isso também vai ser executado várias vezes. Ele vai ser executado a cada um segundo. Então o counter precisa ficar fora, porque senão ele vai sempre iniciar zerado.

Então o início, counter fora da função timer, está com um valor zero, e após o fim aqui, ou ali, seis meses, tanto faz. Só tenho imóveis aqui para não ficar mais complexo. Após a função, eu vou executar ela. Então aqui eu fiz executem a função, observou que a função da M. Quando eu vou aqui é a função, também vai mostrando no console a palavra timer e o valor do contador somado, e depois de um segundo eu vou pegar e executar novamente a função.

Quando executar a função, e depois o segundo, o que vai acontecer? Vai mostrar no console e vai fazer um novo setTimeout para mais um segundo, e a cada um segundo eu vou mostrar essa mensagem. E vou ver se funciona, executando no browser a relação. Ele vai fazer, a cada um segundo, o meu timer mostrar o valor do counter. Tenho mais um.

Qual que é a diferença básica de fazer isso, de usar um set recursivo, que é recursivo, que recursão? Gente vai vir mais para frente como funciona o esquema de recursão, mas basicamente é o seguinte: você chamar e você fazer com que um método ou uma função chame ela própria. Só que com isso ela tem um problema. Você vê que ele vai ficar executando infinitamente aqui, até que ela recarrega a tela, até que ele saia dela. Ele vai ficar executando sempre, e vai ficar mostrando estar ali até aqui. Ele não tem... Eu não tenho nenhum motivo para eu parar isso aqui. É exatamente o que acontece com o setInterval.

## Parar a função recursiva

Como a gente faz para parar esse cara? Bom, basicamente, eles podem utilizar aqui, ou só comentar aqui para parar. Ele vai executar só uma vez.

O que acontece, como faço para parar, para reparar uma função recursiva? Que eu estou utilizando a função recursiva, que qualquer função recursiva mesmo, quando dentro de uma função eu chamo ela mesma. Se eu chamar assim você está mal, isso aqui vai ficar chamando infinitamente, mais uma vez atrás da outra. Isso aqui não vai ser assim. Se eu não utilizar o setTimeout, ou seja, na mesma thread, a metade vai ficar bloqueada, porque vou chamar milhões de vezes a mesma função, e ele vai ficar assim executando. Se você quiser testar, quiser fazer um teste, pegue uma aba do navegador e faça isso: você vai ver que aquela bonitona dedicada vai travar, vai travar, porque vai chegar uma hora que a thread vai travar. Você não vai mais ter memória suficiente para executar aqueles métodos ali, porque você tem uma função recursiva.

No nosso caso aqui, nós estamos utilizando uma função recursiva dentro de um temporizador, que é o setTimeout. Então, o que acontece: ele vai chamar a função recursiva, a função aqui, a cada um segundo. Como faço para parar isso? Bom.

Uma função recursiva tem duas premissas. Ela precisa de uma condição para parar, porque senão ela vai executar infinitamente. Ela precisa... A primeira coisa é chamar ela mesmo, invocar a si própria, no caso do meter a mão quando está aqui a cada um segundo. A segunda premissa de uma função recursiva é ter alguma forma de parar.

Como [a] gente vai fazer para... A gente pode colocar um if e dizer que o seu conteúdo foi igual a 10, ou for maior 10, por exemplo. Então eu vou dar um jeito na função. Você lembra que na última aula a gente viu sobre o if de uma, de uma única linha? Quando o if tem uma única linha, eu não preciso colocar as chaves.

Então eu estou dizendo: vou mostrar o console.log assim que executar o timer. Eu mostro o console.log com o valor de counter, vai começar do zero. Se o counter for maior que 10, então ele vai, vai dar um jeito ali, sem mostrar nada. Não, como eu já usei ele inteiro aqui, ele vai ignorar você está em mal de altíssima entrar no if. Se ele não entrar no if, o que ele vai fazer? Vai chamar o setTimeout. O tempo vai, depois de um segundo, executar novamente. Então você tem que parar após dez vezes em que ele executar a função.

Vou ver se funciona coisa propuseram: uma, duas, três, quatro, cinco, seis, sete, oito, nove, dez e... Então você vê que ele parou, ou seja, ele entrou nesse britânico e parou de adicioná-la novamente, essa função está aqui, para que ele não executasse mais.

Então, basicamente, é assim que funciona uma função recursiva. Mas para que a gente vai ver também um pouco mais sobre funções recursivas, como utilizar melhor, porque a gente pode utilizar, o que é interessante de utilizar. Mas nesse momento, interessante você saber que você pode utilizar a função em o setTimeout animal, você pode utilizá-lo de forma recursiva para fazê-lo repetir mais uma vez, no lugar do setInterval. Só que você precisa saber que você tem que ter essa avaliação aqui que vai dizer quando uma função recursiva deve parar.

E por que usar o setTimeout no lugar do setInterval? Bom, do nosso tempo, esse vídeo acabou. Vou dizer isso no próximo vídeo, beleza? Um abraço.
