# Métodos de string onde podemos usar regex

Voltamos com o curso JavaScript Ninja. Eu sou o Fernando Daciuk, e nós estamos falando sobre as expressões regulares. A gente vai ver alguns métodos de string onde você pode utilizar regex.

## match

A gente já conhece alguns, que são mesmo o match, onde você vai fazer um match com a regex. Ele vai receber por parâmetro Anthony Jacques. Então, basicamente, como utilizar esse método match? Basicamente, você vai ter uma string, por exemplo Fernando. Você vai utilizar o match e vai tentar casar com alguma coisa. Digamos que eu queria casar com o nando: verificar se tem um n, seguido de um a, seguido de um n, é seguido de um [d], seguido de um o. Ele vai fazer o match. Se ele fizer o match, ele retorna com mais time.

Digamos que eu queira fazer um match aqui com a letra n, por exemplo. Ele vai fazer o match. Uma vez mais, se utilizar o formato global, com o g no final, ele vai fazer um match com todos os n. Ou seja, ele vai retornar um array com dois itens, nesse formato aqui. Basicamente, parece que você viu o match pra gente. Então ele vai retornar para a gente array, se ele fazer o match.

Por exemplo, se eu tentar fazer um match aqui com você, por exemplo, ele vai retornar null se ele não conseguir casar com nenhum caractere. Então é mais ou menos assim que o match vai pressionar: ou ele retornou o array com todos os matches que ele fez, ou ele vai retornar, vai retornar null, vai retornar null pra gente.

Então a gente pode utilizar esse verificações para verificar se a string que foi a entrada pelo usuário casou com uma determinada regex, ou vice-versa. Você pode utilizar o método do match, você tem isso. Você passa a regex de parâmetro no match, ele vai fazer a verificação se aquela regex se casa com essa string. Se não casar, retorna null; ou, se casar, retorna o array com a quantidade de matches que foram feitos.

## replace

Beleza. O próximo método, nós também já conhecemos, que é um replace, onde você pode utilizar regex, como o segundo parâmetro, mas, ou uma função. Essa função, que ela vai substituir o Baixinho, vai retornar o valor que vai ser substituído pelo valor fixo. E os parâmetros dessa função são as capturas que vão ser feitas na tua regex.

## split

Outro método que você pode utilizar, que ainda não viu, né. Já conhecemos, mas ainda não vimos utilizando com o método de split. Como é que funciona, então, o método de split pra trocar de regex?

Digamos que você tenha, por exemplo, o CPF 1 2 2 3 3 3 4 4, e você queira fazer um replace, e você queira quebrar isso. Vou fazer um split, por exemplo, no ponto, em que ele vai fazer... que ele vai converter esse cara num array, que vai quebrar o item em ponto, fazendo cada item ser um item do array, quebrando exatamente no ponto e removendo o ponto.

Mas, por exemplo, se eu quiser quebrar esse, esse CPF aqui onde os números, por exemplo, para que somente os números fiquem no array, e eu saiba todos quantos, quantos itens de número, né, ou quantos agrupamentos de número eu tenho na minha rede. Eu posso utilizar esta miniatura explica, dizendo que eu quero que ele quebre onde não é número, tá. Então, barra D maiúsculo, que ele vai fazer. Ele vai fazer o escolhido para mim: onde não é número, ele vai quebrar pra mim corretamente, vai remover o ponto. Olha só: o ponto que tinha, que separando 1 do 2 2 3, e o traço separando o 3 o 4, está.

Eu posso utilizar regex também pra fazer isso. Politicalha, que da hora. Então imagine a quantidade de coisas legais que ele não consegue fazer com isso. Gente vai ver alguns exemplos depois, mas só pra você entender que a gente já viu esse cliente, já sabe que ele converte, transforme isto pra array, né. Então é bom você saber que, como ele é um método de string, você consegue utilizar regex também pra fazer, pra fazer isso.

## search

Ainda existe outro método que a gente ainda não viu: é o método search. O método search, ele basicamente vai fazer uma busca, aí, está.

Então eu vou utilizar aqui o método search. Eu quero fazer uma busca, por exemplo, pelo caractere de ponto, que ele vai fazer. Coloquei search Serafim. 6. Ele vai trazer pra mim exatamente o índice onde foi encontrado aquele caractere ponto. E se ele não for encontrado? Se eu colocar, por exemplo, o f aqui, ele vai trazer menos um.

É basicamente como funciona o indexOf. Quem te viu lá. Se ele utilizar o indexOf ora aqui, eu quero verificar se ele tem um caractere ponto, né. Aqui, no indexOf, utilizo mais, ele vai trazer para mim o primeiro, o primeiro índice de ele encontrou aqui aquele caractere que eu passei no Enem. Que só no caso do search é que ele vai fazer: ele vai procurar pra mim aquele caractere, vai trazer também o índice. Só que com o search eu consigo utilizar uma expressão regular para fazer isso funcionar.

Outra coisa que é importante você saber também é que o search, ele independente. Ele independe se você utiliza a flag ou não, a flag g, global, não, porque ele vai fazer a busca até ele encontrar o primeiro item. Só ele encontrou o primeiro item, ele vai retornar o índice. Basicamente, o uso do indexOf, só que com expressões regulares, está.

Então, basicamente, tem quatro métodos de string em que pode utilizar com expressão regular, que: match, o replace, o split e o search. Os 4 métodos a gente consegue utilizar pra fazer substituição de strings ou busca em strings utilizando regex. Beleza.

Bom, no próximo vídeo vai conhecer o construtor, que te ouviu falar na primeira aula, quando eu estava falando sobre regex. No próximo vídeo vai ver sobre ele, como utilizar ele e alguns métodos também dele. Ok. Então é isso. Até o próximo vídeo.
