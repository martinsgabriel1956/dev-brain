# Regex, parte 3

Olá, lá, voltamos com um curso em JavaScript Ninja. Eu sou o Fernando Daciuk, e nós estamos falando sobre expressões regulares.

## A tabela Unicode

Bom, a gente ouviu sobre o método match, né? Eu falei pra você sobre a tabela Unicode, e agora a gente vai ver o que é essa tabela Unicode, para quem quer acertar.

Então, basicamente, eu vou mostrar pra vocês a tabela de coisas pra, está, essa tabela Unicode, com uma representação básica dela. Está aqui, está apaixonada. Eu disse que a primeira página é essa, que é a sequência de caracteres da tabela Unicode.

Para você entender ela, que acontece? A gente viu que sempre que a gente faz um match utilizando a lista, a lista de caracteres aqui, a classe, as classes de caracteres, isso aqui representa um único caractere, certo? Então, por exemplo, eu posso representar dentro daquilo a, b, c, d, e, f, g. Exemplo: ele fez 211 matches. Ele achou todas as letras de até Z, mas eu poderia fazer isso aqui: até já era de até hoje, e ele vai fazer os 211 matches do mesmo jeito.

Mas o que é que tem entre o ar e o jeito com esse intervalo? A gente sabe que, alfabeticamente falando, no meio tem o b, c, d, e, f, né? Ela manda mesma coisa que eu utilizar o b, c, d, e, f, certo? E quando eu quero utilizar, por exemplo, do até o z, vou fazer a letra sim z. Ele vai pegar todas as letras minúsculas. Se eu quiser as letras maiúsculas: a maiúscula até Z maiúscula. Ou seja, ele vai pegar todas as letras de intervalo do A maiúsculo ao minúsculo. E se eu quiser pegar todas as letras, tanto maiúsculas e minúsculas, eu posso. Isso aqui está basicamente indo até o z.

## Por que não usar A-z

A meu ver, você me pergunta: "mas esse intervalo de Amarildo fazer maiúscula e você está pegando tanto lá maiúsculo até os minutos com o, por que que eu não posso fazer, por exemplo, esse aqui, do A maiúsculo até z minúsculo?". Porque, se você fizer isso, você vai estar pegando caracteres que você não quer. Como assim?

Olha só, isso aqui é o intervalo da letra maiúscula até a letra z minúsculo na tabela Unicode. Sei te olhar aqui na tabela, onde o Amarildo está aqui, certo? O intervalo do até o Z maiúsculo tem todas as letras do alfabeto: essa linha, essa linha, essa linha, até aqui, está. Então, daqui até aqui, eu tenho todas as letras do até o Z. Se eu quiser apegado a minúsculo até z minúsculo, eu tenho que pegar essas três. Aí eu pulo para a próxima página: essa linha inteira, essa linha inteira, até o z. Ou seja, só letras.

Agora, se eu pegar do A maiúsculo até o z minúsculo, ele vai pegar todas as letras, inclusive esses caras aqui que estão entre os E maiúsculo e minúsculo, que é o abre colchetes, a barra invertida, o fecha com, o sinal de circunflexo, underline e a crase, tá? Então, se eu colocar o intervalo, no intervalo dessa forma, que dou a maiúscula até o z minúsculo, eles estão dizendo que eu quero pegar inclusive esses caracteres aqui, tá? Até o z minúsculo aqui, tá?

Ou seja, intervalos: que você quiser pegar só a letra, você tem que utilizar a maiúscula até o Z maiúsculo, [a] minúscula até z minúsculo. Estado. E se você quiser pegar números também, do zero ao 9. Isso aqui você pode substituir por barra d, que é a mesma coisa: 608 matches e 09, 608 matches também.

## Barra w e o escape

