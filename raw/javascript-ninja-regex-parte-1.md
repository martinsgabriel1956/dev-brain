# Regex, parte 1

Olá, voltamos com o curso JavaScript Ninja. Eu sou o Fernando Daciuk, e, após fazer a revisão do desafio da semana 16, a gente vai falar um pouquinho agora sobre expressões regulares: que são expressões regulares, por que a gente vai estudar expressões regulares.

## O que são expressões regulares

Então, basicamente assim: expressões regulares é algo que existe em várias outras linguagens, não é somente no JavaScript. Existem várias outras linguagens, e a gente vai aprender o básico de expressões regulares. Vou passar para vocês o básico, aquilo que a gente precisa de expressões regulares para entender algumas coisas.

A gente não vai passar tudo sobre as expressões regulares, porque expressões regulares vale um curso só pra isso. É bastante amplo o assunto, tem bastante coisa pra gente ver, mas a gente vai ver, dentro do JavaScript, como utilizar expressões regulares, o que são e por que utilizar as expressões regulares.

Então, basicamente, o que acontece: as expressões regulares servem basicamente para manipular strings. Então, por exemplo, se tem uma string, você quer fazer uma substituição em um texto. Você tem um texto lá numa string que você quer fazer uma substituição, que você quer fazer. Você quer pegar algumas partes daquele texto, ou qualquer outra coisa que você precise manipular, ou manipular o texto. É para isso que as expressões regulares vão servir.

Basicamente, com tudo aquilo que a gente aprendeu até hoje, quando a gente precisasse manipular texto, manipular string, como a gente viu na última aula, algumas coisas que a gente fez, modificação de nome, o esquema de intercalar letras e tal, a gente fez utilizando alguns loops. Só que a gente pode fazer isso utilizando expressões regulares. O código fica menor, né? Se você conhecer expressões regulares, o código vai ficar mais legível, vai ficar mais entendível pra você, tá? Então é bastante importante. A gente vai ver que expressões regulares são um recurso bastante poderoso da linguagem JavaScript.

Eu vou mostrar pra vocês o que são expressões regulares e como, e como elas funcionam. Então, expressões regulares é um tipo primitivo em JavaScript. Dado como número, como booleano, como string, ele também é um tipo primitivo dentro de JavaScript.

A gente vai ver como utilizar. Para utilizar expressões regulares, a gente vai utilizar duas barras. No JavaScript, duas barras não servem para comentário de linha? Sincero, com comentário de linha. Mas dentro dessas duas barras a gente vai utilizar nossa expressão regular, tá bom? Eu já vou mostrar para vocês como funciona, então, uma expressão regular.

## O regex101

A primeira coisa que a gente precisa é de um texto. Eu peguei na Wikipédia, vou pegar esse trechinho aqui. O primeiro trecho de texto está aqui: ele tem algumas palavras, alguns números aqui, algumas datas, só pra gente verificar como funciona essa manipulação de texto.

Tem uma ferramenta on-line que a gente consegue fazer testes, para que essa regex101.com tenha várias ferramentas on-line de teste de regex, ou de regular expression, ou expressões regulares. Por isso o nome, esse nome bonitinho: regex significa regular expression, ou expressões regulares. E onde você pode testar a expressão regular com o teu texto.

Eu vou explicar mais ou menos agora como é que funciona uma expressão regular e pra que ela serve, como ela funciona. A gente pode ver aqui no site que a gente pode escolher algumas linguagens; de escolha, então, JavaScript. Aqui eu vou pegar esse cara, que vou esconder pra gente ficar com mais espaço aqui. E acontece que eu vou colar o meu texto, foi aquele texto que eu copiei da Wikipédia. Eles vão aumentar um pouquinho o tamanho da fonte para facilitar a leitura. Beleza. É basicamente aqui: a gente vai escrever a nossa expressão regular.

## Caracteres literais e match

Então vamos lá, como é que funciona uma expressão regular? Uma expressão regular, como eu falei, ela vai funcionar para manipular o texto. Então, por exemplo, eu tenho esse texto aqui, e você imagina que eu quero pegar, digamos assim, eu quero, eu quero te pegar nesse texto mesmo todas as letras, todas as letras me coloquei. Por exemplo, eu tenho o Manuel Marques aqui. Que vou fazer na minha expressão regular? Eu vou simplesmente, eu tive que colocar a letra M aqui.

