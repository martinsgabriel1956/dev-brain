# Aula bônus: introdução e métodos depreciados

Olá, tudo bem? Voltamos, então, com o curso JavaScript Ninja, e o meu nome é Fernando Daciuk, e, conforme prometido, a gente vai ter hoje a nossa aula bônus, que essa aula bônus... bom.

A última aula, que vocês perceberam, que foi aula 33, foi a última aula do curso. Foi a última aula com um desafio do curso, está? E foi decidido que a gente faria mais uma aula, que seria uma aula bônus, para que eu pudesse passar alguns assuntos um pouco mais específicos, de alguns detalhes que talvez ficaram para trás na hora de fazer o curso, ou que talvez não deu tempo de falar, mas que são bem importantes também pra gente continuar. E para você seguir o aprendizado com JavaScript.

Então, a ideia dessa aula específica é que a gente veja algumas coisas que nós não vimos durante o curso, ou que a gente viu e talvez isso pode ter ficado subentendido. Então a gente vai tirar dúvidas, a gente vai tirar algumas informações aqui, e eu vou mostrar pra vocês algumas coisinhas aqui.

## Métodos depreciados

Então, eu vou começar pelo seguinte: eu vou mostrar pra vocês os *deprecated* métodos, que são esses métodos. Toda linguagem, ela tem funcionalidades, digamos assim, que com o tempo elas podem ficar depreciados, ou obsoletas, ou com o tempo elas podem ser removidas da linguagem. E isso acontece por vários motivos. Isso pode acontecer porque aquela funcionalidade, ela foi criada de uma forma que a forma como ela funciona não resolve mais um problema; da forma como ela funciona, está gerando mais problemas para aquilo que a gente tem hoje.

Então, as pessoas que desenvolvem a linguagem, que cuidam da linguagem... JavaScript é uma linguagem praticamente criada, cuidada, mantida pela comunidade. Então, as pessoas que estão à frente, a comunidade, vão dando dicas sobre isso. Com a evolução que a gente tem na internet, a gente vai entender essas, essas dicas desses em sites, daquilo que realmente é bom na linguagem, aquilo que é ruim, e aquilo que vem sendo tirado e vai virando... porque ele estava ficando obsoleto, e vai sendo removido da linguagem com o tempo.

O JavaScript é uma linguagem que tem mais de 20 anos, e nesses 20 anos pouca coisa mudou. A gente viu, algumas aulas anteriores, o uso do `use strict` aqui, que foi criado, aquela diretiva, e existe exatamente para reparar, remover vários problemas que a gente tinha com a versão anterior de JavaScript, que era o ECMAScript 3, e a versão que a gente usa hoje aqui, que a gente aprendeu no curso, é o ECMAScript 5. Então ele usa isso. Ele veio exatamente para resolver esses problemas que o ECMAScript 3 tinha.

E para que ele pudesse resolvê-los, e a gente pudesse utilizar o ECMAScript 5 de uma forma que também não afetasse o uso do ECMAScript 3... então, códigos obsoletos, códigos antigos, que ele utilizou ECMAScript 3, que você não deve utilizar nesse formato, mas muitos códigos ainda funcionam nesse formato. Para que esses códigos não quebrassem, foi criada uma diretiva, então, que é mais simples, uma string, chamada de `use strict`, para que o browser, que ele executasse, ele tivesse rodando em modo estrito. Ele entendesse aquela diretiva, aquela string ali, ele passasse a executar os métodos dentro daquela, daquela função onde está o `use strict` de uma forma estrita, né? Removendo os problemas, dando, disparando alguns erros pra mostrar pra você que é o que não mostrava aí, para mostrar que ele tem um problema, disparando alguns erros, né, como a gente viu também.

Então, é isso que acontece com esses métodos. Então, eles vão ficando obsoletos, eles vão ficando... Eles não são mais úteis para a linguagem. Eles podem mais atrapalha do que ajuda. Eles são removidos da linguagem. É sempre importante a gente estar ligado nesses métodos.

Eu vou colocar na descrição do vídeo o link para essa página que está aqui, a página da Mozilla, na MDN, que mostra exatamente quais são os métodos do JavaScript, e quais são as features obsoletas, e os métodos, ou as features, ou pode ser uma função, pode ser um operador, que pode ficar obsoletos. Aqui tem algum uso; ele mostra alguns operadores aqui.

