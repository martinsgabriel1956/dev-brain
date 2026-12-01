# Aula 4 – Os Dois Valores do Software

E aí, galera, beleza? Nessa aula nós vamos falar dos dois valores do sistema de software. Quais são os dois valores do sistema de software? São o comportamento, ou seja, a funcionalidade que você vai implementar no sistema, e arquitetura, ou seja, a estrutura do sistema. Esses são os dois valores que estão integrados dentro do sistema. E a pergunta que fica é: qual é o mais importante, o comportamento ou estrutura, ou arquitetura do sistema?

## Comportamento

Muitos programadores acham que o trabalho deles é o seguinte: é conversar com os stakeholders, são os interessados no sistema, para que eles nos digam quais são os requisitos do sistema, e a gente vai implementar esses requisitos como funcionalidades do sistema. Ou seja, a gente vai implementar esse primeiro valor, que são os comportamentos. E aí, se [em] um determinado momento esse comportamento não casa com os requisitos, a gente vai lá e conserta esses bugs, né, que são inconsistências entre o que o cliente quer, o stakeholders quer, e o que a gente implementou, que só tem um planeta. Mas isso é um grande engano. O nosso trabalho não é só implementar a funcionalidade, mas é também trabalhar com arquitetura, com a estrutura do sistema, que é esse o valor.

## Arquitetura

[O] que acontece, pessoal? O software é, por que que software [é] chamado software? Começa com a palavra soft, que quer dizer o quê? Maleável. Então o software, para ele ser soft de verdade, ele tem que ser maleável. E, para ele ser maleável, a gente tem que trabalhar na estrutura do sistema, na arquitetura do sistema, de arquitetura. Ou seja, se a estrutura do sistema for ruim, ele não vai ser software, ele vai ser hardware, ele vai ser dia... alterado. Então o sistema, ele tem que ser maleável, tem que ser soft.

Quando stakeholders muda de ideia e pede uma alteração, o custo dessa alteração tem que ser proporcional somente ao [escopo] dessa funcionalidade, e não o formato dessa funcionalidade. O que faz aumentar o custo de alteração é esse mismatch entre o escopo e o formato. Esse é o que faz com que o custo de mudanças vai aumentando ao longo do tempo, porque a gente não se preocupou com a estrutura. Ou seja, o escopo das alterações é sempre mesmo, ele sempre pede alterações do mesmo tamanho. Mas, como a estrutura do sistema está ruim, dependendo do formato dessa alteração, vai ficar mais difícil de encaixar aquela alteração. Então, pro stakeholder, [é] como se ele tivesse pedindo funcionalidades do mesmo tamanho para que sejam integrados o sistema. Para desenvolvedor que não cuidou da estrutura, é como se tivesse uma cadeia de peças de quebra-cabeça cada vez mais complexas de encaixar no quebra-cabeça.

## Qual é o maior valor?

Então a pergunta que fica é: qual é o maior valor do... o comportamento, que ele implementa as funcionalidades, ou estrutura, ou seja, arquitetura? A gente tende a pensar que o maior valor é o comportamento, é a funcionalidade. Da para executivos e dos gerentes, obviamente que vai ser funcionalidade, que não pensa como desenvolvedor. E, às vezes, nós, como desenvolvedores, seguimos esse pensamento de achar que o que importa é a funcionalidade.

Agora, existe um exercício mental que o Robert Martin coloca lá no livro Clean Architecture, [que eu] acho muito importante da gente fazer, que é pensar nos extremos. Imagina o sistema que tem funcionalidade 100%, certo? Esse valor de funcionalidade 100% e o valor de estrutura zero, ou seja, é impossível alterar o sistema, mas ele implementa exatamente o que o cliente quer. E o outro extremo, que é: ele não implementa o que o cliente quer, ou seja, em termos de comportamento, valor zero, mas a estrutura é completamente maleável, ou seja, consigo alterar esse sistema muito fácil. Qual que é melhor?

Pensa nesse sistema que implementa o comportamento que o cliente quer agora, mas é praticamente impossível de mudar. O que acontece, em geral, as features, certo? A gente quer experimentar coisas novas, a gente quer alterar o sistema. Nesse sistema, a gente não consegue alterar, porque [a] estrutura dele não permite alteração. Agora, o sistema [cujo] valor de comportamento é zero, agora ele pode simplesmente receber a funcionalidade correta e aumentar o seu valor, certo?

Então, com esse exercício de lógica, a gente consegue perceber que o valor maior do sistema é a sua estrutura, e não comportamento. Porque o que acontece? Você pode pensar assim: "Ah, mas não tem sistema impossível de mudar". Mas tem sistema que é praticamente impossível mudar, cuja estrutura do sistema, o valor dela é quase zero, e para esse tipo de sistema, [a] solução é quase jogar fora mesmo, porque a gente não vai conseguir fazer alteração nele. Então, espero ter-te convencido com esse exercício proposto pelo Robert Martin, que o mais importante do seu sistema [é a] arquitetura, e não as features.

## Lutar pela arquitetura

Só que qual que é o problema que aparece? Os executivos, as pessoas de gerência e etc. na empresa não conseguem ver isso. Então é para isso que você foi contratado: para você conseguir convencer os executivos de que arquitetura do sistema é muito importante, porque mais para frente ele vai ficar bravo com você [se] não vai conseguir alterar o sistema, quando você não cuida na arquitetura.

Tem o que acontece, pessoal: nós, como desenvolvedores, temos que lutar pela arquitetura. Sempre vai ser uma luta, e a gente não pode ser vencido. A gente tem que lutar pela estrutura do sistema e mostrar para os stakeholders, para os executivos, de que vale a pena investir na estrutura do sistema, [o] maior valor do sistema em comparação com o comportamento. Porque você é um stakeholders do sistema. O sistema é muito importante para você também, porque, se você quiser continuar nessa empresa, continuar gerando valor para essa empresa, você vai ter que cuidar da arquitetura.

Eu espero ter te convencido de que arquitetura é o maior valor que você tem no sistema, e na próxima aula a gente continua estudando as bases da arquitetura de software. Te vejo no próximo vídeo.
