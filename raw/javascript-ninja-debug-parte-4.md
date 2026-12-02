# Debug, parte 4: console.time, console.timeEnd e console.table

Olá, voltamos com o curso JavaScript Ninja. Eu sou o Fernando Daciuk, que nós estamos vendo como debugando o nosso blog, tá bom?

## Medindo o tempo com console.time

Uma outra coisa que queria mostrar pra vocês era uma forma de debugar o nosso código vendo quanto tempo o nosso código está demorando para executar. Se você tem um código aqui, é carregar e saber que ele executa bem rapidamente, se vê. Ele chega aqui, já executa rápida análise dá mais. Como você sabe que realmente o tempo que ele demorou para executar?

Por exemplo, vou dar um exemplo aqui de um código funcional, de um código imperativo, que é o código imperativo proporcional ao código que ele vai bloquear nessa thread. Utilizar um for, var i igual a zero; enquanto i for menor que cem, i++, console.log. Colocar aqui "calculando", só para lhe mostrar essa palavra "calculando". Vai mostrar teoricamente 100 vezes a palavra "calculando" no nosso console. Para... só mostrou 100 vezes, se bem que foi rápido. Ele mostra a palavra "calculando". Vou colocar aqui mil vezes pra você poder visualizar. Poderia colocar 10 mil vezes. 8, 4, 3, 3000, 3D, 61. Será que ele está demorando um pouco mais para poder calcular? Beleza, 10 mil vezes ele fez o nosso cálculo.

Você lembra que eu mostrei para vocês que, quando você tem um código muito grande, quando você... quando você tem um código imperativo dessa forma, você precisa fazer uma iteração muito grande de algo que vai consumir muito processamento de JavaScript. E você vai fazê-lo de forma síncrona, ou de forma imperativa, que ele bloqueia a tua... pede a tela principal do navegador. Você não consegue navegar enquanto aquele cara não está carregando.

Uma das formas de você medir esse tempo, é saber quanto tempo estava demorando para fazer esse cálculo, e você utilizar, por exemplo, o console.time, que você vai passar uma mensagem para ele. Então colocar aqui: "Calculando o tempo do for". E a gente sabe que não tem uma função de callback aqui. Esse código síncrono é um código imperativo. Ele vai executar todo o nosso código, todo esse for, antes de entrar no próximo console, na próxima linha aqui.

Então eu vou utilizar o console.timeEnd, com a mesma mensagem do console.time. O que o console vai fazer? Ele vai calcular. No console.time, ele vai iniciar um tempo, vai verificar, vai começar do zero aqui o tempo. Ele vai executar o nosso... as dez mil vezes que tem que executar. E o timeEnd vai dizer... como eu coloquei a mesma mensagem, ele vai ter que pegar o valor inicial, o valor final, vai fazer o cálculo para saber quanto tempo demorou esse nosso for para executar.

Vamos ver quanto tempo demora. Ela só está calculando: duas mil poucas vezes, cinco mil poucas vezes. Olha só: "calculando o tempo foi 2 mil seiscentos e 1961 pontos em 58 milissegundos". Ou seja, ele demorou dois segundos para executar. O console.time, ele mostra pra você o tempo que demorou para executar esse código. Então, basicamente, ele demorou quase três segundos, foi dois segundos 907.

Se eu rodar de novo, que ele começou a calcular: 3 mil, 8 mil, 810 mil. Demora em média três segundos para calcular, 2... 2 segundos e 800. Ele ter demorado aqui para calcular cada mil milissegundos é um segundo. Então tá demorando dois mil 8C 60 milissegundos, significa que ele está demorando 2,8 segundos, ou quase 3 segundos, para executar esse nosso código.

Uma das formas de você debugar isso é utilizando o console.time e o console.timeEnd, que ele vai dizer para você exatamente o momento do teu código, o momento que o código está sendo... quanto tempo com o código está demorando para executar.

## Visualizando arrays de objetos com console.table

A gente tem várias outras formas de utilizar o console para debugar o nosso código. Por exemplo, imagine que você tem... como criar um array. Esse meu array, ele vai dizer, por exemplo, um array de objetos. Esse objeto vai ser jogado aqui, que pode ser que alguma coisa faça, o que pode ser uma lista de compras.

Eu vou colocar aqui o item "arroz" e o preço: preço 10 reais. Não sei se era o pó de arroz, mas para simplificar. O feijão, o preço vai ser 20, cm que é um array de objetos. Os objetos, eles vão ter mesmo as mesmas propriedades. Mostrar para vocês como tem uma forma legal de borracha aqui. 12 reais. Colocar o macarrão. Colocar uma TV internet para você poder visualizar.

Então, se é um console.log nesse meu array, ele vai mostrar aqui meu array, os meus quatro objetos. Se eu clicar aqui no set, ele vai mostrar os quatro objetos, e se eu posso abrir cada um para ver o item e o preço de cada um, certo? Só aqui que concorda comigo, que sei que não vou visualizar, sou muito obrigado. Tem que abrir cada um para visualizar, para visualizar separado.

