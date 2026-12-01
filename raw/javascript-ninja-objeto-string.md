# Objeto String

Olá. Voltamos com o curso JavaScript Ninja, e agora nós vamos conversar um pouco sobre o objeto [String]. Isso é, bom, a gente já falou um pouco sobre o objeto Array, sobre o objeto Object. Agora [a] gente vai conversar um pouco sobre o objeto [String]. Vamos conhecer algumas propriedades e métodos desse cara. Beleza?

## length

Bom, primeiro é a propriedade [length], que basicamente é a única propriedade do objeto. A propriedade length, que no caso não é dada do objeto Object, é o que a length faz? Se ele faz exatamente o que faz o length [do] Array. Ele conta a quantidade de caracteres que tem no México.

Então, basicamente, eu tenho que dizer que no browser eu não posso dizer que estão de fato. Vou fazer aqui no, aqui no browser, é igual para os dois. Se eu tiver minha string 'Fernando' e usar .length, ele vai contar a quantidade de caracteres desse, dessa string de Fernando. Bem simples, exatamente como o Array, como a gente viu.

Por que é que se eu passar uma string literal ele funciona? As propriedades aqui, porque é como se ele criasse uma variável lá com new String('Fernando'). Ele vai utilizar o Chico Fernando, que é o que é um objeto construtor de JavaScript. Agora eu tenho mais sei, e se eu usar o ponto aqui, ele vai mostrar para a gente. Mas basicamente, quando [a] gente utiliza dessa forma, que ele utiliza, é usual. O estranho é que, como um objeto, ele faz o ópera aqui nesse cara com o bisturi, transformando o Fernando no objeto, e daí o objeto Fernando tem a propriedade. Por isso eu consigo passar direto de uma string aqui, pegar para a verdade lá dentro.

Então, basicamente, o Ney fino vai contar a quantidade de caracteres de cada um de uma string, exatamente como acontece também nos arrays. Beleza? É bem simples, né?

## charAt

Bom, o próximo é o método. Agora ele vai falar sobre métodos, né? Propriedade, isso é basicamente o livro que a gente vai utilizar e que tem que existir, e agora vai conhecer alguns métodos também.

Um deles é o charAt. Ele vai, charAt, ele diz pra gente qual é o caractere no índice que eu passar para ele. Então você pode ver que ele recebeu índice ali como parâmetro. Então para dizer, eu voltei lá, Fernando Pinto tinha diesel. Se eu quiser pegar o primeiro índice dessa palavra Fernando, e Fernando, eu posso usar o zero. Ele vai retornar pra mim a letra F.

Funciona também com a notação array: Fernando, se for utilizado notação de array, assim, ele também vai funcionar, porque ele é a string, é meio que um amigo aí, que também funciona. Tem algumas coisas do array, com o length, e você vai poder usar a sintaxe de array para poder pegar os, os valores daquela string específica. Basicamente, imagina como se ele fosse um array, eu poder espelhar. Se eu quiser pegar o índice, por exemplo, e aí utilizo dessa forma, que ele vai funcionar pra isso. Ele vai trazer, ué. Se eu colocar um índice que não incide aqui, ele vai retornar uma em branco pra gente. Beleza? Basicamente esse é o uso do charAt, é bem fácil, bem simples.

## concat

O outro método é o método concat, é o método também que tem [no] Array. Ele funciona exatamente como [no] Array: ele pode concatenar quantas vezes quiser, ou passar por parâmetro ali, que ele vá concatenar. Então eu tenho minha string lá, Fernando. Ele vai concatenar lá. Posso usar concat aqui. Posso colocar o Daciuk, que [é o] meu nome, está tentando concatenar esses caras.

Isso é a única coisa que ele não modifica. Acho, é o principal. Então, por exemplo, eu tenho uma string, feira porque la é igual a Fernando. Seu uso foi .concat 2, 3. Ele concatena, mas a minha variável continua com o mesmo valor. Então ele cria uma nova string, exatamente como o método concat de Array: ele vai criar o novo array. Aqui, mesmo no concat, também cria uma nova string, mas não posso concatenar outras strings da minha principal. Beleza?

## indexOf e lastIndexOf

Por isso, o método indexOf, India que sofrem desvio também dá Lusa Array, viu que ele pegou muita gente. Ele verifica, na verdade, a posição daqueles, que tinha o índice daquela string no nosso, no nosso, falei, no caso do Davi tinha, exatamente a mesma coisa. Em passar minha string, ele vai pegar a posição na primeira letra, se a gente tiver ele que tinha ali dentro. E eu posso também passar o valor inicial que ele vai começar a contar: o cara, eu quero que ele comece a verificar a partir do 22 ou 23, está aí. Então é um parâmetro não obrigatório; eu só preciso passar, aí sim, que eu quero contar.

Então eu tenho aqui fé ponto. Ainda quero verificar se ele tem a letra o: ele vai dizer que a letra o tem na posição 7. Quero verificar se tem a letra t, a letra z, por exemplo: ele vai dar ao menos um, tá? Exatamente como, ele vai dizer que com menos um, é porque não existe esse, essa, isso tinha que se perguntar aqui sobre quando, olha, vai dizer que quando está no quarto, porque o F zero, o F 0 1 2 3 4, então ele começa no 24. Então, quando existe, você vai colocar à venda. Ele não vai achar, porque eu não tenho essa string completa aqui na minha string Fernando. Beleza? Basicamente isso: ele vai então procurar um valor ou uma quantidade de letras ali dentro da minha string.

