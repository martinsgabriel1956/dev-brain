# Continuação de regex

Voltamos com o curso JavaScript Ninja. Eu sou o Fernando Daciuk, e, após a revisão do desafio da semana 17, vamos continuar o assunto sobre expressões regulares.

## Revisão: lista, grupo, \w e \d

A gente viu na aula passada, e a gente era mais revisada rápida aqui só para relembrar que [a] gente viu, quem foram: a lista, que são os colchetes, que corresponde a um dos caracteres que estiverem dentro da lista. Tá, cada, cada coisa que [a] gente viu até agora representam mil caracteres. Por exemplo, os próprios caracteres alfanuméricos representam a si próprios dentro da, dentro da lista.

Temos também o grupo, ou a captura, que é representado pelos parênteses. Mais para frente vai continuar vendo sobre o grupo, sobre a captura, para entender melhor. Mas, por enquanto, a gente viu que os parênteses consegue agrupar itens e também consegue utilizar para capturar, para fazer captura de trechos específicos o nosso, da nossa expressão regular. A gente vai continuar vendo sobre isso para entender melhor.

O barra w minúsculo, que representa caracteres alfanuméricos, ou seja, os caracteres de a maiúscula em maiúsculas e minúsculas em minúsculo, os caracteres de 0 a 9 e também o caractere underscore, caractere underline. Beleza.

Vemos também o caractere barra d, que significa dígito, ou seja, os números de 0 a 9. E agora nós vamos ver o caractere que representa o espaço em branco, que é o barra s. Botei o mesmo texto semana passada, quem estava. Nós estávamos testando, e nós vamos agora fazer alguns testes para verificar, para verificar o espaço em branco.

## Cada caractere, um match

Bom, a gente sabe que cada, cada caractere que indicou aqui representa apenas uma letra, ou seja, ele faz um único match, um casamento. Quando alguém utiliza os caracteres aqui, tudo que tiver até agora representa um único caractere, inclusive na lista. Se eu quiser utilizar mais caracteres aqui, significa que eu posso usar qualquer um deles, que ele vai ser... Ele vai aparecer qualquer um desses caracteres aqui. Então é algo...

Por exemplo, se eu quiser que ele vai sempre fazer um por vez. E se eu quiser que ele faça globalmente, ou seja, em todo texto, não pego somente a primeira correspondência, mas faça mais correspondências, eu posso dizer que eu falei global e G. E aí ele vai fazer a correspondência em todo o texto pra mim. Mas lembre que ele vai fazer a correspondência de cada caractere específico. Se eu colocar, por exemplo, aqui só lá, ele vai fazer a correspondência do leitor aqui. São várias correspondências. Olhe: fiz 15 correspondências da letra aqui. Beleza?

Não é porque eu tenho mais de uma letra. Se eu colocar o B ou C aqui, ele vai tentar procurar um app seguido de B. A [gente] viu isso. E se eu quiser que isso seja o que sei usar um ou, eu posso utilizar o sinal de que entre as letras que ele vai fazer. Ou seja, pode ser ou A ou B ou C. Ou então eu posso utilizar, posso utilizar a lista, que são os colchetes, que vai fazer ou a ou b ou c o match. Qualquer um desses três caracteres, está. Basicamente isso.

## Espaço em branco: \s

É o espaço em branco. A gente viu que a gente tem o barra d, que representa dígitos. Barra w representa qualquer caractere alfanumérico, ou seja, letras maiúsculas e minúsculas, números, e o barra s, ele representa espaços em branco. Então pode ver que aqui eu tenho espaço em branco, onde vai casar com o barra s. Então, bem simples, é só pra gente relembrar o que eu tinha visto até agora. Essa, então, ele representa esses caracteres de espaço em branco.

## Quebra de linha e tabulação: \n e \t

Agora, voltando aqui, o próximo caractere que a gente tem também é o barra n, barra n. Ele é uma quebra de linha, ou a nova linha. Quando ele utiliza o barra n, que são caracteres que não são visíveis a olho humano, ele não fez nenhum match, porque não tem nenhuma quebra de linha. Mas se eu fizer isso aqui, por exemplo, quebrar uma linha, ele fez o match aqui com a quebra de linha. Eu estou quebrando linha aqui. Ele tá fazendo match aqui, tá? Eu vou quebrar a linha aqui pra você ter uma ideia que quebrar uma linha aqui, quebrar aqui, ou quebrar aqui no Rio, vou quebrar aqui no Brasileiro. Olha só: isso aquilo mexe com todas as quebras de linha. O Bahia vai fazer um espaço em branco, 47, e o baile com quebra de [linha].

Uma coisa interessante de ver: que o barra s, ele quebra também os caracteres especiais, que, além do espaço em branco, ele faz o match também com os caracteres e os caracteres de quebra de linha.

Então, então, por exemplo, existem alguns outros caracteres especiais que não vai entrar fundo agora, que são os caracteres barra t, quando você usa uma tabulação. Então, por exemplo, quando você usa a tecla Tab, você aperta Tab e você faz uma tabela sobre o texto. Vou começar a aqui. Lá está essa tabulação, representado pelo barra t, que é o caractere, caractere Tab, de tabulação. Ele é representado por esse caractere aqui. Se eu utilizar o barra s, ele vai também fazer o match com o barra t. Tá aí, então: esses caracteres especiais, o barra s também, também pega todos os caracteres que são representação de espaço em branco, quebra de linha e tabulação. O barra t também representa isso, ou é representado. Quem representa isso? Esse mesmo Estado, ok.

