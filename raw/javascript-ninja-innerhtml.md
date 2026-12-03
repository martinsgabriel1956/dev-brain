# innerHTML: getter e setter

Voltamos com o curso JavaScript Ninja, eu sou o Fernando Daciuk, que nós vamos dar início agora ao de número 31. Na aula anterior eu deixei um desafio para vocês fazerem, o desafio dar uma passada. Na verdade, já era parte para o nosso projeto final, que nós estamos agora chegando nas últimas aulas do curso.

Então nós já vamos dar início ao nosso desafio final, que é criar a nossa loja de carros. No último desafio, então, o que você tinha que fazer era criar um repositório, lá no repositório você organizar tudo o que a gente já tinha feito no desafio da semana 29 e colocar lá dentro. Abriu um pouco antes de mandar para mim a alteração com mais algumas adicionais que tinha lá na apresentação do desafio 30.

## O desafio final a partir de agora

Então, resolvi o desafio... o desafio, a partir de agora, vai ser individual. Eu não vou mais fazer a correção aqui online. A gente vai fazer... vai ser feita a correção individualmente, porque, na verdade, não precisa corrigir nada agora. A única coisa que vai alinhar algumas coisas, porque você já conhece a linguagem, você já conhece como trabalhar com JavaScript. Então você já sabe como fazer aquele desafio, como fazer funcionar.

O que vai ser passado aqui agora vão ser dicas para que você venha a melhorar o teu código, para que vem escrever de uma forma com que você consiga utilizar o teu código, o que você escrever no dia a dia, dá esse código que você escrever.

Por eu ter o desafio, ele vai servir como um site para os teus projetos do dia a dia, ou pelo menos como uma base de um projeto real, que de fato vai funcionar como um projeto de verdade. Você pode futuramente fazer projetos baseado nisso. Pode ser que você tenha que desenvolver alguns projetos parecidos com eles, então este vai ser um site para você entender como funciona o modo como você escrever teste. A gente vai ver ainda como fazer o teste.

Então eu vou acompanhando você daqui até o final do curso agora, é só para você conseguir botar para funcionar esse projeto, mas não tem certo e errado agora. Agora, a forma como você fizer, eu posso dar umas dicas de melhoria, umas dicas de como fazer melhor, de como poderia ser melhor. Mas o projeto nasceu, e o projeto que você vai fazer, é a única coisa que ele tem que funcionar da forma correta e que ele tem que ser escrito da forma... da melhor forma possível.

Então, sempre que você for escrever um projeto, pense sempre nas outras pessoas que vão... nos outros devs que vão mexer no seu projeto depois de você. Não tenha vergonha de disponibilizar o teu código online, que mostre o código mesmo, porque outras pessoas que implementam o código pode ajudar a desenvolver e melhorar ele. Você vai aprender muito mais com isso, e é compartilhando o código e colocando pra fora o teu código que você vai conseguir evoluir muito mais na linguagem, até que você consiga chegar no nível de qualidade em JavaScript, ok?

## innerHTML como getter

Ou então a gente vai falar um pouquinho mais. Eu quero mostrar mais algumas coisas pra vocês sobre o DOM, e a primeira coisa que eu quero mostrar agora, sobre uma propriedade chamada innerHTML. Essa propriedade innerHTML é um getter e um setter. Como ela funciona? Na verdade, quando você utiliza ela como um getter, ela vai te retornar a string do modo que você chama.

Então, por exemplo, vamos ver na prática, que funciona melhor do que eu ficar falando. Que tenho uma ideia em branco, vou começar. Então vou dar um start, que no projeto pegar mais bikes em branco aqui, e vou colocar... vou incluir o meu JavaScript, meu, meu ponto. Já está escrito aqui, que também tem branco, que tinha começar a fazer. Eu vou mostrar alguns exemplos pra você, está? `js/main.js`.

Já subiu meu servidor aqui, então você sabe: o navegador local, você subir na porta 9 mil. E está aqui simplesmente o meu body com o JS bem adicionado. Deu um código 200 aqui, no status 200, quer dizer que carregou corretamente o script. Então tem um blog, HTML, JavaScript funcionando corretamente.

Vou começar criando aqui. Aí é feito um padrão para todos os projetos que te fazem, que vai começar com IIFE, porque ela vai garantir que o nosso escopo se mantenha sempre no local.

Vamos ver como é que funciona, então, o innerHTML. Bom, você tenho uma com como atletas. Vou colocar um `data-js` para fazer a manipulação de JavaScript aqui da terra sem lei. Vou colocar aqui que vai ser o título, título de um bebê, que vai ser deparar com algum texto qualquer. Ok, ok. Me diga nada de mais até agora, certo?

Vou dar um pulinho aqui, que a minha diretora bonitinha, que acontece penando aqui no HTML 5. Criar aqui... igual `document.querySelector`. Então vou selecionar `data-js` main, ok. Selecionei aqui o main. Vou dar um `console.log(div)`, e dando um `console.log` ele vai mostrar essa div aqui.

