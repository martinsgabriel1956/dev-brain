# JavaScript Ninja: arrays (slice e splice)

Olá. Voltamos com o curso JavaScript Ninja. Eu sou o Fernando Daciuk, e nós estamos conversando um pouco sobre array. Vamos falar um pouco mais sobre algum dos outros métodos de array que você não viu ainda. É um deles que eu quero mostrar pra vocês agora: é o método slice, que basicamente faz o método slice? O slice. Ele vai muito olhar pra gente um pedaço do array que a gente seleciona.

## slice

Então, basicamente, como é que funciona? Vou criar o array aqui: 1, 2, 3, 4, 5. Criei o array com cinco números, e digamos que eu quero retornar... Eu quero retornar alguns, alguns elementos desse array. Digamos que eu quero retornar do item 2 pra frente. Como é que eu faço isso? array.slice. É um método que ele... Ele possui dois parâmetros. O primeiro parâmetro é o índice onde eu vou começar. Vai ser o primeiro, o primeiro desse array onde eu vou pegar. Eu, por exemplo, quero pegar o índice 1: 0, 1, 1, 2. Eu quero que vá até, até o final do array. Então eu só vou passar o primeiro parâmetro, e ele vai retornar para a gente, a partir do índice, todos os itens do array.

É isso que faz o slice. Como o método concat, não modifica o array principal. Como a gente viu anterior, no vídeo anterior, aqui, concat não modificou o array principal. O slice também não modifica. Ele retorna um novo array para a gente com os valores que a gente pediu.

Então, por exemplo, aqui, se eu quiser, se eu quiser, por exemplo, que ele retorne todos os itens do array, eu posso simplesmente usar o array.slice. Ele vai retornar todos os itens. Ou array.slice zero, que ele vai pegar a partir do primeiro, do primeiro, que é o item com índice zero, até o último elemento do array.

E se ele quiser, por exemplo, pegar os dois primeiros números do array, eu faço array.slice. A partir do zero. Eu quero que ele pegue slice zero. Eu quero que ele vá até o índice 1. Se eu quero que ele vá até o índice 1, o último, o segundo parâmetro que eu uso no método, se ele não retorna. Então eu preciso passar um índice após aquele que eu quero que ele retorne. 7. Então, mais ou menos assim: ele começa no zero e vai até o índice 2, mas o índice 2, eu mostro, 0, 1, 2, 2, e ele não vai retornar. Nesse caso, ele vai estourar. Então, o array com os elementos 1 e 2, que são primeiro o índice zero até o segundo índice, mas sem mostrar o segundo. Beleza.

Como faço para mostrar, por exemplo, do 2 até o 4, o índice? Então eu faço array.slice. Esse é o 4: 2, 3, 4 é o índice 3, mas o índice 4 é o número 5. Então eu vou me pegar do número 1 até o número 4, ou do índice 1 até o índice 4, e do 2 até o 5, mas ele não mostra, nunca vai mostrar o último. Então ele vai mostrar para a gente sempre 2, 3, 4.

Então, basicamente, essa é a funcionalidade do método slice. Ele retorna um novo array pra gente, não modificando array principal, desde o primeiro, o primeiro parâmetro é o primeiro índice onde ele vai pegar, o segundo parâmetro é o último índice, mas ele não mostra o último, beleza?

Você consegue também utilizar valores negativos. Então, por exemplo, se usa o array.slice, eu posso usá-la menos dois. Ele vai pegar os dois últimos itens do array, porque, basicamente, ele faz o array.length menos dois: cinco menos dois, três. O array, o número 3: 0, 1, 2, 3. Então o índice 3 desse meu array é o número 4. Então ele vai pegar do 4 até o final.

Basicamente, isso é dessa forma que funciona o método array.slice, array, array.slice e os livros. Então eu quero pegar o método do, do, do índice 2 para, índice 2 para frente: 0, 1, 2, 3, vai mostrar o 3, o 4, 5, está?

É assim que funciona. Se, por exemplo, tocar um valor inválido aqui, digamos que eu coloque a do dois. Eu quero que ele pegou índice 1. Ele vai entrar na reunião, porque isso vai começar no 2. Não tem como ele voltar para o índice 1. Então ele vai retornar para a gente array vazio. Beleza. É assim que funciona o método. Ele retorna para um trecho do arranjo, um pedacinho do array onde subir array, não modifica o array principal, beleza?

## splice

Sabendo disso, agora eu quero mostrar para vocês um outro método chamado splice, que a diferença do método slice pro splice não é somente o pezinho que fica ali em si pela diferença. O método splice, na verdade, ele tem muita coisa que é bem diferente do método slice. A primeira coisa que a gente precisa saber é que o splice, ele modifica o array principal, e ele pode tanto adicionar como remover itens do nosso array. Vamos ver como é que funciona, então não é só o nome. Então vamos ver.

Aqui eu tenho o meu array. Se eu passar aqui, por exemplo, o array.splice, digamos que eu cara remover, o primeiro parâmetro do... primeiro parâmetro do meu método, do meu método splice, ele vai especificar o índice e onde deve ocorrer a inclusão ou a remoção dos índices do array.