Não é uma coisa que você precisa ficar olhando todo dia, não é algo que você precisa se preocupar. Tudo o que a gente mostrou no curso está dentro dos padrões do JavaScript. Tudo o que você viu no curso você vai poder utilizar sem problema algum. Não se preocupe, não tem nada do que aprendeu no curso aqui nessa parte de métodos depreciados, mas invariavelmente alguma outra coisa pode aparecer aqui. Então é importante que você, que você, de vez em quando, verifique essa página que eu vou deixar pra vocês o link lá, que vocês vejam quais são os métodos que podem ter algum tipo de problema, e que tipo de problema esse método pode gerar.

Aí, então, você vê que os métodos daqueles têm links. Então você pode clicar aqui e ele vai abrir o link de uma nova, uma nova página. Tenho uma nova aqui do RegExp. Isso aqui, na verdade, é uma propriedade que você poderia utilizar com o objeto RegExp, né? Você poderia pegar aqui os cosméticos que ele fazia... isso aqui foi depreciado. Mas a gente aprendeu que, usando `replace`, a gente pode utilizar isso aqui com `replace`, é, e fica muito mais fácil de você fazer `replace`s.

Mas o que está dizendo aqui: as seguintes propriedades estão depreciados, no caso, mas isso não afeta o seu uso em `replace`, somente strings. Que é exatamente como a gente aprendeu. Então, no método `replace`, eles vão continuar sendo usados como string normalmente. Eles estão obsoletos para você utilizar como propriedade do método. Então, tudo aquilo que a gente viu no curso, tudo aquilo que a gente aprendeu no curso, é útil, ainda está utilizado. Eu estava antenado depreciado. Você pode continuar utilizando sem problemas.

## ES6

Mas, e o ES6, o ECMAScript 2015? Essa nova forma de escrever JavaScript... o que vai acontecer agora com o ES5? O curso todo ficou obsoleto? Não. O ES6 era uma nova forma. Ele traz coisas, bastante coisas novas. Ele vendeu bastante features novas pro JavaScript, mas ele não tira, não remove a funcionalidade de nada que já existe hoje no Mac, mas sim o que ele faz é facilitar várias das coisas que a gente tem hoje, né?

Eu não vou me aprofundar muito bem como escrever ES6, até porque essa aula bônus era pra apareceu uma aula rápida e só alguns detalhes que eu quero mostrar pra vocês. Mas a gente vai ter algumas novidades em breve sobre o ES6, e eu vou deixar vocês atualizados, está? Mantenho o teu cadastro no curso JavaScript Ninja atualizado, que você vai poder ficar sempre ligado dessas novidades.

## Performance

Falando nisso, a gente pode... a gente vai falar [de] um dos assuntos que foi comentado, que foi pedido pra gente falar, sobre performance, que a gente vai conversar um pouquinho sobre a performance no JavaScript. Como trabalhar com plataformas, como deixar o vosso código mais rápido, ele fazer, ele executar mais rápido. Nosso código, que o JavaScript dirige muito rápido. Mas como fazer ele executar muito mais rápido e ter muito mais esperto formas.

Quando a gente estiver trabalhando com JavaScript, é uma das coisas que a gente vai aprender hoje, e como fazer *uglify* de código, que é difícil de fazer. É exatamente isso que está dizendo esse nome: significa feio. Então eu, ele é mais ou menos enfear o código. A gente vai remover partes do código que a máquina não necessita, e ela não precisa para fazer a leitura, mais que... mas que deixa um, pode deixar o teu código um pouco mais pesado, está? Aí a gente vai ver quais são esses, esses métodos, está?

Aí, então, começar: eu tenho um diretório de performance aqui. Você vê que eu tenho um diretório em branco. Eu vou mostrar alguns exemplos sobre performance pra você. Só que vou mostrar isso no próximo vídeo, porque, para não ficar muito comprido os vídeos, não vou diminuir um pouco, vou deixar eles com no máximo 10 minutos. A gente está dando mais de oito minutos. Então a gente vai deixar, a gente vai ver se sob fogo fato no próximo vídeo, beleza? Abraço. Até lá.