Tem uma forma melhor de visualizar isso. Tem... existe um método chamado console.table, que tem bom, que ele vai colocar o array numa tabela. E como eu tenho o array de itens, cada item, os itens, todos os itens têm as mesmas propriedades, ele vai montar uma tabela para gente, que está aqui. Olha só que loucura: quando ela executa aqui, ele montou uma tabela aqui no console.

Então eu disse que o índice zero do array, que é o primeiro, tem um item chamado arroz. Olha só, aí o preço, 10 reais. Segundo, o índice é o 21, o índice de número 1, que é o segundo, o índice que tem o item feijão, 20 reais. O terceiro aqui tem um macarrão, que é 12 reais, e o quarto, que é o 3, carne, 30 reais.

Então, olha só: é muito fácil de você visualizar uma tabela dentro do próprio console. Quando você fala, você utiliza o console.table, você consegue fazer uma visualização muito melhor do teu objeto, do teu array, no caso, quando ele tem propriedades iguais. Nesse caso, como ele tinha todos os itens lá, tem um item que tem preço. Então ele conseguiu mostrar.

Que se eu quiser adicionar mais um item, menos aqui, qual... vou colocar um peso. Colocar aqui um quilo, dois quilos de macarrão e meio quilo de carne, para você ter uma ideia. Olha só: a tabela vai ser montada também com esse valor. Então, olha que bacana: você consegue ter uma visualização muito melhor pra poder... para poder ver no console, ler tudo que está acontecendo no teu objeto. Está muito mais fácil de você visualizar. É uma outra forma que você tem também de debugar o que eu pode.

## Fechamento da semana 23

Basicamente, são todas as formas que você vai utilizar. Tem várias outras formas de debugar o seu código, mas, basicamente, o que você vai precisar mesmo é dos breakpoints. Lembre-se sempre de utilizar o código. Quando você utiliza breakpoint, pode ser ligado quando está montando objetos. Pode fazer isso aqui, e quando ele for montar o objeto, ele vai passar o que passou no console. Quanto tempo você pode colocar um código que está definindo valores aqui dentro do arrastão. Por isso ele colocou direto aqui, mas você consegue colocar o breakpoint de funções. Você consegue colocar o breakpoint, pois chamar a função [que] está sendo chamada utilizando setinha para baixo.

Então tem várias formas que você vai conseguir utilizar para debugar o teu olho, e teoricamente a ideia dela é que ela seja uma... um direcionamento para você, para você entender, no curso todo, o código, e entender todos os valores que tem no teu código, tudo o que está acontecendo na tua aplicação.

Qual era esse eu queria mostrar para vocês por enquanto. Quero dizer que o desafio da semana 23 já estava tirando, e você pode baixá-la. Nessa semana não teve nada, nada de conteúdo novo para visualizar além de debug, né? Mas a gente vai exercitar algumas coisas que a gente já viu até aqui, porque é bastante coisa que a gente viu. A gente vai tentar exercitar algumas coisas, criar... começar a criar alguns projetos para que você exercite, porque só assim você vai conseguir alcançar de fato o nível mínimo de qualidade, de reconhecimento e de entender de fato a linguagem JavaScript.

Para você chegar a esse nível, você precisa treinar muito, você precisa estudar muito, você precisa treinar bastante. Tudo aquilo que está vendo, você precisa fazer muito aquilo que está vendo. Você precisa treinar bastante, você precisa exercitar e escrever bastante código, ignorar [o] autocomplete do teu... do teu editor, do teu... da IDE que você utiliza, para que você consiga de fato gravar tudo aquilo que está sendo aprendido nas aulas.

Você aprende... ler muito conteúdo, e como é muito conteúdo, você só vai conseguir gravar de verdade se você fizer isso: você escrever várias vezes a mesma coisa. Por muito tempo estiver escrevendo aquilo, você vai conseguir aprender. O curso por aí vai te ajudar, e está te dando uma idiotice, vai continuar ajudando, te auxiliando a entender mais.

A ideia é que você consiga contar provas, se virar para está com você, não dependo de ficar olhando uma documentação, que você não dependa de ficar olhando uma parte específica da linguagem para você entender, que você já saiba o que faz cada parte, consiga da melhor forma possível resolver os problemas que você vai ter na aplicação que você... digamos que, tá bom? Então era isso.

Se já sabe, então, se você tiver alguma dúvida, me mandou e-mail pra mim, entrei em contato, o Maurício Rabi comenta. O grupo reconhece que você enviar pra mim, que eu vou ajudar você a entender as dúvidas, se ficou alguma dúvida. Nessa semana a gente vai trabalhar bastante ainda [o] que [a] gente já viu, pra rever e pra aprender, pra gravar melhor na nossa mente essas coisas que a gente já visualizou até aqui. Beleza? Agora é isso que eu queria mostrar pra vocês. Um abraço, uma ótima semana pra vocês, e até semana que vem.