E se você quiser inclusive substituir tudo isso, que você quiser pegar todos os caracteres alfanuméricos, você pode utilizar o barra w. Vai pegar todos os caracteres alfanuméricos citados, inclusive vai casar com a escola. Olha só com quem andas. No final do meu texto, ela só não está casando com o quarto homem. Ou seja, ele vai casar com todos os caracteres alfanuméricos, inclusive eu não escolhi.

Se eu quiser casar outro caractere, traço, por exemplo, eu posso botar outra assim no final, pois quem não casou? Esse traço aqui no final, porque eu traço, ele vai representar aquele beijo de caracteres, do até os dedos era até o 9. Então eu preciso escapá-lo pra utilizar aqui nesse caso. Na verdade, esse é um outro, é outro caractere, não é exatamente esse traço aqui. Então eu posso utilizar que, na verdade, esse cara, olha só, utiliza esse traço aqui. Ele consegue casar com esse traço, que é o mesmo caractere que eu fiz agora, que eu copiei, colei. Agora, não é o mesmo traço que eu tenho no meu teclado aqui, tá? Então você vê aqui: são dois traços. Referentes ao tamanho da Ideli que teve que muda dando conta do outro tipo, dizer que você consegue visualizar: o tamanho deles muda.

Ou seja, sempre que você tiver em dúvida de algum caractere, você pode escapar dele pra ter certeza que vai pegar. Não tem problema nenhum escapar, a não ser algumas letras que têm algum escape especial ali, que você está, pode dar problema. Mas você pode, novamente, escapar qualquer caractere que, se você tiver dúvida, você pode escapar, que não vai ter problema. Então, basicamente, isso aqui de casa com todas as letras maiúsculas e minúsculas, todos os números, quando a escória é esse traço esquisito, aquele que estava nesse texto. Beleza.

## replace com regex e a flag g

Bom, a gente viu que o método até agora não teve um uso muito legal pra gente, mais básico. Mas [a] gente vai ver, a gente vai conversar ainda mais bastante sobre expressões regulares, que ela tem bastante coisa pra gente. Não vai ver tudo, mas [a] gente vai ver algumas outras coisinhas de expressões regulares. Por enquanto, nessa hora, vai ser só o básico mesmo, pra você entender, [a] gente fazer alguns matches.

Que, sim, a gente vai ver que [a] gente consegue utilizar o regex também com o método replace. Como assim, com o replace? Bom, vou fazer alguns testes aqui. Vou voltar aqui para o navegador. Eu tenho aqui o meu texto, é aquele mesmo texto que eu tinha, certo? E digamos que eu queria fazer um replace de todos os d, do D aqui. Vou fazer um .replace, eu vou fazer d. Era tipo D maiúsculo. Era só, ele substituiu só o primeiro, porque o replace, ele funciona assim: ele substitui somente o primeiro. O primeiro tem casado, então ele encontrou o primeiro, substituiu, acabou, parou por aqui.

Como só quem consegue utilizar no replace, se Injection está no primeiro parâmetro, sei utilizar uma regex ao invés de uma string. Utilizar o d e mandar: quando ele encontrar o d, ele é substituído por D. Olha só, querendo fazer. Na verdade, ele vai fazer a mesma coisa, mas olha só: ele substitui tamanho e não substitui os outros, porque eu estou utilizando a regex. Por padrão, uma só casa com um único resultado, como ele comete. Se eu quiser casar com mais do que tem, que fazer? Utilizar flag global. Quando eu fizer isso, o que vai acontecer? Olha só: mudei completamente o comportamento do replace. Agora ele faz replace de todos os itens.

Olha só, a partir daqui a gente consegue visualizar que [a] gente consegue fazer outras milhões de coisas legais com isso aqui. Isso aqui é uma das formas da gente, da gente mudar. Por exemplo, eu quero lá que ele seja trocado por, vão colocar um pedacinho pra cima dele. É isso que ele vai fazer: ele vai substituir essa aí, todos os itens que ele achar dessa rede. Por isso ficar aqui, está.