Quando eu faço isso, a expressão regular, ele vai casar. Basicamente isso que a expressão regular faz: ele vai casar, ou vai fazer um match, que o que ele chama de match, com a expressão regular, com o meu texto. Então eu estou dizendo [para] uma expressão regular que eu quero a letra [M] maiúscula. Ele vai casar no meu texto uma letra maiúscula. Então, basicamente isso, isso que aconteceu aqui.

Mas eu tenho uma outra letra maiúscula aqui. Por que ele só pegou a primeira letra maiúscula? Porque é a expressão regular e só faz match como um único caractere. Então assim, como que eu faço para fazer match com eles? Dentro da expressão regular, a gente tem algumas leis.

Então, basicamente, [no] JavaScript, tudo que eu falei aqui vai ficar entre duas barras. Regular, olha só: tem uma barra aqui, uma barra, que significa que entre as barras eu vou poder colocar uma expressão regular. Está entre as duas barras aqui, eu vou poder colocar a minha expressão regular. A expressão regular aqui diz que eu quero a letra M.

Dentro de uma expressão regular, a gente tem alguns caracteres especiais em Muscat, que são chamados de metacaracteres, quem vai vir mais para frente, mais. A primeira coisa que [a] gente vai visualizar aqui são os caracteres literais. Caracteres literais são basicamente caracteres alfanuméricos, ou seja, letras, números, que eles representam a si próprios. Então, se eu colocar a letra M, que ele vai representar a letra M mesmo dentro da expressão regular.

## A flag g

Então assim, eu vou querer, eu queria uma expressão regular aqui que pegue a letra M desse texto. Ele pegou a primeira letra, mas eu quero que ele pegue todos os M maiúsculos dessa frase, que misto esse texto aqui. Como eu faço isso?

A gente tem algumas flags aqui. Se pode ver que aqui já tem o g, o m, o i, que são dicas de entradas que a gente pode ter aqui dentro da expressão regular. É o g significa uma entrada global. Depois a gente vai ver todas, para que serve. Quando eu uso uma entrada global, a minha expressão regular, ele vai fazer uma busca em todo o texto, buscando, trazendo todos os resultados possíveis. Se eu não uso global, eu uso simplesmente a expressão regular normal, ele traz o primeiro resultado que ele achar, acabou. Então aqui ele trouxe um M, que fez match com ele, acabou. Mas se eu uso o global, ele faz o mesmo com os dois. É a mesma coisa: que ele fez dois matches aqui. Felizmente, com dois maiúsculos. Basicamente isso.

Aí eu quero saber, eu quero que todos os D, o D, que quero todos os D. Então eu vou colocar a expressão regular. Ele vai trazer todo mundo, inclusive aqui na palavra Conde o D, aqui no Rio Grande, D, D de independência, depois independente. Ele pegou todos os D aqui. Se eu colocar assim hoje, ele vai trazer somente o primeiro D.

Basicamente, é por que significa uma expressão regular, o que é que eu estou dizendo aqui? Então, dizendo: procurar D. Não, estou dizendo: procuro uma letra D no meu texto, seguido de uma letra. Ele aqui, aqui é o D? Não. D? Não. Adianta procurar até achar um D. Procurar até achar um D. Achar um D, ou para ter um D, que ele é seguido de uma letra E, seguida de uma letra. Opa, então ele fez o match, ou seja, ele casou, teve um casamento aqui. Ele conseguiu encontrar a regra da expressão regular que está passando.

Eu quero agora todos os D do texto. Aí eu vou pegar e utilizar [a] flag g, que significa global. Ele vai pegar todos os D que tiver no meu texto. Bem simples essa parte, isso pra você entender só aquele bate.

## Palavras e case sensitive

Você pode colocar qualquer palavra aqui. Por exemplo, eu quero que ele traga o Manuel. Manuel Marques, olha só que legal: ele só tem uma palavra, onde eu utilizei o g aqui. Então ele só casou com uma palavra, Manuel. Com a palavra contra, por exemplo, então vou editar contra: um C seguido do N, seguida do tecido, seguido do R. Quero que traga todos os contra. Só tenho um contra. Quero que traga todas as palavras. Quero que tragam esse de. Então, basicamente, quero que todas as letras minúsculas.

