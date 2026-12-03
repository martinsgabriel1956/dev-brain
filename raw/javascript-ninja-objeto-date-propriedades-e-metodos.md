# O objeto Date: propriedades e métodos

Olá, voltamos com um curso JavaScript Ninja, eu sou o Fernando Daciuk, que nós estamos falando agora sobre o objeto Date, tá? Então, bom.

Existem algumas outras formas de você instanciar o objeto Date. Só que isso eu vou deixar para você consultar o DevDocs, o que lá tem todas as formas de você fazer isso. Basicamente, quem tiver usava se essa padrão só com um new Date mesmo, sem passado, sem passar parâmetros. Em alguns momentos pode ser que você precise utilizar os outros formatos, então, lá no DevDocs, se você vai encontrar as formas como você pode fazer isso, ok?

## Date.now

A gente vai conhecer agora o outro método, que é o `Date.now`. Esse é o método estático do lado do objeto Date, ou seja, você não precisa instanciar o objeto Date para ter esse método now. Esse método now, ele vai representar o número de milissegundos que se passaram desde primeiro de janeiro de 1980, à meia-noite e zero minutos, 0 segundos, do horário UTC, até agora. Não é isso que o `Date.now` vai trazer pra gente? Que você não precisa instanciar, usar o áudio dele, por exemplo.

Você pode utilizar somente `Date.now`, e isso vai trazer a quantidade de milissegundos até o momento em que você executou esse código. Você pode perceber que cada vez que eu vou executando, um número vai mudando, porque acaba mudando o número, vai aumentando, porque o número de milissegundos desde o primeiro de janeiro de 1980 até que ele vai aumentando conforme o tempo vai passando. O tempo não para.

Então, `Date.now`, ele vai trazer, então, o número de milissegundos exatamente no momento específico em que eu executar esse comando. Ele vai trazer a quantidade de milissegundos para mim que se passaram desde aquela época até agora.

## Convertendo milissegundos

Então, esse valor em milissegundos, se você quiser converter ele pra segundos, para minutos, para hora, você pode fazer a conta normal. Então, por exemplo, se quer pegar esse valor e converter o valor de agora, o `Date.now`, você quer converter isso em segundos. Então o segundo equivale a 1.000 milissegundos. Então, o... divido valor de milissegundos por mil e eu vou ter o valor em segundos desse cara.

Se eu quiser obter o valor disso em minutos, eu preciso saber quanto o segundo... milissegundos, no caso o segundo é igual a mil milissegundos, e o segundo. Se eu quiser saber em minutos... ou melhor, dividindo por miúdos esse valor em segundos. Se eu quiser saber o valor de minutos, eu preciso saber quantos segundos tenho em um minuto. Eu tenho 60, então divido esse valor de segundos, que é dividido por mil, eu divido ele também por 60, porque daí ele vai me dar o valor em minutos.

Se eu quiser saber em horas, quantos... quantas horas se passaram desde... desde 1970 para cá, de primeiro de janeiro de 1980, foram quase 400 de uma vida você de 48 horas. Beleza.

Se eu quiser saber em dias, então um dia tem quantas horas? 24 horas. Eu sei, então, que tiveram 16 mil 747 dias daqui pra lá. E quantos anos se passaram desde 1980 para cá? Então, quantos dias tem um ano, mais ou menos? 365, 366, né? Eu vou colocar 365, mais ou menos. Que se passaram de 1980 para cá 45 anos. 45 ponto 88 anos.

## Medindo quanto tempo um for demora

Então, com isso você consegue fazer os cálculos corretamente de neve de tempo, utilizando a propriedade `Date.now`, que você vai utilizar bastante, se você precisar trabalhar com data e com um momento específico, fazer qualquer tipo de cálculo de momento específico. Por exemplo: eu quero saber quanto tempo passou depois que eu fiz um for.

Então, por exemplo, se vai fazer var start igual `Date.now`, você vai fazer o teu... vai igual a, quando for menor que 10 mil, mas mais tarde eu não vou deixar de fazer nada. Aí, quando ele finalizar, vai de Wall Street Journal, né, que vai pegar o valor quando ele finalizar, porque sabe que foi um método síncrono. Então ele vai rodar tudo: ele vai primeiro fazer o start, `Date.now`. Depois ele vai finalizar, fazer o for. Depois que finalizar o for, ele vai atribuir por meio dele da espontaneidade de novo.

Fazendo isso, eu sei que posso dar um `console.log` e fazer o [end] menos start. Eu sei quantos milissegundos se passaram desde então. Você vê que esse for que demorou 16 milissegundos, 20 milissegundos, das 23. Então faz uma média aí pra você saber mais ou menos o tempo que ele vai demorar. Se quiser botar mais um zero aqui, pode demorar um pouquinho mais. Demorou 220 milissegundos, 168. Então, legal que você consegue ter esse tempo, essa média de tempo, quando você utiliza isso. Você consegue fazer algumas coisinhas legais utilizando o `Date.now`.

