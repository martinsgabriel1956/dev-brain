# Debug, parte 2: continuar, ordem dos breakpoints, o reduce passo a passo e o console no escopo local

Olá. Voltamos com o curso JavaScript Ninja. Eu sou o Fernando Daciuk, que nós estamos aprendendo a debugar nosso código.

Bom saber que o browser... O browser, portanto, nessa mensagem, que eu não quero que ela mostre agora, não interessa pra mim isso aqui agora. Então vou dar um show pra ele não mostrar mais.

## Continuar a execução

Então vamos lá. A gente estava vendo que, quando a gente atualiza aqui, a gente consegue parar de lembrar que ele disse dia. Ele para toda a nossa aplicação e não executa nada enquanto a gente não termina com esse debug. Como é que eu faço pra sair do debug, pra si próprio um pouco banco? Eu clico na setinha em azul ou aperto F8. Ele vai para o próximo ponto. Bem, como eu não tenho mais nenhum ponto de debug, ele simplesmente sai da aplicação.

## A ordem dos breakpoints

Se eu colocar um debug aqui na minha linha nove, no console.log, você vai visualizar o seguinte: ele passa pela linha 9 antes de passar pela linha 5, que é o que eu tinha falado lá atrás. Porque quem faz isso, que ele passe na linha 9 sem passar pela linha 5? Porque, na verdade, ele passa a primeira pela linha. Vou dar um continuar aqui, ou ele vai passar pela linha 5. Quando vão continuar de novo, ele vai seguir em frente.

Vou atualizar para você visualizar: um breakpoint na linha 1, o breakpoint na linha 5, um breakpoint na linha nove. Se atualizar aqui, olhe que não vai acontecer. Ele parou aqui. Ele executou a minha função, parou aqui no final. Eu tenho um breakpoint na linha, que ele está dizendo onde ele tem 20 pontos. Ele não parou na linha 1 porque é o início de função. Então vou colocá-lo aqui na linha 2. Vou continuar aqui só para você poder visualizar. Como é o início de função, não vou mentir, não para estar, porque ele, quando ele vai iniciar, sempre na linha que ele parar significa que ele executou a linha anterior.

Então, por exemplo, quando ele parar na linha, significa que ele entrou aqui. Ele já executou a linha de cima. Ele parou aqui, mas não executou ainda. Ou seja, quando ele clicar aqui para atualizar, o áudio, ele pode na linha 2. Significa que ele entrou na função, mas ele ainda não executou essa linha 2.

Aí, se eu passar aqui, aparece uma linha que ele vai executar, e olha só: se vê que ele pulou a função. Só que posso colocar a bolinha que ele tiver, que eu não consigo. Quando eu peguei na função que ele vai executar, é sempre uma função, sempre uma linha em branco, eu também não consigo colocar. Somente em linhas que tenham alguma coisa. Ele vai passar para a linha 9 para executar o console.log, vai executar a função.

## O reduce passo a passo

Quando eu executar a função sum, ele vai fazer, ele vai cair dentro da função, certo? Aqui no meu breakpoint da linha 5 está caindo, meu breakpoint, e é assim que eu consigo visualizar tudo o que está em escopo, todas as minhas variáveis.

Aí, se eu colocar um breakpoint na linha 6, olha só o que vai acontecer quando eu passar aqui. Ele caiu aqui na linha 6, e eu posso ver os valores exatos a cada momento que ele entrou aqui na função. Então você vê que aquilo já mostra que o valor acumulado é igual [a 1], o valor do item é igual a 21. Então você vê que ele pegou os primeiros itens aqui.

Então você lembra que tinha conversado com o reduce: quando ele pega, quando ele tem um array e você não passa um valor padrão para ele, que aqui no final você passou um valor padrão pra ele... Quando você não passa esse valor, acontece que ele utiliza os dois primeiros itens do array: faz o primeiro seu valor acumulado e o segundo seu valor do item, e daí ele faz alguma coisa com esses dois valores. Como a gente não passou nenhum valor aqui, ele fez isso: ele pegou e pegou o 21, e aqui o que ele fez: ao acumular é o item 21.

Se ele passava próximo à linha, ele vai cair aqui, dizer que ele deixou passar em branco. Pois olha aqui que vai acontecer: ele já alterou os valores. De valor acumulado agora é 22 e o valor do item é 32. Mas eu não tenho o 22 aqui, porque eu 22 sei que ele já somou esses valores, e o retorno dele vai para o valor acumulado, como a gente já viu nas aulas anteriores. Então ele somou todo o valor acumulado mais o valor do item atual. Então o valor do item era 21 e o valor acumulado era 1. Ele somou isso aqui, virou 22. Olha só: o valor acumulado agora é 22, e o valor do item, então, é o próximo item da lista, que é o 32.

Então o que é que ele vai fazer aqui? Pegar um valor acumulado, que é no modo aqui é 22, e somar com o valor do item, que é 32. Clicando aqui para passar para o próximo passo, a partir dali ele entrou aqui de volta para vendê-lo novamente aqui. E agora o valor acumulado é 54, que ele já somou mais 21, 32, 54, e agora vai somar com o último item, que é 4. Você pode passar o mouse aqui para poder visualizar aqui: o acumulado é 54 e o valor do item é 4.

