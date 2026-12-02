# O que é DOM e como percorrer os elementos da árvore: parentNode, childNodes, firstChild, lastChild, nextSibling e previousSibling

Olá, voltamos com o curso JavaScript Ninja. Eu sou o Fernando Daciuk, que é bom: na semana passada, como nós tivemos apenas o nosso desafio, foi apenas você exercitar algumas coisas que nós já tínhamos visto. Nessa semana não vai ser necessário a gente corrigir o desafio da semana passada, mas prepare-se, porque essa semana vai ter uma enxurrada de conteúdo. Então se preparem para estudar bastante essa semana, e a gente vai conversar um pouco sobre a API do DOM.

## O que é o DOM

E API do DOM. Bom, basicamente DOM significa Document Object Model, ou Modelo do documento em formato de objeto, que acontece sempre que você tenha uma página com uma página HTML, ou um elemento em um documento XML, e você vai trabalhar com JavaScript. Quando você precisa manipular os elementos daquela página, você está utilizando a API do DOM. E [a API do DOM] não serve somente para JavaScript. Ela funciona também para outras linguagens de programação. Existem outras linguagens que você também consegue utilizar.

Mas o JavaScript, como ele executa na hora no browser, ele executa no momento em que o browser está sendo executado, o JavaScript também está sendo executado. Então você consegue com JavaScript, de uma forma mais fácil, e de uma forma mais prática, e de uma forma mais rápida, manipular elementos do DOM em tempo real. É basicamente o que você precisa saber disso da API do DOM, como aquela mão.

Então essa estrutura, basicamente, quando você tem o teu arquivo HTML, ou quando você tem um documento XML, a API do DOM transforma cada elemento em um nó. E esse nó você consegue manipular separadamente utilizando a API.

Então basicamente tudo começa no document, que começa no documento, e o documento ele vai ter os elementos que são filhos dele, ou seja, os elementos que são... que estão abaixo dele. Então o elemento principal de uma estrutura HTML é o elemento HTML, que é o elemento que você está vendo aqui. Então esse é o elemento principal na base de uma página HTML, e esse elemento aqui ele tem filhos, certo? É como uma árvore genealógica.

Então tem um elemento HTML. Os filhos de HTML são o elemento body e o elemento head. Dentro do head, eu tenho algumas outras figuras, que são o elemento title. Dentro do title, ele tem um elemento... eu tenho um elemento que é o texto, que é o título da página. Então cada um desses caras aqui é um nó que você consegue manipular separadamente, utilizando a API do elemento, um elemento base. Então você tem o elemento a, que tem um atributo href, por exemplo. Você consegue também manipular separadamente. Temos um elemento h1, que é filho do body e é irmão do elemento a, porque ele está do lado. Ele está junto, ele está na mesma estrutura de documento do elemento [a]. Então um laço em mãos dentro do a, tem um link; dentro do h1, eu tenho um outro link.

Então basicamente essa é uma estrutura, basicamente, o HTML. O documento é o pai de todos. O HTML é o filho direto de documentos. Body e head são filhos de HTML. a e h1 são irmãos e filhos de body. E aqui eu tenho um texto, a, e eu tenho um texto, não, como eu tenho também alguns elementos aqui no meu head. Eu lancei aqui só para você ter uma ideia mais ou menos.

E como você faz então para percorrer através desses elementos? Como você faz para alcançar esses elementos com o JavaScript? A gente já aprendeu, algumas aulas anteriores, como a gente faz para selecionar alguns elementos, como a gente atribui o evento a esses elementos, mas a gente ainda não viu como é percorrer os elementos, que é algo que a gente vai ver hoje.

## parentNode

Então, primeiro, a primeira propriedade que a gente vai ver para percorrer elementos é o parentNode. O que que faz o parentNode? Basicamente ele vai pegar o nó que é pai, ou seja, o nó que é pai daquele que você está selecionando. Como utilizar isso? Bom, vamos ver na prática.

