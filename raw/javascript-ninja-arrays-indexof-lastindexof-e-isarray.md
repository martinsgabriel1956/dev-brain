# JavaScript Ninja: arrays (indexOf, lastIndexOf e isArray)

Olá, voltamos com o curso JavaScript Ninja. Eu sou o Fernando Daciuk. Nós estamos falando sobre alguns métodos de array. E agora quero mostrar para vocês sobre o método indexOf, que faz o método ainda que se olhe lá. Todo mundo sofre.

## indexOf

Basicamente, é um pouco diferente dos 12 métodos que tiveram até agora, onde a gente passa uma função para eles por parâmetro, que faz uma e faz essa função. Na verdade, o método indexOf procura se um valor, ele existe no início do array.

Então, basicamente, o seguinte: eu tenho uma ideia. Tenho um array com alguns números, está, exemplificar aqui: três, quatro, cinco. Eu vou dar um console.log. Por exemplo, array.indexOf, é que eu passo o limite político do valor bruto procurando. Então, por exemplo, está procurando três. Aí eu vou verificar se o indexOf verifica se existe três. Nesse meu array, existem três, existe um museu em que ele retorna.

Olha essa leitora: dois. Por... porque dois? Na verdade, só ele retorna o índice. Onde está esse cara que dentro do meu array. Então aqui o índice zero, o incio, o 22. Então eu tenho o valor é 13 meu array. Ele está no 22. Meu array, tá. Ele está na posição 2, na posição onde 22 1 0 e 1 1 2 2 3, tá, tá.

E se não existir, o que acontece? Se o ensino existir, ele vai retornar menos [um]. Está dizendo que não existe aquilo e ensinou a array, que é gente que pediu ou perguntou onde está.

Então, isso é que a gente consegue fazer verificações. Por exemplo, tem lá um array com meu sobrenome. Vou colocar aqui, sei que o cara está lá, vai ele ficar aqui. Se eu tenho o F, chefe, por exemplo, ele vai dizer que menos um, que eu não tenho, seja, eu não tenho chefe. Mas eu tenho que ser, por exemplo? Sim, eu tenho, sim, ele está na posição 2. Eu tenho, sim, eu tenho o e, ele está na posição 4 do meu array, tá: 0, 1, 2, 3, 4. Então, basicamente, é pra isso que serve a função, ou método, indexOf do array.

Mas uma outra coisa que eu queria mostrar é o que só ele tem um segundo parâmetro, que é onde você consegue buscar e onde você diz o endereço off onde ele deve iniciar a busca. Então, por exemplo, digamos que eu quero começar a buscar partido do elemento 2. Aqui está o cara. Eu vou pesquisar pelo lá, por exemplo. indexOf: existe o ar? Mencionei, existem no estado 21. Só que eu quero pesquisar, por exemplo, partir de 22. A partir do 22, existe o ar? Aí ele vai dizer que não existe. Entendeu? Se eu colocar a partir do início, ele vai dizer que existe e está exatamente no 21.

Então, basicamente, são dois parâmetros que você passa pro indexOf, e esses dois parâmetros são exatamente esse aqui: o valor que você quer procurar primeiro, array. Ele vai te retornar um índice. E, se você quiser, você pode passar a partir de qual é se você quer começar a procurar. Se você não especificar esse valor, e vai começar a procurar no início. Beleza? Vou começar a procurar no começo do ano.

Então o método do indexOf foi bem simples. É basicamente isso que ele faz. A gente consegue fazer verificações com ele: sim, o valor da bola bate bem no meu array, faça alguma coisa. Então a gente vai verificar se ele é maior que menos um, por exemplo. Ele vai retornar true ou false pra saber se aquele valor existe, a menos um, né. Ou seja, lá existe aqui no meu array, porque ele sempre vai detonar o início do ano. E se ele for igual a menos 1, significa que não existe. É igual a menos um, não é falso; não é igual a menos um porque existe.

Então, se eu quiser saber se existe, ou verifique se o meu valor no Minnesota é maior que menos um, porque ele pode ser um índice zero. Se eu colocar o D, por exemplo, ele vai retornar. Ele vai dizer que o D e índice zero está. Ou seja, sempre que ele for maior é igual a zero, ou menos 1, ele existe dentro do nosso array, ou ele foi encontrado dentro do nosso array. Basicamente é isso.

## lastIndexOf