## O ponto

E agora temos também o caractere ponto, que significa qualquer caractere exceto quebra de linha. Então, por exemplo, se ele utilizar aqui o ponto, ele vai pegar todos os caracteres aqui, exceto quebra de linha, que é o barra n, e o barra t e o barra s, que é o espaço. O ponto casa, o ponto casa, então, com todas as letras, todos os números, todos os caracteres que não sejam quebra de linha. Se eu quiser, então, pegar qualquer tipo de caractere que não seja uma quebra de linha, eu vou utilizar o ponto.

Se eu quebrar uma linha, que ele não vai pegar aquela, que ele pode ver que ele continuou com o 221 matches aqui. Independente da quantidade de linhas que eu quebro da tabela, ele pega todo mundo. Estarmos aqui vendo. Está dando vários estádios aqui. Você quer um estádio e um estádio, um estádio. Ele está pegando. Se eu remover os estádios, ou ele vai diminuindo: vocês 27, 226, 225. Vendo aqui, ele vai diminuindo conforme os estádios como atirando. Ou seja, tá ali: ele pega novamente espaço em branco. Ele conta também normalmente. Ele só não casa com caracteres de quebra de linha, mesa. Ou então viu esses caracteres aqui.

## Revisada rápida

Vamos dar uma revisada rápida: que lista, o grupo, caracteres alfanuméricos, barra w minúsculo; dígitos, barra d minúsculo; espaço em branco, barra s; quebra de linha, barra n; e qualquer caractere exceto quebra de linha, que é o ponto. Então esses são caracteres que casam sempre com uma única correspondência. Barra t também, que [é] a tabulação, que às vezes, em alguns momentos, pode ser que a gente precisa dele.

## Rumo aos repetidores

O Bat tem também alguns repetidores, que são esses caracteres repetidores. Bom, a gente viu que esse casamento aqui vai ser, se a gente não utilizar o dia, que ele vai fazer o match é só um caractere. Se eu quiser dois caracteres, eu vou utilizar 2, 3, 4, 3, 4, e quantos mais caracteres eu tiver, eu vou ter que colocar um ponto pra cada caractere, ou uma barra w pra cada caractere.

Lembrando que o barra w não casa com espaço em branco. Olha só: barra w vai casar somente com as letras. Então, porque aquele não está casando com contudo, aquele casou com essa quantidade de letras, porque eu tenho uma, duas, três, quatro, cinco, seis, sete, oito, nove, 10, 11, 12, 13, porque a palavra abolicionista tem 13 letras, e eu estou casando aqui se ele tiver qualquer caractere alfanumérico de três letras.

Então esse casamento aqui, sem o baile hoje sei o que no final eu falei, ele vai casar sempre com um também. Ele vai casar sempre, sempre com no caso. Só que ele vai fazer a busca por todo o texto. Sem o g, a primeira correspondência, ele já para de procurar. Por exemplo, encontrou dois caracteres aqui que sejam alfanuméricos, ele já casa.

Eu quero agora pegar dois números: barra d, barra d. Pode se usar o g, ele vai procurar por todo o texto: dois aqui, dois aqui, dois aqui, dois aqui, dois aqui. Está começando a utilizar a barragem, ele vai procurar a primeira correspondente de dois números. Agora eu quero três números, para três números. Sei que eu tenho mais no meu texto, uso barra g. Eu tenho três aqui, tenho três juntos aqui. Aquilo não pegou, porque eu tenho um número, outro número e um espaço em branco. Então aquilo não casa. Como eu faria pra casar esses dois números e espaço em branco? Eu terei que fazer barra d, barra d, mais tarde. Daí ele vai casar número, número e espaço em branco. É basicamente isso que ele faz, e a sequência.

Por exemplo, o que era para dar esse caractere aqui, o espaço? Esse caractere é o espaço. Como eu faço? Eu posso colocar aqui diretamente o espaço, esse caractere, no espaço. Ou posso colocar a barra s, aquele caractere ali, é mais embaixo. Ele vai fazer a representação do espaço pra gente aqui. Se tiver mais o meu texto, uso o barra g. No final, ele vai verificar se tem mais. Só tenho um match mesmo, que ele casou só com...

Então expressões regulares são isso: eles se casam somente com um único caractere de caracteres. Que [a] gente viu: eu quero casar, eu quero procurar o citei vez seguido do artigo V seguido do aço, eu tenho aqui. Quero casar um d seguido [de] e, eu tenho aqui, mas eu tenho mais, então quero casar todos do texto, senão ele vai casar somente o primeiro. Ficou entendido essa parte?

Então esse casamento aqui a gente faz na regex, que se ele faz somente um único caractere. O barra d aqui vai pegar um número; se eu fizer a barra d de novo, ele vai pegar dois números. Aí ele vai fazer um match de dois números aqui, está. E os repetidores, a gente vai ver no próximo vídeo. Um abraço e até lá.