O próximo é o lastIndexOf, [que] funciona exatamente como o indexOf, só que, exatamente como diz a raiz, buscando de trás para frente.

## replace

O replace. O replace, ele é um método que ele utiliza onde você vai fazer uma substituição. Ele substituiu um trecho da string por uma nova string. Então, por exemplo, eu tenho lá a minha string, que é o meu nome, Fernando. Posso usar fui o ponto, que falei, era trocar todos os outros, ou melhor, era trocar o ovo por ele. Eu falei, se ele fala, troca simplesmente de um caractere. Então o Fernando agora virou a Fernanda. Olha só.

Só que, da mesma forma, como falei, o replace, ele não cria, ele não modifica esse, o principal. Ele cria uma nova string. E aqui ele troca o pelo ato de trocar o n, por exemplo, que tem dois, para trocar o n [por] z. Aí, Ferzando: ele troca só o primeiro. Então o replace, ele vai fazer a substituição somente da primeira. Ele achou, ele achou esse cara, que uma vez que ele faz o replace e bota, ele faz o replace de uma vez só. Depois vai ver como fazer replaces de mais propriedades para o próximo Metro visuais.

## slice

Então o método slice, que ele vai fazer, funcionar basicamente como funciona também. Ela, nos arrays, que [a gente] viu. Ele vai ter um índice inicial e vai ter um índice final.

Então, como ele funciona na prática esse negócio, que o amigo Fernando? Se eu usar o slice, eu vou passar o índice que eu quero começar a pegar o valor, certinho. Quero começar no 22, então eu quero pegar saudando Aline. Então eu vou pegar partir do zero, 1, 2, 3; a partir do 23 eu quero pegar todos os caracteres. Então, o passo só o primeiro, ele vai trazer pra mim o "Nando", tá? Na transição só o n, n, aquilo.

Então eu preciso passar o próximo link, que é o que ele, o. Ele vai começar no 3, 4, 5 e 6. Só que ele não vai mostrar. Lembra [do] Array, que o último índice não mostra? Olha só, é exatamente isso que ele faz. Ele para no ensino D que está, só que ele não mostra. Então ele mostra: ele vai do 23 até o 26, mostrando 23 mais, de 26 ele não mostra, ele não traz pra gente. Novamente, ele criou uma nova sintaxe, que o principal não é modificada. Beleza?

## split

O próximo que nós temos é o split. O que o split faz? É, bom, o split recebe dois parâmetros: o separador e o limite. Eu tenho aqui a string, e o split, ele vai quebrar essa minha língua e vai transformar ela num array. Olha só: se eu não passar para muito frio, ele retornou array com a palavra inteira, ou com a string inteira.

Digamos que eu quero quebrar no n, por exemplo. Ele vai criar o array ali, só se Bruno ele. Aí ele vai remover tal de áudio, e o que eu quebro aqui, ele remove. Então removeu ele. O prazo é um parâmetro, né? O outro n, aí onde ele vai quebrar, também quebrou o n e colocou o dele. Agora eu tenho minha string, se chama "Fer", "a", "do".

Lembrando que ele cria também, o split cria um novo array. Ele não, ele não, não modifica a variável principal, pois tinha o principal altar. Até porque é uma que ele vai tirar um array.

## split e join: substituir todos

Aí o que acontece? Lendo aquilo lá, [do] Array, a gente viu o método, né? Então eu podia fazer, por exemplo, vou criar aqui um novo mandou, um novo Rita. Vai ser fácil fazer .split. Eu vou quebrar nem chamar o RR aqui. Olha só, ele criou pra mim um novo array. Vai, se lembra que o array, ele tem um método idiota em que ele faz o que? Ele junta. Ele une todas as strings do array.

Tudo que eu posso fazer, eu posso usar o array fé .join e juntar novamente com a letra n, que ele vai fazer para criar o meu nome novamente, porque eu quebrei Domenico split. Fiz um treino de hoje. Então olha só que legal.

Basicamente, quando você quer fazer isso aqui, funciona também quando você quer fazer substituição. Quando você quer fazer várias substituições, se lembra latino replace .replace? Ele substituiu Wayne, e substituiu Wayne Z, por exemplo, o que vai acontecer? Ele vai substituir, se vê que aquilo é substituí-lo, defende Fernanda filha de André. Porque não passa de um símbolo aparente. Aqui eu passei o segundo parâmetro. Ele substituiu para Fernando. Só que ele substituiu somente o primeiro.

Como faço para substituir todos? Olha só: Fernando .split. Eu vou quebrar não ele, e eu posso usar o split. E o, quando eu usei split, ele se transformou no array. Ele tem um método. Eu vou me juntar a ele com o z, e olha só que legal: ele vai substituir para mim todos os caracteres. Então, uma técnica que [a] gente pode utilizar para fazer a substituição em massa, no caso, o cara substituir todas as letras, ele dizer: eu posso usar os dois juntos. Eu, split, aí eu quebro ele no array, e uso de homem para juntar de novo com a outra letra. Está bem legal, né?

Bom, era esse eu querer mostrar para esse vídeo. Na próxima vez, que a gente vai continuar vendo mais alguns métodos de beleza. Era isso, um abraço e até.