Ok, ele vai mostrar que como mudou element, sem utilizar aqui, por exemplo, está offline. Ele vai mostrar como objeto, né, porque ela não é limite. Mas se a gente testar ele como `Object.prototype.toString`, só quer passar adiante como Deus desse método visto, ele vai trazer o tipo correto, que é o HTML... Element. Então ele trouxe como HTML, ele um elemento HTML mesmo, tá, beleza? Então a nossa div é um elemento HTML.

Pra pegar todo o conteúdo dela... digamos que eu quero pegar todo o conteúdo dela usando o innerHTML. Não é uma função, é uma propriedade, então você vê que não tem um parênteses. É uma propriedade, e essa propriedade ela traz esse cara aqui como o... e olha só: se você usar o `Object.prototype.toString`, que lembra que eu tenho piloto, você pode utilizar para qualquer tipo de objeto, que seja o melhor para os tipos. E isso não é bullying. Você consegue utilizar. Ele vai sempre retornar o tipo correto.

Então, como é que ele deve retornar? Como isso aqui. E olha só: percebi que o tipo dele, o tipo do... do resultado do retorno que o innerHTML traz, é de fato uma string.

## innerHTML como setter

Então o innerHTML traz pra gente. O mais legal é que você consegue utilizar o innerHTML tanto como um getter, que é pra pegar, para obter o valor, como como o setter, pra setar o valor. Então, nesse caso aqui, ele está funcionando como um getter, porque ele está dando valor.

Como é que eu utilizo ele como um setter? Setter... como que eu vou utilizar ele? Eu faço `div.innerHTML` igual, e aqui eu vou passar a minha string, que vai ser... é o HTML que vai ser colocado dentro da div. Então esse HTML que vou colocar aqui me substituiu quando eu disse.

Se eu colocar, por exemplo, um, sei lá, h2. Colocar um título dois aqui. Olha só o que vai acontecer: ele vai ser substituído pelo título 2. Está aqui, estava ou... o que o texto que tava antes, ano, tava antes, que ele retornou antes, e agora ele substituiu o conteúdo da minha div por um h2.

E você vê que, por mais que você coloque uma promessa, que você coloque uma string ali, ele vai converter automaticamente aquele objeto pra HTML. Você vê que ele já colocou automaticamente.

## innerHTML × textContent

Como se eu utilizar, por exemplo, o textContent, a gente, né? Digamos que, ao invés de fazer isso aqui, você faça `div.textContent = '<h2>título</h2>'`. Ele vai converter esses bacanas aqui no código, no código ASCII dele, para que ele não seja de fato uma abertura e fechamento de tag, para que isso aqui seja mostrado literalmente. Então, se usar o textContent, o que vai acontecer? Olha só: ele vai mostrar h2, título, h2. Bata até título 2 aqui para ficar igual.

Olha só: h2, título 2, h2, porque ele mostrou aqui como uma tela e mesmo. Então ele, como uma string, tá? Quando você... então textContent, ele vai utilizar de fato mais. Mas quando você usa o innerHTML, você pega o HTML do elemento. Quando você usa como getter, você pega todo o HTML que está dentro do elemento como uma string, e se você usa ele como setter, quando você atribui alguma coisa para ele, você transforma aquela stringzinha em que você passa e transformada em um elemento HTML.

Então você vê que eu usei o textContent, ele simplesmente passou aqui como um elemento normal. Para um passatempo que eu terei que fazer, terei que tirar o h2: `document.createElement('h2')`, fazer o `h2.textContent = 'título 2'`, ideia aqui que iria fazer de conta frente h2. Certo, é que vai fazer ele colocar dentro da div o título. La h2 ainda que HTML.

Mas, se eu quiser passar direto, eu posso utilizar simplesmente, invés de utilizar três linhas, utilizar uma única linha e passar esse HTML como bem, que ele vai substituir esse cara que está aí para colocar aqui o título h2.

## Manter o conteúdo com +=

E como faço para manter o valor que ele já tinha, ele tinha nessa aqui no final? Simplesmente posso fazer a atribuição com o valor... o operador de atribuição abreviada, que é a mesma coisa que fazer `div.innerHTML = div.innerHTML`, ou seja, tudo o que ele tem, mais aquele, sem ele, é exatamente a mesma coisa. Já viu como funciona o operador de... operador de atribuição abreviada.

Ele funciona exatamente: aqui ele troca isso aqui, ele troca isso aqui por isso aqui. Então, nesse caso aqui, ele vai manter o conteúdo que eu estou concatenando aqui, porque, como o innerHTML é uma string, eu posso concatenar. Então vou concatenar uma outra string, e quando ele adicionar aqui ele vai transformar em HTML pra mim, está?

Muito bacana. O innerHTML funciona muito... funciona muito bem e de uma forma muito prática quando você precisa adicionar isso. Tem alguns probleminhas que a gente vai comentar daqui a pouco, que você vai entender melhor o que é. O próximo vídeo nós vamos comentar mais sobre o innerHTML, sobre o que são esses problemas que ele causa.