Eu tenho aqui um HTML, um HTML montado já, que eu montei aqui: quatro HTML, no head tenho uma meta de charset, é um title, que adoro, e que eu fecho o head, da Red Bull de body, certo? E os dois são filhos de HTML. Dentro de body, eu tenho uma div com a classe. Também tenho um header, com atletas em header, e tenho um lado algum atleta. Me enganei, está aqui: eu tenho section, tem um texto solto aqui, só para poder visualizar como é que funciona esse texto. Tenho uma div com a classe main-content, em um parágrafo, e aqui eu tenho o meu footer, com a classe main-footer. E aqui eu tenho um texto de tudo o footer. Está no final, adicionando um script chamado main.js.

Se você abre no browser isso, eu vou ter essa página aqui, que é o título da página, o meu primeiro texto, o texto dentro da minha section. Inspecionar que você consegue visualizar o texto aqui dentro da section. O texto entre o link, e isso aqui está no p, um texto fora do site. É o meu footer aqui embaixo. Vou mandar um pouquinho para facilitar a visualização. Aumentar um pouquinho também, que você consegue visualizar um pouco melhor aí.

Então você está vendo como mudar a estrutura desse documento aqui, como faz para manipular. Então, por exemplo, eu tenho a main aqui, certo? É que eu vou até [o] pai. O meu pai desce até o pai, até que a main é o body. Como a gente faz para alcançar esse cara utilizando de JavaScript?

Bom, primeira coisa: a gente precisa selecionar o que a gente quer. Então eu quero pegar o main. Utilizar aqui a convenção: document.querySelector, que eu vou pegar aqui. Lembrando que em JavaScript normalmente [a] gente não vai manipular elementos utilizando classe, utilizando esse id, utilizando o atributo... não vai utilizar. Melhor: a gente vai utilizar um atributo, mas [a] gente vai utilizar o atributo data-js, como a gente viu nas aulas anteriores. A gente vai continuar utilizando ele. Aqui eu coloquei a classe só para mostrar o exemplo mais adiante. Por padrão, não vamos manipular elementos utilizando classes.

Então aqui eu peguei o main. Eu quero saber quem é o pai do cara. Então eu vou... quero mostrar no console quem é o pai de main. Vou utilizar o main.parentNode, ou seja, que isso aqui vai me trazer o nó que é o pai desse meu elemento. Isso aqui funciona aqui no console. Então olha só: ele trouxe o pai dele, aquele elemento main, que é o body. Então body é o pai do meu elemento... do meu elemento [main] também. Ok.

## childNodes

A gente tem algumas outras propriedades, e uma delas é childNodes. [O] que faz a propriedade childNodes? Ela vai trazer todos os nós que são filho daquele que você está... está... está procurando. Então, por exemplo, eu tenho aqui o meu main, certo? E quem é filho de main? O header, o section e o footer. Esses três são filhos diretos.

Então vamos ver o que ele mostra quando a gente fica feliz aqui: childNodes. Eles devem olhar para a gente: main.childNodes. Olha só: ele retorna para a gente uma NodeList. Isso aqui não é... não é um array. Lembra que a gente conversou sobre array-like, coisas que não são array, mas são parecidos com... a gente consegue pegar ele, a gente consegue selecionar eles com o mesmo formato de array, mas não são arrays de verdade.

Então aqui retorna uma NodeList para a gente, porque é uma lista com os nós HTML. Isso não significa muito significado. Isso significa: lista, uma lista de nós HTML que a gente tem. Ou seja, aqui ele disse que a gente tem sete elementos que são filhos de main. Mas peraí, como assim sete elementos que são filhos de main, se eu tenho aqui só o header, o section e o footer? Por que aqui tem sete aqui? O que está acontecendo?

A primeira coisa que ele faz: ele traz para a gente aqui um nó chamado text. Esse primeiro nó chamado text, se olhar o data dele, ou seja, o valor dele — a gente vai ver depois o nodeValue —, aqui você consegue visualizar: simplesmente o enter apertado, ou seja, uma quebra de linha. Então o que isso significa? Significa que a cada quebra de linha, a cada quebra de linha, elas também são contadas como filho. Elas também são contadas como nós filhos de HTML.

