# Debug, parte 3: desativar breakpoints, step into e step out, a API de console e a palavra debugger

Olá, voltamos com o curso JavaScript Ninja. Eu sou o Fernando Daciuk, que nós estamos aprendendo sobre algumas ferramentas de debug no browser. Vou mostrar para vocês mais algumas coisas agora sobre debug. Basicamente, o que você vai utilizar no teu dia a dia é o breakpoint. Foi algo bastante importante para você utilizar.

## Desativar os breakpoints

Utilizando o mesmo exemplo aqui, colocando os breakpoints na linha 2, 5, 6 e 9. Quando eu atualizar minha página... Digamos que você tenha vários breakpoints, se você quer brincar, pode, por um momento. Tem esse cara aqui que desativa os breakpoints, que é uma blusinha do breakpoint com uma barrinha. Quando você clica nele, ele desativa breakpoints, e quando você passar para o próximo, ele vai simplesmente ignorar todos os breakpoints desta aplicação, está? Aí, se você quiser voltar, você clica nele de novo e ele volta a funcionar normalmente.

Cada vez que você passa... bem. Então você tinha azul: ela passa em breakpoint, preto e branco, pois está a setinha em azul. Passo todas as vezes para o breakpoint, pois é essa setinha que ela passa a linha a linha do que o teu código está executando. Se o teu código passar todo o arquivo nesse momento específico, no teu código passar por aqui, ele vai abrir aqui outro arquivo, como você viu, a qual eu usei. Qual é o tipo de conteúdo que ele abriu? Que é uma extensão do Chrome. Ele abriu no momento específico que ele deveria abrir aqui. Então essa setinha, que esta é a mesma, que é essa aqui. Você também consegue mudar o código... estavam lá.

## Step into e step out

Uma outra coisa legal que dá postar para vocês aqui. Quando você entra aqui na aplicação, por exemplo, quando você entra aqui na aplicação, então entrei aqui no breakpoint, na linha 2. Ele parou aqui na linha 9 e depois ele vai parar na linha 5. Vou tirar aqui o breakpoint 5, da linha 6, só para poder mostrar para você que, como você vai debugar dentro da função, tem... A gente tem essas setinhas aqui, que elas servem pra quê? E quando você... Essa pesquisa que você tinha, a setinha com a bolinha, tinha a bolinha, e essa setinha pra cima, porque estava se sentindo.

Por exemplo, eu coloquei um breakpoint na linha 2, na linha 9. O breakpoint cai da linha 9, ele diz o quê? Eu tenho um console.log, que aqui dentro tem uma função, que tem essa função, o sum. Digamos que você não tenha um breakpoint nessa função, como eu não tenho aqui, mas eu quero entrar dentro dessa função aqui. Como faço pra entrar? Eu parei o meu breakpoint na função para que eu possa entrar nela. Eu simplesmente clico nesse botão, que é step into next function call, ou seja, ele vai entrar na próxima chamada de função, chamada de função que eu tenho, que eu... certo?

Então ele vai entrar na chamada da função. Você clicar aqui, olha só... só voltar aqui para facilitar a visualização, né? Parou aqui no breakpoint, na linha dois, para o número 9. Olha só: clique aqui e ele vai entrar na função sum. Entrou aqui na função sum, porque eu cliquei nesse cara.

Eu quero ver da onde que veio esse breakpoint, a gente tá vendo que ele veio. Eu consigo voltar também, clicando na setinha pra cima, aqui na bolinha que você tinha, pra cima. Ele volta onde você chamou aquele cara. Então assim você consegue ir mudando esse cara. Vê que, na hora de passar pra frente [de] novo, ele já entra aqui no... ele entrou no método específico do Chrome, tá, executando algumas coisas muito loucas aqui dentro, está? Mas basicamente para ter a primeira entrada, a primeira entrada nessa função aqui, você consegue utilizando essa setinha [pra] cima.

