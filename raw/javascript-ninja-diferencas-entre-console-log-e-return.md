# Diferenças entre console.log e return

Olá, voltamos com um curso de JavaScript Ninja. Nós estamos fazendo aula bônus. Estou só falando naquilo que estou acompanhando você agora. Nessa última aula do nosso curso JavaScript Ninja, é uma outra dúvida que eu percebi que as pessoas ainda têm: sobre a diferença de quando utilizar `console.log` e quando utilizar o retorno de uma função.

Então, eu vou explicar agora, eu vou explicar agora para você o que acontece. Mas, resumindo: sempre, numa função, você deve utilizar pra retornar um valor, ou então ele, nunca o `console.log`.

## Uma função que só faz console.log

Eu vou mostrar pra vocês, que eu imaginava que você tem uma função. Você vai passar aqui infantil. Você vai passar aqui o valor que você vai mostrar aqui, um `console.log`. E, nessa função, vou verificar o `Object.prototype.`, e vou passar aqui o valor para verificar se é igual o object. Se ele for igual a isso, então ele vai ser um número por dia. O servidor iniciadas, para você poder visualizar o que acontece aqui.

Aqui estou verificando, vão verificar se alguma... gente já viu sobre o destino do vídeo. Prototype, não acredito que já viu. Sim, nós já vimos, então, sobre o objeto do produto infantil, em que ele vai verificar se ele retorna sempre mais cheinha. Então, a gente pode utilizar o colo para dar, para ver que esse método é passar um outro valor. Como diz esse cara, do método The West Wing, para saber o tipo exatos dele. Estão gentilmente em castelhano. Muita gente pode utilizar a função assim. Você vê que ele não está utilizando a... então eu estou utilizando o `console.log` para poder te mostrar a diferença.

Então você chama, não vai passar, por exemplo, depois de ser chamado para passar treinando. Por exemplo, eu estou passando o mineiro, que estou passando, mas ele deve mostrar no console pra mim true e false. Conversei isso que ele mostra, mostra false, false. Ele acha que ele está olhando aqui e validação. Eu vou passar pra China, está? Aqui, para ver se é chamado. Eu estou fazendo besteira aqui. Alguns minutos, porque sabia que estava fazendo alguma besteira. Então, um primeiro objeto minúsculo. E agora, se tirar daqui, executem. Beleza. Ele mostrou tudo e mostrou a falsidade. Tudo que acontece.

## Atribuindo o resultado a uma variável

O que acontece é o seguinte: ele está mostrando o console da forma como o esperado, está? Só que, basicamente, em vários momentos, eu não vou utilizar isso aqui no console. Imagine que eu queira atribuir uma variável dessa, que depois vou colocar aqui uma variável. Então isso não é igual. Sim, você que deveria retornar pra mim, correto? Você chamar, disse que isso não quer a minha variável. Ver o que isso aqui vai mostrar. Você deu um `console.log` na máquina para mostrar essa variação. Colocar aqui um título só pra você poder visualizar mais fácil.

Então, coloquei `console.log` vezes na mão, que essa variável, que serve a função, vai passando mal. Você, que deveria mostrar true, e olha só: disse que deveria receber o valor dessa função. Ele recebe `undefined`. Por que que ele recebia `undefined`? É aqui que vem a grande sacada: funções devem sempre retornar valores utilizando a palavra-chave, está?

Aqui ele está fazendo isso: está passando um `console.log` na função. Dele, ele vai mostrar no console. Só que, se você quiser, por exemplo, utilizar no `alert`... eu quero mostrar, cara, atribuindo uma variável, usar depois. Quero mostrar isso aqui no `alert`. Board aqui. Falamos que só tem um parâmetro. Se eu quiser mostrar no ano que ele vai mostrar `undefined`, porque ele vai mostrar `undefined`, porque a função não retorna nada. Ela só está mostrando no `console.log` o valor.

## Para que serve o console.log

Então, o `console.log`, ele serve somente para você debugar. Ou seja, para você visualizar no console alguma informação. Você nunca deve utilizar o `console.log`. Esqueça o `console.log`, por exemplo, em produção. Você vai sempre utilizar o retorno, e nunca o `console.log`. E quando você vai utilizar o console? Um console, quando você quer visualizar o número.

Então, por exemplo, você chamar do jeito que está aqui. Vou manter do jeito que está aqui pra você poder visualizar. Ora, só aqui está retornando true, false. Ao centro, ele tornava o Alex. Você executar agora, ele vai ter um lastro, só que no começo ele não mostrou nada. Porque ele não mostrou nada? Porque eu estava com um console todo dentro da função, e era este `console.log` que estava executando quando eu chamava isso, não era de fora. E esses aqui fora, e esses número aqui também, porque estava mostrando true, false, true, e o terceiro outro era desci no aqui.

Então, o que acontece agora? Eu preciso visualizar o valor desses números. Como é que eu faço? Agora eu posso colocar um `console.log` aqui. Vocês, o `console.log`, voltar para ter lugar, para verificar o valor que está retornando. Da mesma forma que eu posso utilizar também o `alert`. Então, agora sim, ele deve mostrar no console true, que é o resultado da função. Ou seja, a função tem que sempre retornar um objeto, retornar um valor, ou retornar alguma coisa. Senão, o valor que ela retornar vai ser diferente, e, se você for atribuir o valor de alguma variável, vai dar errado.

Nesse caso aqui, vai dizer... ele vai receber agora o valor correto, porque a função está retornando o valor. Você executar aqui, ele olha esse true, e mostra que no console true e false. Então, basicamente, indica que funções devem sempre retornar valores. Nunca use `console.log`. Esqueci o `console.log`.

Para que serve o `console.log`? Para mostrar a mensagem no console. Só isso. O usuário que está usando o sistema, ele não está vendo o console. Ele não vai utilizar o console. Quem vai utilizar o console é você, para debugar o código, para verificar se tem algum erro, para verificar o que é alguma função está retornando. Então você tem que colocar na cabeça isso. É uma das dúvidas que eu ouvi, que muita gente realmente teve essa dúvida.

Então, a função dele sempre retornava era com ele, e o console contudo vai ser usado somente e unicamente para você debugar código. Ele não serve pro teu usuário. Então, `console.log` não deve estar nunca no lugar dele. No console, lado de dentro de função, pode entrar. Se quiser colocar um `.log` aqui, só que você tem que saber que esse console é controlado e serve para debugar, serve só pra depois que esse console pontuar aqui.

É isso que você precisa entender: a tua função retorna um valor. Olha só: ele vai mostrar o `console.log` e debugar, que está dentro da sua função. Só que ele não vai aceitar o retorno. Foi aqui nesta função [que] está retornando o valor. Então tudo funciona da forma como você realmente espera que funcione. Então, a diferença é que ele função deve sempre retornar valores com o `console.log`. Não serve para retornar o valor na função. Somente para mostrar mensagens no console, ok?

A gente vai conversar um pouquinho sobre objetos. Na verdade, para conversar sobre objetos, no próximo vídeo, porque isso já está ficando grande demais. Beleza? No próximo vídeo, em que se vê tela.
