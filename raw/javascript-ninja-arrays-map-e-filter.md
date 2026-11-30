# JavaScript Ninja: arrays (map e filter)

Olá, voltamos com o curso JavaScript Ninja. Eu sou o Fernando Daciuk, que é agora nós vamos falar sobre um outro método de JavaScript chamado map. Vamos conversar um pouquinho sobre o método map. Que é o método map? O que ele faz?

## map

Bom, como você na prática, que eu acho que na prática fica mais fácil, pegar ou criar o array aqui, como sempre: o array com cinco itens. Segue o método, o método que ele faz... o método map. Ele recebe uma função por parâmetro, que ele vai fazer o quê? Ele vai percorrer. Ele vai percorrer todo o array, como o método forEach faz, como os outros métodos que o faz, every, some. Ele vai percorrer aquilo e vai percorrer todo o array, por todos os itens do array. Mas exatamente como o método forEach. Só que ele vai retornar para o novo array com os valores que eu tinha escolhido aqui.

Então, basicamente, os parâmetros que ele recebe, basicamente os mesmos do forEach, que é o item, o índice e o array, o array, e mesmo o array final, e você pode. O retorno desse cara, ele vai ser: se ele quiser retornar só o item, ele vai retornar o item novamente. Ele vai passar por todos os itens e vai retornar só o item que... que tinha, só para você ver o arquivo aqui, olha só.

Então ele tem aqui o meu array. A minha variável map, que faz o array.map, passa uma função como parâmetro, que recebe três argumentos: o item, o array, e vai estourar o item. Então, basicamente, o que ele faz é... map. Fiz o item, mas vi que não existe. Então, basicamente, ele vai se tornar um array, novo array pra gente. Não é o array nosso aio modificado.

Vocês chamam aqui: os arrays são iguais, mas é um novo array que ele queria pra gente, como o clássico, ou novo array que ele queria, porque aqui eu posso modificar esse valor, e ele não modificou o valor do array original.

Então, por exemplo, eu quero fazer todo o item vai somar um: todo item vai retornar o item mais um. Ele vai fazer: ele pega cada item do array. Ele pegou só dois; pegou dois, somou três; pegou três, somou um, 4; 4, 1, 5; 5, 6. Então, basicamente, ele faz alguma operação, ou qualquer coisa, com todos os itens do array. Ele passa, ele faz essa instrução aqui com cada item do array, faz uma vez, até que o array seja todo passado por dentro do map. Ele vai passar um item por vez dentro da função. Entrou aqui primeiro, aí ele fez mais um: 2. Aí entra mais uma vez: entrou o número 2, +1, 3, e por aí vai, até que ele chegue no último item do array.

Então, basicamente, isso que o map vai fazer, e ele retorna pra gente array. Como você viu, ele não modificar o array principal: o array principal está aqui, 1, 2, 3, 4, 5, e o outro array ele colocou aqui.

Se eu quiser, pode se tornar o item do array. Eu posso entrar qualquer coisa, que eu consigo pegar o índice, que também quero que use, e tem sido trocado pelo índice. Eu quero que ele retorne o objeto, aquele que ele entrou em um objeto que seja o... que seja o índice dele. E eu vou colocar aqui: o index recebeu o endereço dele, e o item vai receber o item roubo. Um objeto que tem uma propriedade index, que vai receber a variável index, uma propriedade item, que vai receber o item. Então, basicamente, ele disse que vai fazer um item 2, 22, tem 3 x 3, tem 4 x 0, e tem, basicamente, isso que ele faz.

Então, o método, ele percorre todos os elementos do array de uma forma que você não precisa utilizar um for. Você não precisa utilizar... Qualquer diferença, basicamente, do map pro forEach aqui que o map, ele já retornou o array para você. Com o forEach, que você tem que ter o array, passar um valor pra ele, fazer qualquer tipo de coisa.

Pra fazer essa questão aqui, se fosse fazer com forEach, como seria? Seria array.forEach e function. Seria basicamente a mesma função, só que o retorno da função seria... eu deveria fazer o quê? Criar um novo array... array. Aí sim: array.push, aqui eu colocaria o meu objeto: no mínimo vai receber o Winning, e o item vai receber o item. E aqui o item, index e o meu array. Beleza. Então seria basicamente isso aqui que você vai fazer. console.log array, só para você poder visualizar aqui. E olha só: o array aqui e o novo array que eu criei, com um criado com um map e um criado com forEach. Beleza.