Pra fazer alguma coisa errada, às vezes pode ter um bando de navegador ou qualquer outra coisa. Você se perdeu, sentido de debug, como o novo, atualizou tal página e começa a debugar novamente.

Então ele parou na linha 2. Clique aqui para o próximo breakpoint, ele parou na linha 9. Agora eu quero entrar na função sum: setinha pra baixo com bolinha, ele vai entrar na função, e aqui eu consigo visualizar todos os valores desses caras aqui. Consigo visualizar o valor do valor acumulado. Se eu passar aqui pra ir para a próxima linha, ele vai cair aqui, não vai entrar aqui dentro. Como é que eu faço para entrar? Tem que clicar aqui no 6, ou aqui dentro, que tem uma função, como esse, que vai entrar ali.

Na linha 2, passei o próximo, na linha 9. Eu vou entrar na função: clique aqui. Ele entrou na função. Você, aqui também tem uma função. Se eu clicar aqui, ele vai entrar. Então ele entrou aqui. Aqui eu tenho um valor acumulado e o valor do item, beleza? E aí eu posso continuar meus breakpoints. Então ele tinha para baixo, ela vai entrar na próxima chamada de função que tiver, conforme é ali que está parado. O público pode perceber que eu não tenho um breakpoint com isso na linha 6, mas eu posso parar sem utilizar especificamente sobre que pode, é que eu consigo debugar todas as minhas variáveis locais.

Aqui uma lixeira, ou, por exemplo, eu posso verificar se há um número, ou Leiria pop como Lady Gaga, ou como ele deu um nome do tipo. Então consigo visualizar aqui o meu valor. Eu como Lady Gaga, ele vai se chamar certinho. Chamar o Tapioca aqui do item, eu vejo que ele também não. Então, beleza, ele vai fazer essa soma normal, da forma como eu preciso que realmente ele some, porque isso está sendo passado números aqui pra isso. Beleza.

Essa é uma das partes legais de debug que a gente pode fazer no próprio browser.

## A API de console

Outra coisa legal, outra forma que a gente tem de debugar, que a gente já está fazendo há algum tempo, talvez você não percebeu, mas é uma forma de debugar também, é utilizar o console. Console.log: ele vai mostrar pra gente. Ele simplesmente só não vai parar a nossa aplicação em algum momento, mas o console, ele vai mostrar para a gente alguns valores no console. Então eu chamei aqui a função, mas como faço pra saber se ela realmente está... te chamar assim um console. Executar aqui: como é que eu sei que realmente está funcionando? Como é que você realmente está somando? Então, por isso, eu utilizo o console, o controle e o console.

Na verdade, ele não é especificamente dois games, que ele, console, ele é uma parte do browser, do navegador. Se você chamar o console aqui no console, você vai ver que ele é um objeto, né? E ele tem alguns métodos aqui que você consegue... Você consegue visualizar, por exemplo, o que chama aqui console.log... chama aqui dentro do próprio console. Então rodar um console.log no console aqui, ele vai mostrar seu quintal, mostrando somente sua memória aqui. Ele deveria mostrar todos os métodos de console para mim. Vou tentar chamar de fora para ver onde sempre gostei, utilizando tudo esse... não sei o que aconteceu, alguma coisa do Chrome, que ele não está mostrando todos os métodos de console.

Mas, basicamente, o console, ele não tem só o método log. Ele tem vários outros métodos. Eu vou mostrar, a gente vai ver alguns deles que servem para debugar. É uma coisa bastante importante para você entender que você consegue... que essa API de console não é só procurou imitar. Ela existem outros browsers também: no Firefox você consegue ver, nas versões mais recentes do... e no Microsoft Shield também, você deve ter esse objeto console, que você consegue fazer algumas coisas. Tiver vida aqui.

E essa API de console é um objeto do browser, e não é do JavaScript, e principalmente da linguagem de script. Ele é o API do browser que serve pra facilitar pra você buscar o seu código. Só pra você entender essa parte dele.

