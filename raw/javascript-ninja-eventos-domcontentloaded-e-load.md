# Eventos: a posição dos scripts, DOMContentLoaded e o load do window

Olá. Voltamos com o curso JavaScript Ninja. Eu sou o Fernando Daciuk, que agora quer dar algumas dicas para você sobre eventos. Tá bom?

## A posição dos scripts no HTML importa

A primeira coisa que eu quero dizer [é] que a posição dos scripts no HTML importa. Aí você me pergunta: como assim, posição dos scripts no HTML pode... O que isso tem a ver com o evento? Bom, deixa mostrar pra você, então.

Lembrando que a gente tem aquele nosso código do documento que acabou de criar, que adiciona matéria de texto p no nosso HTML, correto? 4 ou C. A gente tem o nosso HTML, e a gente tirou o nosso script aqui no final, porque que a gente colocou, clique aqui no final. E se alguém... seguinte: pegar esse script, colocá-la no começo, que acontece? Será que vai acontecer se a gente pegar esse nosso script e colocar aqui dentro do head, se atualizar a página? Olha o que vai acontecer.

Ele vai dizer que não pode ler a propriedade appendChild de null. Como assim, appendChild de...? O document.body não existe. Porque é que isso aconteceu? Porque nesse momento aqui o body ainda não foi carregado.

E o que é que acontece com os nossos scripts? Se você vir aqui na página, o [que] acontece: a primeira coisa, quando... como funciona o carregamento? Carregamento acontece sempre de cima para baixo. Então primeiro ele vai carregar logo a tag HTML, e carregar o head, vai carregar tudo no head. Quando ele encontra uma tag de script... Quando o browser, ele encontra uma... quando encontra a tag de script, o que que ele faz? Ele para todo o carregamento da tela, aí ele baixa aquele script, sem aquele script, e o que tiver que ser executado, ele executa. Ou seja, ele ainda não carregou o body, mas já executou aquele nosso código.

Ou seja, esse é o problema que acontece se você coloca o script no topo. Tem como resolver, e já, já eu vou mostrar como. Mas é interessante você entender que, se você colocar um script no topo e você tentar manipular elementos que ainda não existem na tela, antes deles existirem, você vai ter esse erro que a gente teve aqui, que é um TypeError dizendo que o appendChild não... não é uma propriedade. Ou seja, document.body, não existe uma propriedade append ainda, porque document.body é null, e ele ainda não tem essa propriedade. Ou seja, ele não foi carregado ainda, tá? E depois que ele foi carregado, depois que ele foi carregado, aí o nosso script já executou. Aí não adianta mais. Como que a gente faz para resolver esse tipo de problema?

## DOMContentLoaded

Primeira coisa: a gente tem um evento chamado DOMContentLoaded, que é um evento de document, que o document dispara esse evento exatamente no momento em que todo o nosso documento foi carregado. Isso independe de conteúdo interno no HTML, independe de imagem e independe de qualquer coisa que não esteja carregada ainda. Ou seja, ele vai carregar as tags. Ele vai mostrar que ele vai carregando, independente se mais de uma imagem terminou de baixar. Você tem uma imagem gigante lá, ela não terminou de baixar, não interessa. Esse evento vai ser disparado antes da imagem ser carregada, ou antes de qualquer, de qualquer coisa que tenha no meio do teu, do teu HTML ali, ser carregado. Se alguma coisa foi carregada de forma dinâmica no meio do teu HTML, então o DOMContent[Loaded], ele vai disparar antes desse conteúdo ser carregado.

Basicamente, a gente utiliza o DOMContentLoaded quando a gente precisa manipular elementos HTML e a gente não espera que eles estejam prontos mesmo para manipular. Ou seja, eu só preciso que esses elementos existam na tela. Não interessa se já terminou de carregar ou não, entendeu? Então, assim, elementos de texto, assim, ele já vai estar carregado, ele já vai carregar. Mas se você colocar uma imagem, em que daqui a pouco vou mostrar um exemplo, se você colocar uma imagem, a imagem, ela não vai... não vai esperar carregar imagem. Então eu vou mostrar primeiro como é que funciona isso.

Então, basicamente, o que a gente vai fazer: a gente vai pegar esse cara aqui. Vamos criar uma função chamada... ContentLoaded, afterDOMContentLoaded, o que significa que essa função deve ser chamada depois que o DOM tiver sido carregado. Então vou colocar esse código aqui dentro dessa função, e vou criar um evento para o document.

Lembrando aqui: quem está usando várias vezes o document pode adicionar aqui no nosso IIFE, que passa aqui como doc, para que a gente utilize ele de forma local, ao invés de utilizar ele de forma global. A gente pode utilizar somente doc, que vai ser uma referência a esse document aqui.

Então: doc.addEventListener, o evento DOMContentLoaded, e a função que vai executar depois que... quando ele disparar esse evento, vai ser afterDOMContentLoaded, que eu vou passar o false. Então você vai adicionar um event listener no document, exatamente como a gente faz as outras vezes, está adicionando listener de eventos no elemento comum. Da mesma forma [que] um elemento normal, só que o nome do evento, chamado DOMContentLoaded, ele só dispara a partir do document. Ou seja, quando doc estiver pronto, ele vai disparar esse evento daqui pra gente e vai executar essa função. E aí ele vai fazer corretamente o que tem que ser feito. Isso aqui funciona.