Se você colocar um texto aqui entre, um texto solto aqui entre main e o header, ele vai entender que esse é o primeiro filho. Então você vai atualizar aqui, olha só: ele trouxe o texto. Não sabia que ele tinha trazido o texto em branco porque estava só um enter. E agora o que é que ele disse? Que agora o valor dele é um enter, um espaço, texto, e outro enter, é outro espaço. Então basicamente isso está acontecendo aqui. Ou enter, o texto, é um outro [enter], até chegar aqui no header.

Se eu remover esse espaçamento e juntar a tag header com a tag main aqui, dessa forma, quando você atualizar aqui, olha só o que acontece: ele vai dizer que o primeiro filho é o header, não é mais aquele text. Isso significa que cada espaçamento que você dá, ele conta. Cada enter que você dava até ali conta também como text. Então muito cuidado com isso quando for fazer uma manipulação utilizando o childNodes, porque ele vai contar também como um nó no teu... no teu DOM. Beleza?

## firstChild e lastChild

Mas quero mostrar minha propriedade: firstChild. Vai fazer o quê? Como diz o nome, vai trazer o primeiro filho. Então, se você utilizar main.firstChild, ele vai selecionar para você, ou, o primeiro filho, que é o text. Nesse caso é um text em branco. Se a gente remover esse espaçamento aqui, olha só, ele vai dizer que o firstChild é o header. Atualizar aqui, olha só: ele trouxe para a gente um header, que tem a classe main-header, como o primeiro filho. Também dá só para você entender que o primeiro filho, então, pode variar conforme o espaço que você tiver, se você utilizar esse tipo.

A gente também tem a propriedade lastChild, que vai fazer o quê? É... vai deixar você adivinhar. Quem é que vai trazer o lastChild? Exatamente: o último filho daquele cara. Como [o] último filho dele tem uma quebra, que olha que eu estou fechando a [main] com o footer, ele vai dizer que o meu filho é um text. Se eu remover esse espaçamento daqui, olha só o que ele vai dizer: que o último filho [é] o footer. Ok? Então sempre lembrando que, sempre que você utilizar essa API, você vai... que vai sempre contar o espaçamento que tem entre as tags.

## nextSibling e previousSibling

A gente tem também as propriedades nextSibling, que significa o próximo sibling. Ele mostra quem é o irmão. Então, por exemplo, eu tenho medo de vir main no barco, e o irmão dela, que eu tenho... isso que eu puxar aqui: main.nextSibling. Que ele vai trazer para a gente um text, obviamente, né, porque eu tenho um espaçamento aqui. Se eu remover o text, por lá isso, clique aqui, ele vai trazer o próximo, até o script, está escrito, que eu também consigo manipular ela, é uma tag normal de HTML. Então, de alguma forma, eu consigo manipular, consigo modificar a propriedade dela. A gente vai ver daqui a pouco como faz isso.

Mas basicamente é assim que funciona o previousSibling: exatamente a mesma coisa, só que ele pega o meu anterior. Como nesse caso eu não tenho o irmão anterior aqui, então ele vai retornar o previousSibling, que ele retorna um text, no caso, porque está quebrando. Se eu remover o espaço aqui, atualizar, ele vai retornar null. Foi aqui que ele não tem irmão.

Se ele utilizar aqui, por exemplo, pegar uma content ao invés do main, trocar aqui, pegar o previousSibling, então o previousSibling vai ser um text. Esse caso aqui. Se vai remover o text e atualizar, ele vai dizer que é o header, da classe que deu errado também, porque eles são irmãos diretos. Então: sibling, sibling, sibling.

A gente tem algumas propriedades também, dessas propriedades, que são o tipo, os tipos, os nós, e mais algumas... alguns outros detalhes. Que a gente vê isso no próximo vídeo. Beleza? Um abraço, e até lá.