O legal é que, por exemplo, você pode utilizar o... o preferido, pode ser o Chrome, pode ser o Firefox, está no browser, ele vai ter uma API específica para o console. Você pode debugar. O legal aqui, por exemplo, do Chrome, é que a gente tem o Chrome de todos aqueles Cds revela para outro que não me importo de roubar dentuço, que deve usar essa barrinha, onde você tem o elemento neutro. Você está lá no perfil dos seus favoritos, e o console está além de tudo, e toda essa barra que você consegue fazer depois de ele ter o código, você consegue utilizá-la toda para debugar o teu código, de mudar o código JavaScript, HTML, como CSS também.

Você tem algumas coisas legais aqui na documentação. Então, por exemplo, aqui tem uma opção aqui, usando um console, que mostra pra você algumas coisas legais que você pode utilizar do console, que mostra algumas operações básicas que você pode fazer, como você... como você chamou o console. E aqui tem algumas... tem algumas opções que você pode visualizar.

Então até o comando que ele faz parte da API, que você deixou uma console.clear, que ele vai limpar o console. Então, se for chamar o console.clear, olha só: ele vai limpar o console e vai dizer que o console foi limpo. Se você chamar um console aqui, você consegue ver todas as propriedades do console que você tem. Então eu tenho aqui console: pontuações de E.coli, construtor, de debug, de group, collapsed, de bem estar. Eu falaria assim, inclusive o log aqui, tem várias propriedades. Por falar provavelmente 30min, a gente tem que estar lá. Ele está no limite para as propriedades aqui do console.

## A palavra-chave debugger

É que eu posso utilizar uma outra propriedade legal, e depois a gente consegue utilizar também do console, utilizando uma palavra chamada debugger. Isso aqui não sei se tem algumas versões do Firefox; eu não vi isso aqui funcionando no Firefox. Eu sei que funciona no Chrome e eu sei que funciona com o balde, porque eles têm uma API específica pra fazer debug com essa palavra-chave debugger. Ela não faz parte do JavaScript também, ela é específica do browser.

Mas, se você utilizar essa palavra debugger, [o] que vai acontecer quando tem um código cheio? Ele é como se ele criasse um breakpoint que pra você está exatamente nesse ponto. Então, por exemplo, eu tenho aqui o meu sorriso aberto, ou assim, porque eu não tenho nenhum breakpoint. Executar o meu código: onde estiver aquele debugger, só meu código vai parar.

Então, por exemplo, você não sabe ou você não quer abrir o teu arquivo aqui pra colocar qualquer breakpoint, pois achou chato colocar no breakpoint, pois você pode colocar a palavra debugger aqui no teu código pra você ler, pra ele fazer um breakpoint pra você. A partir daqui você pode continuar debugando normalmente o teu código, como se você tivesse um breakpoint aqui normalmente.

Você, tome cuidado de não esquecer essa palavra debugger aqui quando for utilizar a aplicação em produção, porque isso aqui, quando o usuário tiver navegando no teu site, ele vai parar a aplicação. Normalmente, no Chrome, para quando ele está com o console aberto. Se eu fechar o console e atualizar, ele não para. Mas se eu abrir o console, respectivamente, aqui abriu o console, quando eu atualizar com o console aberto, ele para onde está o teu debugger novamente.

Pode ser que ele não abra com um console habilitado, mas pode ser que ele tenha. Então, preferencialmente, não utilize o tempo de produção. Se utilizar para debugar o teu código, lembre-se, lembre-se de remover o código e não deixar o debugger de lá, porque, quando alguém tiver executando o teu código com o console aberto, o teu código vai parar ali.

Uma outra coisa legal que [a] gente pode ver: como pode medir o tempo dia, a gente pode medir o tempo das nossas aplicações. Quanto tempo demora para rodar uma aplicação, quanto tempo demora para executar um comando, a gente consegue também visualizar isso. Como que faz? Bom, vou mostrar no próximo vídeo. Beleza? Um abraço e até.