## Grupos de captura, $1, $2 e $&

A gente viu que a gente consegue fazer agrupamento de itens quando vai buscar. A gente não viu ainda funcionando agrupamento, pra quê de fato ele serve. Bom, o agrupamento: no caso do replace, eu posso fazer com agrupamento. Eu posso agrupar aqui e dizer que isso aqui vai ser um resultado, ou um grupo de captura. Quando ele agrupa um item usando os parênteses, eu estou, na verdade, criando um grupo de captura.

A gente vai chamar isso de grupo de captura porque quem vai capturar esse cara, que vai entregar pra gente uma representação aqui do outro lado, que é $1, porque é a primeira captura que ele vai pegar. Quando eu fizer isso aqui, trocar por $1, olha só que ele vai fazer: ele não vai substituir o D por $1. $1 é um caractere especial que significa que eu estou pegando a primeira captura, ou seja, o d que ele capturar aqui, ele vai passar para $1. Ou seja, eu não preciso repetir, dizer que eu quero capturar o d e usar o Tracy Tracy D. Eu posso simplesmente falar isso aqui: ele vai capturar pra mim o d e vai substituir isso aqui pra mim, d, no meu texto. Olha só, ele não passou assim. Ele passou depois que foi a captura que ele fez aqui, está.

Um outro exemplo legal, por exemplo: o cara fazer duas capturas. Vou fazer uma captura dele e uma captura do e. Agora são duas capturas, e vamos dizer que eu quero fazer replace pelo D. Se eu fizer isso, ele vai trocar pelo DN Malta. Os parênteses não fazem nada além de agrupar simplesmente no aqui. Só que eu posso utilizar eles como um grupo de captura e fazer com que isso seja substituído por dois desses. Olha só: o d vai ver substituído pela primeira captura duas vezes. Então o d vai ser substituído pelo TD. Olha só: d de D. Porque, basicamente, $1 vai pegar a primeira captura. Pra eu pegar, ué, como faço? $2.

Eu quero trocar todos os td por pra sem gracinha, e eu vou pegar todos os d quem tiver no meu texto, vai ser trocado por tras sem entrar sem ler. Então, Conde de Porto Alegre.

Então, isso aqui, a gente consegue fazer várias outras coisas com esse cara aqui, e o replace, se ele dá esse poder de a gente fazer isso. E se quiser tratar, por exemplo, se eu quiser falar isso aqui e ficar em letra maiúscula, eu consigo utilizar, por exemplo, pegar esse cara e fazer um pesquisa aqui. E se eu utilizar o [e] comercial, ele vai pegar todos os itens de captura. Olha só: o cifrão e comercial, ele pega as duas capturas juntas, ou todas as capturas que ele tiver. Então, $1, número, pega o número da captura: primeira captura, segunda captura. E o [e] comercial, ele pega todas as capturas. Ele só pegou o dia inteiro e colocou outra assim na frente.

## replace com função

E se eu quiser tratar esse dado aqui e fazer, por exemplo, com que ele seja maiúsculo? Eu consigo botar um show a partir de quem? Será que eu consigo fazer isso? Não, não funciona. Por que não funciona? Porque isso aqui é um caractere especial, não é uma string. É simplesmente contou que eu estou transformando em apoio, que ele não é uma variável, isso aqui. Isso aqui é um código do regex, que ele vai entender como a captura. E como faço para fazer isso aqui funcionar?

O replace, quando utilizado com regex, você consegue utilizar uma função aqui. E olha só que da hora. Olha só o que acontece. Vou colocar aqui, vou dar um console.log, arguments. Só pra você ver, se lembra que eu, arguments, todos os argumentos que vêm na função, né? Só pra você visualizar o tipo de argumento que vem nessa função aqui. Olha só. Olha só que legal o que aconteceu. Ele veio aqui.