Estava só bastante simples. Você vê que a gente consegue utilizar o método, e ele já retorna para a gente. Então Rui, o item eu preciso retornar. Então, basicamente, o que ocorre: quando você vai usar, quando você vai usar outro? Basicamente, forEach quando você quiser só esperar pela Rui e fazer qualquer alteração. Encerrei e o map quando você quiser operar diretamente dentro do array, mas gerando uma barreira para você. Então, basicamente, essa a implementação que a gente vai utilizar tanto do map quanto do forEach.

## filter

Um outro cara que a gente pode utilizar também: o método filter. Que faz o método filter? Ele basicamente faz aquilo que o map... vai criar um filtro aqui e outro filtro. Ele faz o mesmo esquema: recebe uma função também, recebe os mesmos parâmetros, que tem index e array. Só que ele filtra os itens no array.

Por exemplo, ele vai gerar um novo array para a gente, mas eu quero que ele gere o array, eu quero que ele gere um array que o item seja maior que 2, por exemplo. Portanto, é um console.log aqui: ele vai filtrar esse meu array. Isso só vai trazer pra mim e disse que sou mais que 2. Eu tenho 2 aqui. Ele só vai trazer, então, do 13 pra cima. Então, basicamente, é isso que eu fiz. Ele vai fazer.

## Encadeando map e filter

E o mais legal é o seguinte: você consegue utilizar ele, o map e o filter, basicamente juntos, digamos assim, né. Então, por exemplo, você vai fazer lá o teu map: array.map, é que eu queria uma function. O map vai detonar o array, certo? O retorno do array. Eu quero que cada item seja somado, colocar o item, cada item seja somado. E aqui no filter, eu quero que ele só retorne pra mim se o item for maior que 2, certo?

O que eu posso, o que eu posso fazer aqui? O que eu posso gerar um novo, novo item, ou colocar aqui, por exemplo, aqui vai até o 5. Vou colocar aqui o item: item + 10. Eu vou colocar aqui: se o item for maior que 20, porque, se eu retornar só o filter, nesse caso aqui, ele não vai retornar nada pra mim, certo? Porque o array mesmo, esse meu... Ai guerra aqui, o array, esse amigo aqui, você pode dizer que ele não modifica, certo? Ele se mantém o mesmo, por mais que o filter retorne qualquer outra coisa. O map também tolhe qualquer outra coisa. O map vai internet, então, 11, 12, 13, 14, 15. Principalmente esse, o filtro não vai retornar nada.

O que você pode fazer? Você consegue... Você consegue encadear esses métodos. Olha só que legal: basicamente, o map, ele vai somar 10 em cada item do array. E o filtro que eu vou fazer, eu quero que ele pegue array que ele criou [no] map. Olha só que legal: o arranjo que ele criou com o map, e filtra ele, e traga só ele do 11 e 15, né. Só os que forem maiores do que 13, por exemplo. Ele vai trazer 14, 15. Que só, olha só, se eu mostrar que o map, o filter, dê um console.log no filter. Ele vai trazer pra mim 14, 15. Ou seja, eu consigo utilizar o map pelo filtro junto, eu consigo utilizar fazendo isso por aqui, porque no JavaScript eu consigo encadear esses métodos.

Eu poderia fazer isso aqui: pegar o método do filtro. Olha só, vai dar um... espero que mandou mal, não está cabeça agora. Mas era só pegar aqui, no retorno do map, a Apple o map é onde ele fecha aqui, e já encadeia o filtro aqui. Ou seja, o map vai receber o retorno do filter quando eu chamar o map. Olha só que loucura: ele vai retornar pra mim 14 ou 15, porque ele fez o map, retornou esses valores; logo depois, com o retorno desse cara, ele fez o filter. Então eu encadeei esses dois métodos juntos.

Só que é bacana: ele já disse que o cliente consegue fazer isso, como retorno já é array, e o array tem um método filter. Eu posso encaixar aqui, então, esses caras e fazer com que ele retorne pra mim é o único valor desse cara que está sendo filtrado.

Beleza, então, basicamente, era isso que eu queria mostrar pra vocês nessa aula. Queria dizer, então, que o desafio da semana 13 já está lançado, já está no rabo. Você pode baixá-la. Se você tiver qualquer dúvida com relação a alguma coisa que foi dito nessa aula, o que foi feito aqui, você pode falar comigo. Gente, teve bastante coisa nova. Gente, vai focar bastante nos exercícios da semana 13 ali, pra pegar bem essa parte dos métodos do array. Se você tiver alguma dúvida, mandou e-mail pra mim, abrir uma issue no vídeo ou no seu reconhecimento, você pode comentá-la. Qual a sua dúvida, que eu vou ajudar você a resolver o problema ou a dúvida que você tiver. Beleza, então era isso. E até semana que vem, na próxima aula.
