# Module pattern, parte 2: revealing module pattern e closure

Olá. Voltamos com o nosso curso JavaScript Ninja, eu [sou] o Daciuk, que ainda falou sobre o module pattern. Agora nós vamos aprender um outro formato de module pattern.

## Revealing module pattern

Então, basicamente, o primeiro formato que ele aprendeu foi simplesmente criando um app e executando. E, fazendo isso, a gente vai ter todo o resultado aqui no nosso console; então ele vai ter todo o controle normal do nosso módulo.

Um outro formato que a gente pode utilizar é quando a gente precisa exportar algumas outras funções para usar fora. Então, como é que vai funcionar essas outras funções? Como esse outro método está... Basicamente, outro método se chama... se chama module pattern também, mas ele é mais conhecido como o revealing module pattern. Por que revealing module pattern? Porque ele vai revelar somente os métodos que a gente precisa.

Então você imagina que eu quero fazer com que o método getMessage, replaceCEP, eles sejam métodos exportados e que eu posso utilizar eles no app. Como é que eu vou fazer? Eu posso simplesmente, no final da minha função, e finalmente, retornar dizendo que sempre que eu acessar o getMessage, ele acessa também a função getMessage. Isso implica no acesso à função replaceCEP, e acesso à função replaceCEP.

Então, basicamente, isso aqui... como é que você vê? Que está executando aqui o app. Eu estou executando, e eu posso dar lhe aqui o window.app igual a app, só para poder ter o app no escopo global e a gente visualizar isso aqui funcionando. Imagine este pode ter, então posso chamar aqui oito ou nove dias de um lugar. Ele vai chamar normal o nosso código. Só que interessante é que agora eu tenho um window.app lá, porque eu expliquei o window.app, e você pode ver que o window.app, ele tem... ele tem essa função, certo? Pois tem essa função. E se eu executar essa função, ela tem um retorno. Eu posso utilizar o window.app ou somente é possível executar. Olha só: eu tenho um objeto que tem dois métodos, que é o getMessage e o replaceCEP, que são exatamente os dois métodos seguintes. Estou aqui.

Então, por isso o nome do método se chama revealing module pattern, porque ele vai revelar. Ele vai fazer... ele vai revelar esses métodos que a gente precisa.

Se você não quiser que a pessoa que esteja utilizando não... que seja... se você quiser que ela não tenha acesso a esses outros métodos aqui, esses outros métodos para data, ou o código que tem quando você chama que o app, se você não quiser isso, quer dizer que ela acesse direto de objetos, então aquilo que você faz: você basicamente executa a função. Quando você chama, quando você exporta ainda um window.app, e que, no momento em que você for acessar o app, ele já vai retornar diretamente um objeto, porque você já está executando, passando o valor de retorno para o window.app, e está fazendo isso. Então você retorna este objeto aqui, que tem o getMessage, replaceCEP, que você consegue utilizar isso aqui.

## Closure

O replaceCEP, por exemplo, que o que ele faz? Ele simplesmente troca tudo o que tiver com CEP na mensagem, fazendo a limpeza do CEP. Isso aqui vai funcionar, por exemplo, se eu colocar CEP aqui. Basicamente, vai ser a mensagem que ele vai estourar em branco, porque não tem nada que no século XXI. Colocar 1 2 3 4 5 6, consulte o CEP, e utilize novamente o ISP. Olha só: ele vai utilizar 1 2 3 4 5 6, porque aqui tem um conceito que a gente já viu.

A gente já viu, mas a gente ainda não falou muito sobre o que é esse conceito, não, desse conceito de closure, né? O que é closure? O que significa closure? Esse nome significa que sempre que você tem uma função, está? Sempre que você tem uma função JavaScript, ela cria um contexto. Quando você cria uma outra função dentro dela, essa outra função que está aqui dentro, por exemplo, WEP, é ter acesso a tudo que está aqui dentro, no caso, tudo o que vai estar dentro da função, e também é tudo o que está fora. E tudo o que ele chamar de fora, essa função, ela consegue guardar pra si. Esse conceito se chama closure.

Então, o que acontece aqui? Você... você vê esse método replaceCEP. Esse método replaceCEP, por exemplo, ele está usando essa função, que recebe... a função que ele recebe, e basicamente faz o quê? Se você utiliza o valor que ele recebe, ele pega o $inputCEP, certo, o valor dele, e faz o replace, trocando tudo aquilo que não for dígito por espaço em branco, certo?

Só que, quando a gente está chamando aqui o app.replaceCEP, o que acontece? Aquele cara não existe, né? Se eu simplesmente colocar aqui 1 2 3, chama aqui. Até que ponto isso é certo, e passar aqui, porque o CEP que é mentira vai substituir. Aqui não vai acontecer. Ele consegue pegar o valor de 1 2 3, ainda que eu não submeta. Por quê? Porque, como uma função replaceCEP, ele está dentro do app, que está sendo executado aqui. O replaceCEP está funcionando como uma closure e está baixando no valor de click, certo?

Quando você executa o replaceCEP aqui, quando você executou um replaceCEP, que manda ele trocado, e ele vai executar essa função, ele consegue ter acesso àquele input. Ele consegue ter acesso àquele valor, ainda que eu não tenha acesso direto a ele. Através desse meio de cinco métodos, esse meu objeto, ainda que eu não tenha acesso a ele, eu consigo, porque ele funciona exatamente com este conceito de closure, que em JavaScript é uma função que consegue acessar todo o escopo que tem fora dela e consegue guardar esse valor. Consegue esconder esse valor, de segurar para ele esse valor, para que eu possa acessar depois.

Então esse conceito de closure é bastante importante. Esse nome que vai utilizar bastante ainda. [A] gente vai ter alguns exemplos, a gente vai treinar para falar sobre closure. A gente vai tirar bastante algumas coisas sobre estar nesse desafio da semana 29, e a gente vai... a gente vai testar bastante coisas também. Vou passar alguns exercícios para vocês poderem exercitar aquilo. Quem está vendo o sistema de modo direto, para vocês tirarem dúvidas, para ver se realmente ficou claro aquilo que foi passado aqui, que é um conceito bastante importante, prova que vocês precisam pegar para que a gente possa começar a olhar testes: como funciona testes, como fazer testes em JavaScript.

## Fecho

A gente vai acabar passando de 30 aulas mesmo; era para ser 30, mas não tem problema. A ideia do curso é que realmente seja um curso que você possa aprender JavaScript de verdade, aprender como funciona de fato script, e conseguir se virar sozinho com a linguagem, principalmente utilizando o padrão, e de forma correta, e utilizando testes. A gente vai continuar em contato ainda depois que acabar o curso, mas a gente vai ter alguns... algum... algumas aulas não mais pela frente. Vai ter um caminho legal pela frente pra gente continua havendo alguns padrões legais, ok?

Bom, o desafio da semana 29 já está lançado e já está no vídeo. Baixe o desafio e resolva o desafio. Se tiver alguma dúvida, já sabe: mandou e-mail pra mim, abra uma ficha lá no vídeo lambe, vou comentar muito, pois acho que eu vou ajudar você a resolver o seu problema. Ok? Bom, era isso que eu queria mostrar por hoje. Um grande abraço, tem uma ótima semana e até semana que vem.