O primeiro item do array é toda captura, aquele que é todo aquele que ele bateu e que ele conseguiu, o, ele conseguiu pegar aqui. Ele vai fazer o primeiro item da captura, a primeira captura, é o primeiro, referente ao primeiro parênteses, e o terceiro parâmetro é a segunda captura aqui. Então o primeiro item era quem bateu, seja, a minha regex batido aqui, fiz o match com D. Então é o match inteiro, o primeiro parâmetro. O segundo parâmetro é o d, e o terceiro parâmetro é, está aqui. Se vê que ele encontrou 756 vezes, 156 itens. Nem sei, Rei. Ele conseguiu, que ele colocou, que ele brincou, ele encontrou todos os 10. Como a minha função me retorna dado a ele, trocou os 10 tudo por onde falei. Olha que loucura: ele substituiu tudo por defeito.

Se eu quiser trocar os meus 10, então aqui: captura total, d, dado qualquer, invariáveis. Aqui está a primeira captura, segundo o capítulo. Me colocar como mudei, e vou fazer ele retornar. E tenho o D mais um ponto. Ou seja, uma concatenar mudei, e vou dar um show para tentar que a minha capture, minha primeira capturou, olha aqui, a segunda capturam. E quando eu fizer isso, era só vai retornar para mim. Aí sim ele vai substituir pra mim o D maiúsculo. Olha que legal. Quanta coisa [a] gente consegue fazer com isso daqui.

## Letras intercaladas sem loop

Imagina lá aquele esquema quente feito utilizando o loop, para deixar uma letra maiúscula e uma letra minúscula. Que poderia fazer, por exemplo, que poderia fazer isso aqui. Queria o nome Fernando. Posso dar o replace isso aqui. Vou pegar a minha regex: vou pegar qualquer caractere alfanumérico, qualquer caractere, porque eu tenho o meu nome Fernando ali, globalmente, e vou passar uma função que ela vai fazer o seguinte: o primeiro parâmetro da minha fala, Michel, vai ser a captura total, e o segundo parâmetro vai ser a letra, no caso, essa letra aqui, está. Vamos fazer um retorno em letra ponto quê. Olha só: se eu fizer isso aqui, eu vou simplesmente converter todas as letras para maiúscula, está. Basicamente isso.

Se eu fizer, por exemplo, uma letra. Olha só, a câmera captura uma letra seguido de outra letra. Então vou colocar aqui letra, aqui letra 2, porque estou fazendo duas capturas, por 12 letras, qualquer caractere que seja do até o Z, maiúscula, minúscula ou número. Eu vou dizer que a letra vai ser apoio, que eu vou concatenar na letra dois, vai ser ponto que logo aqui. E ali, que vai acontecer? Ele vai fazê-la pra mim meu nome invertido, sem precisar utilizar estado. Que legal.

Esse é apenas um dos exemplos de algumas poucas coisas que você pode fazer com esta. [A] gente vai treinar agora. Vou fazer alguns testes. Vamos treinar alguns desafios do desafio da semana 17, que já estava lançado, já está tirando o que você já pode baixar. A gente vai treinar bastante coisa de regex, como, sei lá, algumas coisinhas de tudo isso que [a] gente viu hoje na aula, para poder treinar bem, para poder entender bem.

Se você tiver alguma dúvida, já sabe: mandou email pra mim. Queria uma ficha no vídeo Bambi comentar pouco não reconhece mesmo, que eu vou ajudar você a resolver o problema. Gente, pra gente entender o esquema da regex, que a gente possa continuar com as nossas aulas, tinha que ser algo bastante importante, nem que você saiba pelo menos o básico, tá? Na próxima aula, vai ver um pouco mais sobre a regex, se fala um pouco mais sobre regex, e vai entender melhor como funciona isso. Mais um desafio. Semana já vai ter algumas coisinhas legais de [a] gente trabalhar. Beleza. Bom, era isso, então. Um grande abraço pra você. Até semana que vem.