Você pode perceber que a expressão regular [é case] sensitive, tá? Então, por exemplo, eu quero que traga todos os M. E se eu quiser o m minúsculo? Eu faço o quê? Eu quero que traga todos os minúsculos. Você pode ver que ele tem uma diferenciação aqui quando você utiliza o M maiúsculo e minúsculo. Novamente, se eu tirar o dinheiro, vai trazer só o primeiro. Se eu colocar novamente o g, aí ele vai trazer todos os resultados, porque ele faz a busca global, ou seja, em todo meu texto. Não traição: ele fez 13 matches, 13 casamentos, ou seja, ele achou, ele encontrou 13 letras. Ele, basicamente isso, dessa forma que funciona a distinguir literais. Beleza.

## A flag i

Aí, como eu faço pelo casal? Então o M maiúsculo, por exemplo, e minúsculo. Aqui estou dizendo: me tragam M maiúsculo seguido de um ano minúsculo. Não tenho nada no texto, ele não fez nenhum.

Mas, por exemplo, se eu quiser que me traga todos os M, inclusive ignorando o quê, eu posso utilizar [a] flag i junto com o g. Que acontece? Isso significa case insensitive, ou ignore case. É isso que ele vai ignorar: se é maiúsculo ou minúsculo, vai trazer. Eu posso trazer tanto animal quanto como ele é minúsculo, que ele vai mostrar pra mim todos os M do texto, porque eu usei a flag i. Então a flag i, ignore; a flag g, global. Basicamente essas duas flags, se você quem tiver mais utilizado, quando a gente criar nossas expressões regulares com gente tem permitido tudo.

## O objeto RegExp e o método match

A gente tem um objeto chamado RegExp, que é regular e que se fecha, porque é objeto de expressões regulares, com objetos também poderão utilizar da mesma forma que ele utilizar o tipo primitivo.

Então assim, basicamente, uma expressão regular, já escrevi isso aqui, isso aqui, onde você vai colocar aqui um plano qualquer, por exemplo a letra M. Ele criou uma expressão regular. Isso aqui é só a expressão regular. Eu posso atribuir como uma expressão regular a um tipo em JavaScript: eu posso atribuir uma variável na Barra igual Barra me chamou Jacques aqui. Ele vai trazer o Bayern e o Barra. Então esse é o formato literal de expressão regular, como o que eu utilizo aqui em JavaScript tem sido violado.

No nosso exemplo, quem em que o texto é indicado aqui, colocando uma barra, o M e outra barra, a gente vai pegar todo o desenho desse texto aqui. Como quem escala isso quando se cria? Por exemplo, criar um texto aqui. Vou atribuir como string esse texto. E o texto, e eu vou fazer o meu texto, ou fazer: como faço para fazer um match? A gente tem que ter uma propriedade, um método no caso, chamado match. Que o match, ele é uma propriedade do objeto. E o match, ele vai fazer exatamente isso: ele vai tentar fazer o casamento, vai tentar fazer o match do nosso texto com uma expressão regular qualquer.

Então eu quero que ele traga para mim o M, e ele casou aqui o m minúsculo, foi que me trouxe um M. Se lembra lá que, quando não tem nenhuma, e eu coloco uma letra, ele vai casar somente com o cara e vai trazer para a gente o resultado desse cara. Então o match, ele fez isso, e ele trouxe aqui a letra.

Eu quero então que ele traga todos os M do texto, como eu faço? Eu boto um engenheiro que, no final, ele vai trazer globalmente. Ele vai buscar todos os M e vai trazer para a gente aqui. Qualquer vantagem de tirar a letra M, trazendo ali, por exemplo, qualquer vantagem outras ele terá, ele a mesma coisa que fazê-lo de. Fui lá no teste de expressão regular com o D, ele vai trazer todos os D para mim. Mas há muito que se diga por que é que nem sei o que vou fazer com o D.

Bom, isso [a] gente vai ver no próximo vídeo. Beleza? Um abraço e até lá.