Então, basicamente, digamos assim que eu vou começar no índice 3, 15, índice 3 aqui: 0, 1, 2, 3, 3, 4. Se eu simplesmente passar o array... com o array.splice, é o índice 3. Olha aqui o que vai acontecer: ele retorna pra gente aquele teria do array, o 4, 5, que, na verdade, foram removidos do array principal. Olha só, você chamar o array principal aqui: ele não vai ter mais do 4, 5. Entendeu?

Então, basicamente, é: se você usar um único parâmetro com o método splice, é isso que ele vai fazer: ele vai retornar pra você. O próprio método vai retornar pra você aqueles valores que foram removidos a partir do índice que você colocou, e o array principal vai ficar modificado, não vai ter mais aqueles itens que você modificou, certo?

Vou te chamar de novo aqui: 2, 3, 4, 5, 6, 7. Depois de ainda mais músicas aqui do meu array. Adicionar mais músicas do meu array. Agora, por exemplo, se eu quiser remover, digamos, digamos que eu queira remover 3. O array, o cara morreu dois ou três e o quatro daqui. Como fazer? array.splice. Aí eu coloco a partir do índice que eu vou começar, o... quanto os elementos eu quero remover. Então, quero remover um, dois, três a partir do índice, para remover três. Então ele removeu dois e três ou quatro. E se ele chamar o array aqui, eu tenho um, 5 ou 6 e o 7, porque o 2, 3 e 4 ele simplesmente removeu o meu array.

Então, você vê que o splice, ele é bem diferente, apesar do nome parecido, mas ele faz uma ação bem diferente do, com muito cuidado ao utilizar os dois. Muito cuidado ao utilizar isso. Vai fazer bastante exercício com os dois para treinar bem e verificar bem o que acontece, qual a diferença real dos dois, dá pra gente não se perder na hora de utilizar quando, enquanto nós estivermos criando os nossos projetos ou fazendo algo em produção.

Então, o método slice, ele simplesmente retorna um pedaço do array, não modifica o array principal. O splice, ele remove do array ou adiciona — ele vai ver daqui a pouco como adicionar. Ele pode mais: usando um parâmetro, ele, ele remove daquele primeiro parâmetro, que é o índice do array, até o final do array; usando dois parâmetros, ele remove o primeiro parâmetro, venceu o segundo parâmetro vai ser a quantidade de itens que ele vai remover; da e que se ao passar mais parâmetros para o splice, ele vai adicionar itens a partir daquele, a partir daquele, daquele instante.

Então, por exemplo, removido o filme, agora índice 1 é o 5. Então, por exemplo, eu quero adicionar agora: array.splice, a partir do índice 1. Eu não quero remover nenhum. Então eu vou passar o zero. Eu quero adicionar a letra [a]. Olha só o que acontece. Não, não deu retorno nada, porque não removeu nada. Mas o array principal, olha só, a partir do índice... Índice, ele já colocou esse valor aqui, está? Então ele coloca esse valor como se fosse o filme. Ele começa a colocar os valores como se fosse a partir do índice 1. Isso é o índice zero. Ele joga os outros pra frente. Criou um esse cara que, se eu quiser passar mais, eu posso fazer. Pode fazer.

Quero colocá-lo, por exemplo, já coloquei o anel com o Paul Calder, o c e o d. A partir do índice, agora eu vou colocar a partir do índice 2, ele ficar depois do a, porque aqui o índice zero, 1, e o 5 o índice 2. Só que eu quero que o índice 2, ele seja agora o b, o c e o d, que venceu 2, 3 e 4, e o 5 vai vir depois o d. Olha só o que acontece: não removeu nenhum, porque o segundo parâmetro eu passei zero, pelo não remover nenhum item. E se eu chamar o meu principal, olha só: tem um, a, b, c e d, cinco, seis, sete. Entendeu como funciona? Então, então eu posso tanto adicionar como remover itens no array com o splice.

Agora, por exemplo, se eu quisesse substituir esses itens a, b, c, d por 2, 3 e 4, você pode ver. Eu tenho para eu voltar ao meu a retificar os números corretos aqui: é 1, 2, 3, 4, 5, 6, 7. Eu preciso aqui do 2 e 3 do 4. Você tem 4 isso pra tirar. Como eu faço? Resposta é simples. Aí eu quero que a partir do índice, certo, ele remova 4. Ele vai remover que esse é um índice zero. No índice, ele vai remover 1, 2, 3, 4, e a partir daí sim eu vou adicionar o 2, o 3 e o 4. Basicamente, sei que ele vai fazer a partir do primeiro índice. Ele remove 4 e depois no índice ele vai adicionar o 2, o 3 e o 4, como você aqui funciona. Olha só: retornou o array com os itens removidos, e no array principal ele adicionou 2, 3 e o 4. Olha só que legal.

Bem simples de entender, né? É um método complicado de se usar, tá, bastante complicado de se utilizar, mas é bem importante que você entenda como é que ele funciona, porque ele pode ser bastante poderoso na hora de criar os nossos programas em JavaScript.

Beleza, então era isso que eu queria mostrar para vocês na sala. Até a próxima aula, de nós vamos ver mais alguns métodos do array. Beleza? Até lá.
