# Manipulando o state

Na última aula, executamos o switchNameHandler ao clicar; agora queremos manipular o state ao clicar. Então vou comentar esta instrução console.log, e poderíamos simplesmente fazer isto: this.state, alcançando esta propriedade state aqui, e, como mencionei, isto só vai funcionar ao usar esta sintaxe, senão this aqui não vai se referir à classe e, portanto, não vai conseguir alcançar essa propriedade state, mas aqui vai funcionar. Então this.state.persons, então talvez acessar a pessoa 1 e definir o name como Maximilian, meu nome completo.

## Não mute o state diretamente

Vamos salvar isto e vamos ver o que acontece se executarmos este código. Já recebemos um aviso aqui, mas vamos ignorá-lo por enquanto, e vamos clicar em Switch Name: nada muda, ainda vemos Max aqui. Bem, como eu disse, recebemos um aviso sobre isso: não deveríamos mutar, o que significa mudar, o state diretamente assim; o React não vai reconhecer isso e não vai captar essa mudança, então não faça isso.

## setState

Em vez disso, use um método especial que o React te dá; você também o acessa com this, e então é setState. Não definimos este método, mas lembre-se de que estendemos Component, e isso é disponibilizado pela biblioteca React, e o objeto Component acontece de ter um método setState. Este é um método que nos permite atualizar esta propriedade especial state aqui, e ele vai então garantir que o React fique sabendo dessa atualização e atualize o DOM.

setState recebe um objeto como argumento e vai mesclar o que quer que definamos aqui com nosso state existente. Então, se eu aqui definir persons como um array atualizado, ele vai mesclar isso com os dados existentes; então, se tivéssemos algum outro state aqui, que é algum outro valor, então isto não seria tocado, mesmo que só atualizemos persons. Não ficou claro o que quero dizer, deixa eu te mostrar.

Estou copiando persons e estou basicamente adicionando isto como uma propriedade no objeto que estou prestes a usar como minha atualização aqui. Então estou dizendo this.setState, e setState recebe este novo objeto, onde atualizo meus persons, onde só mudo a primeira pessoa, ou talvez também vamos mudar Stephanie, vamos mudar a idade dela para 27.

## A mescla

Agora, o que ele vai fazer, o que o React vai fazer por nós, é olhar para nosso state e ver qual parte dele estamos sobrescrevendo, mudando: persons. Ele não vai descartar o outro state, mas vai simplesmente mesclar o state antigo com o novo. Vamos sobrescrever persons, já que claramente definimos uma nova versão de persons aqui, mas vamos deixar o outro state intocado, porque não estamos dizendo nada sobre ele aqui, e ele não vai descartá-lo, o que, claro, é uma coisa boa; você não quer ter que atualizar tudo sobre seu state sempre que quiser mudar só um pedacinho dele.

Então, com isso, vamos agora ver o que acontece se salvarmos este arquivo. Se salvarmos agora e recarregarmos o app e eu clicar em Switch Name, observe Max e observe 26 anos lá embaixo. Você viu: é Maximilian e 27 anos. Agora o DOM foi atualizado, porque o React reconheceu que o state da nossa aplicação mudou, e isso realmente é uma coisa especial.

## As duas coisas que atualizam o DOM

Não há muitas coisas que levam o React a atualizar o DOM; na verdade, só há duas: mudar o state e o quê mais? Você já pôde ver em ação: props. Nós mudamos o state, isso é legal, mas tenha em mente que o que de fato exibimos para cada pessoa é definido neste componente Person, e ali não usamos state, e, como eu disse, poderíamos usá-lo com React Hooks, e vou te apresentar aos React Hooks logo depois desta aula aqui, mas, por enquanto, não estamos usando state aqui, mas no nosso componente baseado em classe, em vez disso. Aqui usamos props, e essa é a outra coisa com que o React se preocupa.

Se o state muda ou as props mudam, ele basicamente analisa o código que já renderizou no DOM e o código que renderizaria agora se fosse re-renderizar tudo, e então atualiza o DOM existente em todos os lugares onde precisa atualizá-lo para refletir seu novo state e suas novas props. State novo no App.js, props novas no Person.js.