Andando aqui, ele não entra mais; ele já cai no final da função, só porque ele já fez o retorno. Cai aqui nessa chamada do console.log. Agora ele entrou no início da função e executou a função, vai cair nesse troço de novo, que não era pra ter caído. E aqui ele finalizou o nosso código e vai mostrando o console aquele valor que tinham mostrado, que o valor somado de todos, de todos os valores, estava.

O interessante aqui de vocês, de você, é como os breakpoints: você consegue parar em pontos específicos da tua aplicação para entender o que está acontecendo em cada site. Então, por exemplo, aqui a gente não sabe o que tá acontecendo aqui dentro. Vejamos o que ele faz por conta própria, sem interação; ele faz por conta própria essa passagem de valores. E os breakpoints, eles vão ajudar a gente bastante em entender esses casos.

## O console no escopo do breakpoint

Outro ponto interessante: vou colocar de novo os breakpoints aqui e vou atualizar. Outro ponto interessante é: quando eu estou parado no debug, eu consigo clicar aqui e, apertando Esc, ele abre aqui pra mim o console dá. Quando ele abre o console e eu tenho acesso a todas as variáveis globais, obviamente, como já tinha fora do console, mas eu tinha também acesso às variáveis locais.

Então era só... eu vou sair do debug. Isso é pra você poder entender que tô falando: está saindo do debug, debug não tem mais tempo na tela. Meu console já está aqui em 58, e eu vou tentar pegar o valor de Leiria. Ela só está dizendo que como Leiria, isso te falei, porque como o Leiria está aqui dentro do meu método, no reduce, sete, minha função de callback doidos. Como que eu faço, então, pra saber usar o método, como de fazer alguma coisa pra ele usando aqui o console? Como faço isso?

Eu posso simplesmente ativar o modo debug e, quando eu chegar nesse cara... Olha só, aqui eu entrei aqui, ele não executou essa linha. Então eu ainda não tenho que me lembre. Agora entrei aqui, eu entrei na salinha, quer dizer que ele executou, e disse: isso está parado aqui, mas não executou aqui a linha 6 ainda, tá? Mas aqui eu já tenho o valor de que eu me lembre, que o valor é de 21. Eu posso, eu tenho acesso a todas as variáveis locais aqui no console. Se eu chamar aqui Moleira, olha só, ele já vai ter acesso ao valor dela. O valor do item está temporariamente até que ele saia desse ponto.

Se eu sair do debug, vou ter que aqui adivinhar o valor acumulado, que ele sempre vai mudando. Ora, eu tenho acesso a ele aqui, há valor de 54, e o valor tem agora quatro. Então, para você ver que ele tem acesso a todas essas variáveis locais, até que ele não utilize mais. Aqui eu já não tenho mais nada que eu me lembre. Se eu tentar chamar ele aqui, já vai dizer que... vai aumentar um pouquinho para você ver. Você pegar aqui o goleiro Felipe aqui, porque o goleiro pode estar na linha 9, na linha do console. Olhe que o goleiro já não existe mais aqui. Ele só existe aqui dentro dessa função, porque ele é local; só existe aqui dentro.

Então você vê aqui, como o breakpoint está fora, a parada aqui está fora, eu não consigo acessar esses valores. Mas se eu continuar aqui, você pode vir aqui. Eu não vou conseguir, mas você sabe o valor de um goleiro, porque ele não está mais disponível pra mim. Ele só está disponível... mas só está disponível quando eu estou parado lá com o breakpoint.

## Limpar o console

O local vai ser muito bacana. Apertando novamente, eu escondo o console, porque eu não posso ficar pensando essa aqui, que é essa que mostra console, de console. Mostra o console e, depois de consultar a parte do Esc, ele mostra a parte elétrica que eles estão mostrando aqui. Eu posso clicar aqui, que ele vai limpar o console, ou apertar o Ctrl... Ele também é o Ctrl, ele implicava fazer vários comandos aqui, é um Ctrl do console. Se estiver numa linha que eu tenho o Ctrl, ele limpa ali.

Então, basicamente, era isso [que] eu queria mostrar pra vocês aqui nessa parte específica dos breakpoints. Está tudo bem, que a gente vai ter bastante uso pra gente pra isso, pra você poder entender o que está acontecendo no teu código, pra você saber de fato quais são os valores das variáveis. Isso vai ser bastante importante você utilizar a partir daqui. Você vai acontecer, você vai conseguir utilizar de forma bem prática, utilizar o debugger do browser, que ele vai facilitar bastante pra você debugar e entender o que está acontecendo no teu código em momentos específicos ali. Beleza?

Por isso eu queria mostrar pra vocês, que por enquanto está... próximo vídeo. No próximo vídeo a gente vai continuar vendo mais algumas coisinhas legais de [debug]. Beleza? Era esse [que] eu queria mostrar pra vocês. Um abraço e até o próximo vídeo.
