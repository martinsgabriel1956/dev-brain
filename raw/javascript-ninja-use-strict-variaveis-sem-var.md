# use strict: criação de variáveis sem o var

Olá.

Voltamos com um curso JavaScript Ninja, eu sou o Fernando Daciuk, e após fazer a revisão do desafio da semana 15, agora a gente vai conversar sobre a diretiva use strict, esse tal de use strict.

## A diretiva e o ECMAScript 5

Basicamente existe uma diretiva que você vai utilizar no JavaScript. Ele foi introduzido a partir do ECMAScript 5. O ECMAScript, digamos assim, é como se fosse um consórcio ou um lugar onde eles criam os padrões para a linguagem JavaScript.

Então a linguagem JavaScript, na verdade, se você for ler a história, na real o JavaScript se chama ECMAScript, que é o ECMAScript que é o que, é o que diz o que vai entrando no ECMAScript. O que vai fazer parte, que tipo de métodos. Que tipo de funções. Que tipo de objetos vão fazer parte da linguagem. Que tipos de coisas não vão fazer parte da linguagem.

Então assim, a partir daí começa o ECMAScript 5, ou seja, os mais novos, se eu não me engano a partir do IE 8, eles já, já, já rodam ECMAScript 5. Antes dele rodava com ECMAScript 3. E esses métodos, quem está aprendendo, que a gente está vendo aqui no curso, são todos relacionados ao ECMAScript 5. Tem algumas coisas que funcionam ainda no 3, mas na maioria, ECMAScript 5, que funcionam em um dos IEs mais modernos, IE 8 para cima. No Chrome, no Firefox, sempre funciona assim, desde versões bem anteriores.

Então basicamente assim, essa diretiva é excelente. Ela foi inserida na parte 5 pelo seguinte: o JavaScript tem alguns problemas, como a Radio antiga havia alguns problemas, que a declaração de, de variáveis, quando você declara no escopo local sem utilizar palavras-chave, ele declara a variável de escopo global. Instruções que [você] não viu ainda, quem te viu vai conhecer agora por causa do use strict, [que] não deveria usar mais íntima e conhecer para saber como ela funciona e por que elas existem, mas que não deveriam usar, que são eval e with. A gente vai conhecê-las hoje também por causa do [use strict]. A gente vai entender um pouquinho mais sobre o que essa diretiva está. Então vamos entender na prática o que acontece com essa diretiva.

## Variável sem var dentro da IIFE

Então eu tenho aqui o meu, um diretório de exemplos aqui. Tenho um index, eu tenho os meus arquivos JavaScript, está no index aqui, eu incluí o main.js para poder fazer os nossos testes no browser. Vou abrir um arquivo em branco, vou subir os servidores que completam o que eu fiz da última vez, na última aula.

Ele não está mostrando nada aqui no console. Aumentar um pouquinho, foi aqui para facilitar a visualização. Aqui na nossa página HTML, com o nosso, com nossos scripts incluídos aqui. No body, esse é outro, fiquei por causa de uma extensão do Chrome que é inserida. Não ligo pra isso aqui. O quem inseriu foi até que isso foi até o meio dia. Então tá.

Ele não está mostrando nada no console, não pedi para mostrar nada ainda, certo? Então ele vai fazer o seguinte: você lembra que a gente vai sempre procurar começar os nossos scripts com uma IIFE, para manter o que é o escopo local. Basicamente, qualquer diferença de escopo local com escopo global: você declara uma variável aqui dentro, declara uma variável name chamada Fernando Daciuk. Você dá um console.log nessa variável name. Ele vai mostrar pra mim o meu nome, porque está dentro de uma função auto-executável. Ele vai executar, essa variável faz parte desse escopo, ou seja, essa variável, ela não é vista fora dessa função. Aqui você vai tentar dar um console.log de name. O que vai acontecer?

Eu tinha essa var, essa, eu tinha essa variável aqui no escopo global antes, eu tinha colocado o nome Fernando. Por isso que ela manteve esse nome Fernando. Se eu criar um name aqui em branco, ele vai trazer para mim um valor em branco, que eu vou criar uma outra variável aqui chamada myName. Você lembra, ela. a gente conversou na última aula: aqui, variáveis que já foram criadas, ela se mantém quando você cria Alice completou Baltar. Você vai ver, eu estou criando aqui myName. Eu não tinha criado ela ainda, então dentro da minha função.

Se você clicar aqui no nome do arquivo, exatamente na linha onde ele está mostrando para você o console.log, ele, onde ele mostra para você alguma coisa no console, ele vai te levar para esse arquivo aqui, exatamente na linha onde está mostrando isso. Então eu vou clicar aqui. Ele está mostrando que essa linha, console.log de myName, está imprimindo o Fernando Daciuk. Olha só, cliquei aqui e ele direcionou: Fernando Daciuk. Mas lá de baixo, ele tá, ele está me dando um erro dizendo que myName is not defined, tá? Ou seja, aqui fora da função o myName não está definido. O myName foi criado aqui dentro.

Só, o que acontece se ele pegar esse cara sem utilizar o var? Se eu não utilizar o var, o que vai acontecer? Ele vai criar aquela variável global, porque eu não utilizei a palavra-chave var, simplesmente por isso. Então muito cuidado quando você não utilizar a palavra-chave var nas suas variáveis por aqui: a tua variável vai ser criada no escopo global, e isso vai causar um problema lá, lá na frente.