Então, lembrando que o nosso script ainda está lá no head. Ele está aqui no head. Então, quando ele executar aquilo ali, que vai acontecer? Agora funciona o nosso texto. Por quê? Porque primeiro ele esperou todo o conteúdo ser carregado, e esperou todo o nosso, nosso... o conteúdo do [DOM] ser carregado, para depois disparar aquele evento. Quando ele dispara o evento, ele executou a função e criou o nosso fragmento que a gente pediu pra ele criar.

## Por que o script no fim do body

Ok? Então, só lembrando que a gente estava usando até agora no body por dois motivos. O primeiro, porque a gente não estava usando o evento DOMContentLoaded. E o segundo, que [se] você deixou o script no head, como eu falei, no HTTP 1, que é o HTTP 1.1, que é utilizado hoje em dia na maioria dos browsers e pela maioria dos servidores, o que acontece: o próprio HTTP 1, ele faz com que, quando existe uma tag de script, e todo o carregamento do body, até que essa tag de script... até que todo o conteúdo daquele script seja baixado, aquele... e aquele conteúdo se apreciado, está dentro do browser, e seja executado o que tiver que ser executado. Ou seja, se o teu script for muito grande, o teu site vai demorar uma cara para carregar, estava de uma, uma década para carregar.

Então, o que você vai fazer? Você vai pegar, como boa prática, manter o teu script lá no final do body, antes do fechamento do body, porque a partir daí ele vai sempre executar depois que o DOM tiver carregado. Independente se tenho mais um grande ou não, ele vai executar sempre depois que o DOM tiver carregado.

## DOMContentLoaded não espera as imagens

Agora eu quero mostrar para vocês o seguinte: eu tenho uma imagem aqui da internet, qualquer. Eu vou direcionar essa imagem aqui. Estou deixá aqui no início para facilitar a visualização. Vou te chamar uma realidade, não é, a minha src. Pensei em ser essa imagem que eu vou dar aqui dentro do body. O alert, porque olha aqui para discussão estado, só escrito DOMContentLoaded, dá pra você poder visualizar que ele vai carregar antes da imagem ser carregada por completo.

Então, contei aqui. Olha só: ele deu a mensagem DOMContentLoaded. Não aparece nenhuma imagem ainda. Quando eu der ok, aí ele vai começar a carregar imagem, para terminar de carregar imagem. Isso significa que aqui, o DOMContentLoaded, ele executa sempre antes de qualquer coisa que tenha sido carregada, até de que já existia.

Olha só: DOMContentLoaded. Se você for aqui, ela me deixou abrir o body em abril. Até que a imagem vai encarregar página, para recarregar a página. A imagem já está aqui, mas ela ainda não está carregada. Aí depois ela vai carregar. Isso significa que o DOMContentLoaded, então ele só vai carregar depois a imagem. Depois que o DOM estiver pronto, independente se tiver milhões de imagens, ele não vai esperar as imagens carregarem.

## O evento load do window

Ah, mas e se eu quiser esperar as imagens carregarem, como é que eu faço? Bom, aí você tem um evento em window chamado load. Esse evento do window, ele vai esperar no primeiro carregamento de qualquer coisa, desde que esse carregamento não seja assíncrona. Qualquer coisa que esteja, que vá carregar, ele vai esperar que tudo aquilo que está dentro do window carregar primeiro, para depois esperar esse evento.

Vamos ver como é que funciona esse evento de load. Então, aqui a gente tem o DOMContentLoaded. Eu vou criar uma outra função aqui. O window load está na função... percebe? afterWindowLoad. Eu vou dar um alert aqui, porque o window load. Eu vou colocar um evento em um window.addEventListener, evento load. A função que vai executar, o window load, vou passar o false aqui no final, ele manter o padrão.

Então, basicamente, que acontece: esse evento de load, ou seja, esse meu leite aqui, é por ter o window. Ele só vai disparar depois que tudo estiver carregado. Eu peguei uma imagem grande para você poder visualizar, para você vê que só vai ser disparado esse evento depois que a imagem tivesse sido carregada. Então, ela só atualiza a página, que ele carregou o DOMContentLoaded. Eu dei ok, ele carregou a imagem, ela está carregando imagem...

Besteira, que eu coloquei com a maiúscula; a função é minúscula. Desculpe. Mas de novo, carreguei aqui a tela de novo. Ele disparou DOMContentLoaded. Ok. Ok, ele carregou a imagem, e depois que ele disparou o window load.

Ou seja, o afterWindow, o comando... o evento load, o window, vai disparar depois que tudo no window tiver carregado. A não ser que você tenha, que você esteja carregando alguma coisa assincronamente; aí não tem como saber se aquilo já foi carregado ou não. Aquilo vai ter que ser manipulado de outra forma. A gente vai ver depois como fazer a manipulação de carregamento de coisas na nossa página de forma assíncrona, ou seja, de forma que não bloqueie o carregamento principal.

Por isso que eu queria mostrar por enquanto. No próximo vídeo, nós vamos continuar vendo algumas coisinhas legais. Beleza? Um abraço. Até lá.