## Métodos de instância

Os outros métodos que têm quando você... é esse. Esse método `Date.now`, como eu disse, ele é um método estático, você não precisa instanciar o objeto. E existem, tem os outros métodos também que você pode utilizar após instanciar o objeto Date, utilizando então new Date. Você tem alguns outros métodos disponíveis, que é o `getDate`, que ele vai trazer o dia do mês atual. Ele vai trazer uma resposta para você, então, de 0 até 31.

Então, por exemplo, eu vou criar um var date igual [new] Date. Você vai fazer o `date.getDate`, e ele vai trazer 8, porque hoje é dia 8.

O `getDay`: ele vai trazer o dia da semana no formato 0 a 6. Então, um dia da semana tem base zero também, começando no domingo. Todo domingo tem base zero, segunda-feira [1], terça 2, quarta 3, e 4, sexta 5 e sábado 6. Então você vai pegar o `date.getDay`. Ele vai trazer o dia da semana que quiser. Então hoje é domingo, ok.

`date.getFullYear`: ele vai trazer o ano cheio, o ano completo. Então, como esse ano de 2015, se utilizado `date.getFullYear`, e ele traz o ano com os quatro dígitos corretamente.

Eu posso utilizar também `date.getYear`... `date.getYear`. Ele vai trazer para mim os anos de 0 a 99, são os anos de 1900 até 1999. Então, se você coloca, que se você... é o ano que ele trouxer vai ser sempre nessa faixa. Um ponto que ele vai trazer 115, porque foi o ano 100 é o ano de 2000, de zero. Se o ano zero 1990, no caso 1900, desculpa, o ano zero 1900, aí então ele vai de 1900 até 2015, com a idade de 115 anos, ok.

A gente tem também o `getHours`, que ele vai trazer as horas: `date.getHours`. Ele vai trazer as horas, então, só agora 18 horas e 32 minutos. Então ele vai trazer 18.

Tem também o `getMilliseconds`, que ele vai trazer um valor em milissegundos. `getMilliseconds`, uma lanchonete. Então, quando eu percebi que o tempo não vai mudar, porque o tempo não vai mudar porque eu atribui o... eu criei um novo objeto, novo objeto Date, atribui uma variável date, aí. Então aquele tempo que eu atribuo àquela variável, ele vai ficar parado ali, foi aquele tempo que eu atribuo. Então, atribuir quando estava domingo, dia 8 de novembro de 2015, às 18 horas e todos os minutos e 420 milissegundos. Então eu consigo pegar a quantidade de milissegundos que ele atribui àquela data específica.

`getMinutes`: ele vai trazer, então, os minutos. Desde então ele só veio quando estava em 6 horas e 31 minutos, faz dois minutos que isso aconteceu.

Então ele vai trazer o mês, que é o mês 10, no caso base 10, então o mês de novembro, que é o mês ou de base zero. Então ele vai trazer sempre os meses de 0 a 11, ao invés de 1 a 12. Anos... ele vai trazer de 0 a 59 segundos. Então eu só vi quando estava em 3 segundos.

O que é que ele vai trazer é o tempo em milissegundos desde o primeiro dia dele de 1980. É basicamente o que faz o `Date.now`. Então, `date.getTime`, ele vai trazer a quantidade de segundos como se fosse `Date.now`. Então é basicamente isso, que `date.getTime` estava, ele faz a quantidade de milissegundos desde primeiro de janeiro de 1980, à meia-noite, exatamente à meia-noite.

## Outros métodos na documentação

Então, os outros métodos deste objeto Date, você consegue ver, ele tem vários outros métodos. Mas basicamente isso que você vai precisar utilizar, o uso que você pode utilizar, vão ser esses métodos que eu mostrei que agora. Pode ser que você precise de outros métodos. Pode ser que você precise setar... ele tem alguns métodos, certamente não vai mostrar que agora, que você consegue setar horas, se consegue setar minutos, até milissegundos, você consegue fazer isso também. Só que não vai mostrar aqui nesse momento, que basicamente não vai utilizar.

Então, se você tiver curiosidade de saber, se quiser realmente saber como funciona, e dê uma olhada na documentação lá, que também é fácil de entender. Basicamente, o sétimo lugar do grid para esses métodos eu mostrei, ele tinha alguns outros métodos, tem alguns outros métodos estáticos também. Lá você vai conseguir ter a visão do objeto completo, se você quiser saber mais sobre. Beleza? E no próximo vídeo nós vamos falar sobre um outro objeto aqui também. Ok, então no próximo vídeo nós vamos continuar.
