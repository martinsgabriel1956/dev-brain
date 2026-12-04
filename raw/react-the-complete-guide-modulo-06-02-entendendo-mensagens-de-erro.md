# Entendendo as mensagens de erro do React

Então vamos mergulhar nas mensagens de erro em aplicações React. No projeto em que você trabalhou até agora, no `nameChangedHandler`, vou adicionar um erro. No código ali onde atribuímos `person`, a pessoa atualizada aqui, buscamos `event.target.value` para pegar o valor que o usuário digitou. Aqui onde atribuí um valor, digamos que não estamos acessando `event.target`, que é o correto, mas `event.input`, que é incorreto.

Bem, digamos que cometemos esse erro. Agora, se você voltar à aplicação, à primeira vista parece funcionar: alternamos uma pessoa, ainda funciona, mas, se eu começar a digitar, na verdade recebemos um erro, e, no nosso fluxo de desenvolvimento, até recebemos uma exibição bonita do erro aqui no meio.

## Lendo a mensagem e a linha

Agora vamos focar na mensagem de erro à direita. Sempre role até o topo para ver sua mensagem de erro, e ali você vê *cannot read property value of undefined*. Você também recebe uma dica de onde isso ocorreu: em `nameChangedHandler`, `App.js`, linha 27, e isso é exibido de forma ainda mais bonita aqui no meio, você recebe destacado `event.input.value`.

Então esta linha parece estar incorreta, e não há propriedade `value` em `undefined`. Agora, isso simplesmente significa que a parte antes de `value`, então esta parte aqui, é `undefined`, o que é o caso, porque não há propriedade `input` em `event`. Agora, você ainda precisa descobrir sozinho que `target` é o correto, por exemplo olhando a documentação do evento, que é a... você pode olhar a documentação normal do evento de input do HTML, mas você recebe uma pista clara sobre o que deu errado e onde.

## Quando a mensagem é menos útil

Agora, às vezes as mensagens de erro são menos úteis do que esta, e mesmo que a mensagem de erro em si seja enigmática, na maioria das vezes você deve receber um número de linha útil, que permite voltar ao seu código e tentar descobrir o que há de errado nessa linha. Isso deve ser útil e deve permitir que você corrija o valor.

É assim que você reage às mensagens de erro do React: não fique com medo, não entre em pânico, muitas vezes essas mensagens de erro são realmente úteis, você deve lê-las e deve dar uma olhada nos números de linha para os quais elas te apontam.

Agora, e quanto a erros lógicos? Vamos dar uma olhada neles na próxima aula.