## O que o use strict muda

Por isso a gente já viu o que isso tem de diferente, bom. Uma das coisas que ele faz é não deixar isso acontecer. A ti ti ti ti lança, ela te lança de cara um ReferenceError. Quem é esse cara? Quando você declara com valentia, ela te lança de cara um ReferenceError quando a variável é declarada sem o var. Então, por exemplo, aquilo tudo leva a nada como var aqui dentro. Fora da função está dizendo que ela não existe. Ela não está definida, nem mesmo a Tiffany está. Como eu faço para utilizar direitinho o bom líquido use strict? Eu vou utilizar ela sempre no escopo onde eu quero dizer que aquele corpo vai ser um escopo restrito. Onde é que esse corpo, ele vai ter esses problemas que o JavaScript tem, que o JavaScript trazia no ECMAScript 3, resolvidos pra gente.

Então, digamos assim, para manter a compatibilidade com a versão 3, você não faz nada, você simplesmente, você simplesmente escreve o código normal. Quando você está escrevendo ECMAScript 5, ou você está escrevendo JavaScript, você está rodando o script em um browser que reconhece o ECMAScript 5.

Então quando você utiliza a diretiva use strict, o que ele vai fazer para você, essa magia está basicamente: é uma stringzinha, string normal, que ela não faz nada. Basicamente, se eu sabia que, se você colocar isso em qualquer lugar do teu texto ou do teu script, não vai fazer nada. Se você não atribuir a uma variável, não vai mostrar nada; se você não der um console.log, não vai mostrar nada. Se você não mandar mostrar, mandar fazer, ela não vai fazer nada.

Ela é basicamente uma diretiva que vai dizer para o browser que a partir dali, ou naquele escopo de função — ela tem que ser a primeira coisa que aparece no início da tua função —, dizendo que tudo o que tem aqui dentro dessa função vai estar em um escopo estrito, mas tem escopo restrito, ou seja, tudo o que está aqui dentro é para ser corrigido os problemas que tinham na época do ECMAScript 3. E um dos problemas que a gente tinha era quando a gente declarava uma variável sem utilizar o var: ela declarava no escopo global, e eu conseguia acessar esse cara de fora.

Mas quando a gente faz isso com o use strict, olha só o que acontece. Ele lança para a gente um ReferenceError dizendo que o myName falha. Mas olha só onde ele lançou o erro: ele lançou dentro da função e não lançou fora. Ele não lançou aqui no console.log dizendo que myName is not defined. Ele disse que eu mais nem menos nada de, de dentro da função pública, porque eu estou atribuindo um valor para uma, para uma variável dentro da minha função. Aqui eu estou atribuindo um valor à primeira variável sem utilizar a palavra-chave var. Por isso, não, ele vai acusar a gente dizendo que aquilo é um erro, que você não pode fazer aquilo.

Olha só, se eu colocar o var, ele vai mostrando o nome embaixo. Obviamente ele vai mostrar o eu, como ele estava mostrando.

## Escopo da diretiva

Sim, a diretiva use strict, assim, a diretiva, ela vai funcionar no escopo de você, como se colocar a diretiva aqui, por exemplo, fora da, fora da função. Ela vai funcionar para toda a função aqui. Se eu criar um name2 aqui, por exemplo, agora, acho que só deu um console.log no name2. Olha só, ele vai dizer que name2 is not defined. Porque é? Porque o use strict agora está aqui em cima. Ou seja, ele está pegando todo o escopo global, tá? Todo escopo do meu arquivo, ou do meu estúdio script, do meu código aqui. Por quê? Porque ele não está, ele não está dentro de uma função. Ele tá pegando no escopo global.

## IIFE com use strict dentro

Então assim, basicamente, são duas coisas que a gente vai sempre utilizar daqui pra frente: a IIFE e o use strict dentro da IIFE. Por que dentro da IIFE? Porque a gente não sabe se vai, a gente pode ter no nosso, no nosso código, no nosso site, na nossa aplicação, códigos de terceiros que não estejam com use strict, ou que não estejam testados no novo formato e com ECMAScript 5. Isso vai acontecer, o que vai fazer quebrar esse código de terceiros. E você vai ter que você resolver por conta própria, ou você vai ter que pedir para esse terceiro — que você tem uma biblioteca ou qualquer eu, ou qualquer outro código —, você tem que pedir para quem escreveu esse código resolver o problema pra você.

Então assim, a gente vai trabalhar nunca fora da IIFE, sempre dentro da IIFE. Os nossos códigos vão ficar sempre aqui dentro da IIFE. A gente sempre vai utilizar a partir de agora a diretiva use strict. Você vai ver que nos desafios a gente vai ter também, a partir de agora, sempre essa diretiva use strict, porque sempre que tiver alguma variável não declarada, sempre que quem tiver qualquer outro tipo de problema, a gente vai ver que o use strict vai, não vai deixar esses problemas passarem direto. A gente vai receber um erro ali. A gente vai ter que resolver esse erro, tá bom?

A gente vai continuar falando sobre o use strict, que eu vou mostrar algumas outras coisas que a gente não deve utilizar, e algumas outras coisas que ele trata também, não deixando, não deixando problemas acontecerem. Mas no próximo vídeo. Beleza? Até lá.
