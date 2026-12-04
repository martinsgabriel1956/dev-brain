# Exibindo conteúdo dinâmico

Na última aula, replicamos o componente Person; vamos agora mergulhar em exibir algum conteúdo dinâmico no React. Até agora, sempre colocamos fixos no código alguns elementos HTML, e estou sempre dizendo HTML, você sabe que é JSX, só porque parece HTML estou dizendo isso, e algum texto entre eles.

## Chaves simples

Agora, digamos que queremos dizer I'm a Person and I am X years old, mas X deveria na verdade ser um número aleatório; agora, podemos simplesmente fazer isso. Podemos substituir X por Math.random, para obter um número aleatório entre 0 e 1, talvez multiplicar isso por 30, e também usar Math.floor para arredondá-lo para baixo. Agora, se fizermos isso e salvarmos esse código, bem, vemos esta saída como texto, o que faz sentido. Como o React saberia executar isto como JavaScript? Afinal, talvez queiramos exibi-lo como texto.

Se temos algum conteúdo dinâmico na nossa parte JSX que queremos rodar como código JavaScript e não interpretar como texto, temos que envolvê-lo em chaves simples. Então vamos envolver isto em chaves simples, uma na frente de Math.floor e uma depois do parêntese de fechamento. Agora, se salvarmos isto, deixa recarregar, vemos I'm 0, 9 e 20 years old, e se recarregarmos isto de novo, vemos valores diferentes, porque é aleatório.

## Só expressões de uma linha

Agora, isto é superimportante, porque isto agora nos mostra que podemos exibir conteúdo dinâmico como parte do nosso conteúdo JSX; não podemos definir uma classe JavaScript ali nem nada assim. Podemos executar expressões de uma linha, expressões curtas e simples, como cálculos simples ou chamadas de função aqui; isso é importante, aliás. Eu poderia chamar uma função aqui, e essa função poderia então fazer coisas mais complexas. Vamos de fato nos ver chamando funções assim que adicionarmos event handlers.

Agora que somos capazes de exibir conteúdo dinâmico, por que não levamos isso ao próximo nível e tornamos nosso componente mais dinâmico, para que possamos deixar de exibir algum conteúdo genérico, como pessoa e número aleatório, e em vez disso fazer outra coisa: passar alguma configuração do arquivo App.js, talvez alguns atributos HTML que passamos ao Person para configurar o que queremos exibir em cada uso do componente Person.