Outro método é o lastIndexOf. Que faz o lastIndexOf? Exatamente o que faz o indexOf aqui. A diferença é que ele procura do início, e, desculpa, ele procura do final por início.

Então, o mesmo esquema: ele vai dar o início normal do array. Procurar o IP aqui. Ele vai visitar 23, ou 0, 1, 2, 3. Ele não começa a contar no final, está: 0, 1, 2, 3, 8 na área 2. Ele começa o índice, ele retorna ao normal da receita.

Por exemplo, se eu quiser pegar esse índice do array aqui, eu quero pegar o array com esse índice, que eu posso fazer aqui, vai inglês, e verificar se o índice existe. Aqui no meu array, eu quero trazer aqui qual o item que eu estou procurando, por exemplo. Vai colocar um ponto e vírgula dentro do console.log. Ele vai retornar o Wii. É porque é aquilo que eu fiz: eu peguei o índice que eu pesquisei usando o lastIndexOf pela letra. Aí ele existe e está no índice 0, 1, 2, 3.

Basicamente, eu falei isso aqui antes, 3 qualquer o item 3 aqui, e ali não tem uso nenhuma estatística oficial. Mas foi só para mostrar para você, porque você pode fazer isso ou algo parecido.

Basicamente, ele busca no final. Tem o mesmo esquema, o mesmo esquema do indexOf, que ele começa a procurar. O segundo parâmetro, ele disse para começar a procurar a partir de 1, a partir de um índice específico. Por exemplo, se eu quiser procurar a partir do 0, 1, 2, por exemplo, vá procurar no 2 0 2 0. Se você passar o 2 aqui, ele vai retornar menos... Por exemplo, se eu passar o 2 aqui, vai começar a procurada para que 0, 1, 2, a partir do C, do C, D. Ele vai procurar. Se eu tentar Chauí, ele vai dizer que não existe isso. Se eu procurar a partir do 3, aí ele acha, e disse que estava no 23.

Agora, se eu quiser procurar, por exemplo, a letra K a partir do 3, ele vai dizer que não existe. Mas se eu não passar nenhum, como ele pega no final aqui do array, ele vai achar e vai dizer que o Caio está no 25. Está bastante fácil, né.

Então um indexOf, ainda que só, eles vão procurar um item no meu array específico, o que eu passar como primeiro parâmetro, a partir do valor que vou passar no segundo parâmetro. Se no indexOf eu não passava o segundo parâmetro, ele procura do início, e no lastIndexOf, se eu não passar o segundo parâmetro, me convence a procurar do final do array. Beleza?

## Array.isArray

Ou próximo, o método que ele usa um museu, o método que tem no construtor da... O que faz esse método? E daí verificar. Agora, por exemplo, tem um array que eu vou utilizar o construtor: Array.isArray, e vou passar o meu array, que ele vai dizer se isso aqui é uma reunião. Está basicamente retornando o falso aviso foi aqui que serviço. Por exemplo, se eu passar um objeto, ele vai adorar falso. Se eu passar ok, ele vai estourar a qualquer uso disso, uso disso aqui.

Lembra quando a gente utiliza typeof para... Ele retorna objeto. Então, em alguns momentos, você vai precisar saber, ou precisar, precisar verificar se aquele item é de fato a lei. E quando você utiliza o typeof, você acha que ele vai retornar isso aqui para você. Mas uma mentira, não retorna. É pior: ele vai retornar para você dizendo que o array é o objeto. Não é mentira. O objeto. O array, só que tem diferença de objeto e tem diferença de array. Está o objeto de relatório objeto pra ele história objeto Singleton se mesmo número ele retorna número, valores booleanos ele retorna booleano. Só que para objetos horríveis, ele vai retornar exatamente a mesma coisa, vai dizer que é sempre um objeto. Está no chão também, ele retorna normalmente.

Ele sabe que eu estou lendo, que eu comentei com você isso quando eu estava falando do pacote Office. O pior foi ele. Ele consegue verificar o tipo de valores primitivos. Valores primitivos, você pode usar ele sem problema nenhum. Mas quando você vai usar com objetos, tome muito cuidado, porque ele retorna ao objeto para array.

Como quem resolve isso? Resolve usando o método que eu acabei de mostrar, o método isArray, que tem no construtor Array: passou a régua aqui por parâmetro para saber se é um array mesmo. O meu aqui para dizer que o array vai adorar sua beleza. Eu queria mostrar para vocês, e até o próximo vídeo.
