# JS no browser: parâmetros da IIFE, window, alert, with e prompt

Olá. Voltamos com mais uma aula do curso JavaScript Ninja, e após a revisão do desafio da semana 19 agora vai começar de verdade. Falar sobre JavaScript no browser.

## Passando parâmetros para a IIFE

A primeira coisa que eu quero mostrar pra vocês é: a gente já conversou sobre a IIFE, que é aquela função autoexecutável. Agora eu quero mostrar para você como a gente pode passar parâmetros pra ela e quem deveria passar parâmetros pra ela. Então vamos lá.

Bom, basicamente eu tenho aqui a minha IIFE. Criei um arquivo aqui, index.html, o meu script aqui nele. Esse e-mail já está estável, e vou usar aqui o main.js para mostrar para vocês que quem deve utilizar pode passar parâmetros para [a] IIFE.

Então, aquilo tem uma estrutura básica de uma coisa que aqui sempre que acontece. A gente viu que no browser a gente tem o objeto window, certo? O window, que ele é referência à janela aqui do navegador, certo? Objeto. Então ele tem várias propriedades, vários métodos, vários objetos pendurados nele, que é esse cara, objeto global. E em alguns momentos a gente vai precisar utilizar esse cara pra fazer alguma coisa. Eu vou mostrar algo que a gente vai utilizar do window.

Vou mostrar algumas coisas do window, mas assim: quando eu preciso utilizar um objeto global, ou algo que está fora do nosso alcance local, que não está na nossa, não está aqui dentro da nossa estrutura local, a gente pode passar um parâmetro. E aqui, da mesma forma que a gente executa e fica utilizando seus parênteses aqui no final...

[...]

## Métodos do window: alert

...o objeto window, ele tem alguns métodos. Eu vou mostrar pra você quais são alguns dos métodos que a gente vai utilizar ou não. Outra talvez a gente nem vai utilizar eles, mas é interessante você conhecer alguns métodos.

Um deles é o window.alert. Você provavelmente já deve conhecer o window.alert. O que ele faz? Ele dá uma mensagem na tela do portátil. Você colocar um ponto alert, e eu vou passar aqui a mensagem que eu quero fazer. O que quer o alert? Alert, essa caixinha que aparece aqui. Olha só: ele aparece essa caixinha de alerta com a mensagem que eu passei, um botãozinho de OK.

Basicamente, uma mensagem de mensagens de alerta que você vai dar, porque o usuário dificilmente hoje em dia precisa utilizar o alertado. Em várias bibliotecas [a] gente consegue fazer com CSS e consegue deixar algumas usar e fazer os estilos bonitinhos para editar, para não precisar utilizar o site, que ele bloqueia toda navegação. Então, para você não precisa bloquear a navegação, você vai utilizar outros formato. Interessante conhecer e entender, saber que existe, mas não necessariamente vai utilizar.

## with

Como o with. Quem te viu, que ele serve para diminuir a quantidade de vezes mesmo [que] a gente vai chamar um objeto. Por exemplo, se eu tiver um objeto, por exemplo, o objetivo é passar um objeto. Nesse objeto tem também um objeto que tem uma prop p2, que também é o objeto que tem uma prop3, que tem um valor.

Por exemplo, eu poderia utilizar o with Object ponto prop1 ponto 2, certo, e fazer com que dentro do escopo do with pegue aqui o prop3. Ele deveria retornar para mim, certo? Ou seja, o with teoricamente iria fazer para diminuir.

Só que, como ele tem alguns problemas, alguns efeitos colaterais, ele está sendo removido do JavaScript. Ele funciona ainda por questão de retrocompatibilidade, para não quebrar algumas, algumas aplicações que já existem hoje, mas ele está sendo d para quem detalhes, está sendo removido do JavaScript, está? Então, em breve ele não vai funcionar mais nenhum browser. Então é importante que você não utilize ele. É importante saber, conhecer você, porque você vai ver alguns, alguns códigos que vai utilizar ele, mas não é legal utilizar ele. Não é uma boa oportunidade boa para se utilizar o with.

## Tudo o que está no window é global

Você viu que a gente pode utilizar tudo o que tiver na window. Outra coisa que queria mostrar para vocês é: tudo o que tem na window a gente pode utilizar também sem chamar o window. Tudo o que tem no window, tudo o que são os métodos de window, a gente pode chamar ele sem dizer que ele é um método de window, chamando diretamente uma função, que são essas funções globais aqui, porque ele vai funcionar exatamente da mesma forma como se ele tivesse utilizando também o window.

Por que ele funciona dessa forma? Porque todos os objetos globais, eu não preciso referenciar ele. Se ele não referencia, o JavaScript vai entender que eu estou tentando puxar aquela propriedade de window. Então não é obrigatório eu colocar o window aqui antes das minhas, as minhas propriedades, está bom?

## prompt

Além da propriedade alert, eu tenho também uma propriedade, um método chamado prompt. O que faz o prompt? Lembrando que eu posso utilizar o window ou sem o window. O prompt, ele vai fazer uma pergunta, basicamente, se aqui. Ele vai esperar uma resposta. Então, o que acontece? Para onde foi que a resposta foi que um pouco mais assim.

A ideia do prompt é que ele tenha uma pergunta na tela, você consegue responder, e que você cancele ou que você dê OK. Então, basicamente, o prompt. Como que você utiliza essa mensagem? Você pode colocar no if, por exemplo: e se a resposta for OK, você pode colocar aqui esta pergunta. Resposta OK. É sim. Se não for OK, resposta não OK. Está aí. Então, basicamente, isso que acontece.

Com o prompt, eu fiz o prompt, fiz uma pergunta. Dê uma resposta, dê OK: resposta OK. Se eu clicar em cancelar, ele vai dar resposta OK.

## if e else de uma linha

Então você pode ver: da mesma forma que eu uso o if de uma linha, eu posso usar também o meu de uma linha, de uma linha. Não precisa também do DAC das chaves aqui. Funciona igual a if. Ela significa que essa linha do if é a próxima linha. Ele vai ignorar se foram ela, se ele vai continuar no if. Mas a próxima linha é que eu colocar aqui.

Se eu colocar, por exemplo, um console.log aqui, ele vai mostrar sempre, porque ele não está dentro do if e nem está dentro do else. Então a resposta não OK. Sempre. É, se eu deu um OK, OK, OK. Resposta aqui é sempre. Então esse cara aqui vai mostrar sempre, porque ele só entende uma linha quando você não utiliza as chaves.

Beleza? Se você, por segurança, quiser utilizar as chaves, você pode utilizar. A ideia é que a gente não precisa utilizar esse else, como já disse em algumas condições de desafio. A gente não precisa utilizar essa gente, utilize no máximo um if. Em alguns casos talvez a gente precise, mas a gente vai tentar evitar ao máximo. Se e quando for utilizar, tentar utilizar no máximo ifs de uma única linha. Beleza?

Bom, era isso que eu queria mostrar pra vocês. Esse vídeo, no próximo mês vai continuar vendo algumas outras coisas legais de ídolo, beleza? O abraço chega até lá.
