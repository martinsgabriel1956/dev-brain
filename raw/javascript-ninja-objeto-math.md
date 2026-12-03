# Conhecendo o objeto Math

Olá. Voltamos com o curso JavaScript. O meu nome é Fernando Daciuk, que agora nós vamos falar um pouco sobre o objeto [Math], que é o objeto... o objeto, e objeto que vai fazer, que vai servir pra gente... pra gente utilizar como cálculos matemáticos no JavaScript.

Uma... uma diferença que tem um objeto Math dos outros objetos em JavaScript: aquilo não é uma function, ou um objeto. Ele é um objeto que você instancia, todos os métodos deles basicamente são estáticos, eles são... Ele é um objeto mesmo, não é uma função. Então todos os métodos dele você usa no formato de objeto estático.

## Math.PI

Uma das propriedades que a gente tem, que ele pode utilizar, é o `Math.PI`, que é o `.PI`. Nesse ponto ele vai trazer o número do PI pra gente. Então, basicamente, se utilizar o `.PI`, ele vai trazer, então, uma parte do PI, que é o 3,14 15, um número que você conhece lá.

Pra que serve o número do PI? O número do PI serve quando a gente precisar fazer cálculo de circunferência, normalmente, quando a gente utiliza o PI para fazer o cálculo de circunferência. Então, se você tiver trabalhando, por exemplo, eu consigo, estiver trabalhando com um canvas ou qualquer coisa assim, que precise fazer cálculo de circunferência, preciso do número do PI. Você tem o objeto `Math.PI`, que vai trazer para você esse número conforme você precisar. Ok, essa é uma propriedade do Math, agora, e uma delas, está?

Tenho outras propriedades, que você pode ver na documentação lá, DevDocs, ok? Ou você pode ver a documentação das outras propriedades do Math. Mas basicamente eu vou mostrar que só gente pode... pode ter mais uso pra gente.

## Math.abs

Então, alguns métodos legais: `Math.abs`, que ele vai fazer, ele vai trazer o valor absoluto de um número pra gente. Então, que é o valor absoluto? O valor absoluto é o valor... é o valor positivo daquele número.

Imagine que você está trabalhando num projeto onde você precisa fazer cálculos que os números não podem ser negativos. Existem alguns casos específicos que você precisa trabalhar dessa forma, e você não pode que números sejam negativos. Exemplo: você está trabalhando em um contador regressivo, e o máximo que ele pode chegar a zero. Aí o contador regressivo vai chegar a menos 10, por exemplo. Então, um `Math.abs` desse, ele vai fazer com que o teu menos 10 se transforme em 10.

Então você consegue garantir que todo o parâmetro que for passado pelo método `Math.abs`, ele vai trazer sempre o valor positivo daquele método. No entanto, se ele for positivo, quando ele for negativo, então o `Math.abs`, ele vai trazer sempre o valor positivo daquele método, daquele número.

## Arredondamento: ceil, floor e round

Que é mais difícil, mas funciona: ele vai trazer sempre, ele vai... ele vai arredondar o valor. Só que ele vai arredondar esse valor sempre para cima, ignorando qualquer tipo de arredondamento. Então, por exemplo, supondo se eu... que se eu colocar, por exemplo, 10.2, o 10.2 ele deveria saber que arredondamento... o padrão de arredondamento: normalmente, arredondamento é qualquer número que for abaixo de 5, ele arredondar para baixo; de 5, se for o próprio 5, pra cima, ele mandou para cima. Mas o método ceil, ele arredonda sempre pra cima, independente do número.

Se você colocar aqui, por exemplo, `Math.ceil(10.9)`, ele vai arredondar para 11. Se eu colocar o 10.0, ele mantém o 10, porque 0, no caso. Mas se eu colocar o 10 ponto, ele já vai automaticamente arredondar pra 11. 10 pontos, ele já é um número redondo, e o número 10 redondo. Mas se eu colocar 10 ponto, ele vai sempre arredondar para cima.

Temos também o `Math.floor`, que ele vai arredondar sempre para baixo, e faz o contrário do ceil. Então, `Math.floor`, você vai colocar o 10 ponto, ele vai arredondar para 10. Se eu colocar o `Math.floor(10.9)`, ele deveria arredondar pra 11. Então, como é floor, pra arredondar pra baixo, pois significa fechar. Então ele vai redundar no chão, para baixo.

E outro: `Math.round`, que ele vai respeitar a regrinhas de arredondamento. Então, se eu colocar 10.3, ele vai arredondar para 10. Se eu colocar `Math.round(10.5)`, ele vai arredondar pra 11. Pontos... ponto 4, ele vai arredondar para 10. 10.499999, ele vai arredondar para 10. Se eu colocar 10.5 ou maior, ele vai arredondar sempre pra cima, tá?

Então o round, onde ele vai fazer o arredondamento, esse arredondamento pode não... quem desconhece, que é de 10 pontos de valor. Se tiver um valor quebrado, ponto... ponto 4 pra baixo, ele vai arredondar para baixo; se for ponto 5 ou mais, ele vai arredondar pra cima, ok.

## Math.sqrt e Math.cbrt

Os outros métodos que tinha: `Math.sqrt`, ou SQL, que é o square root, ou raiz quadrada, tá? Então é o método que vai tirar a raiz quadrada pra gente. `Math.sqrt`, que é então a raiz quadrada de 9, é 3. Ok, ele vai tirar a raiz quadrada, que pra gente, que é o valor típico: 3 vezes 3, 9. Da raiz quadrada, é o valor vezes o próprio valor que vai dar aquele... aquele resultado da raiz. Tal: raiz quadrada de 9, 3.

O cbrt, é ele. Ele vai fazer a raiz cúbica. Então, cúbica. Fonte da CB, cúbica. 8 pontos CB. Então, por exemplo, a raiz cúbica de 12: 2 pontos 28. 32 pontos 28 vezes 2 28 vezes 12 pontos 28 deputados. Ou, por exemplo, a mesma fonte de Série C, cbrt de 27: 3, porque 3, 2, 3, 9, 3, 27. Então, se ele tira a raiz cúbica pra gente, o método ponto.

## Math.max e Math.min

Mas agora, alguns métodos interessantes aqui: o `Math.max`, `Math.min`... cabeça deixando rolando ali, mas na verdade era para ficar. Quando Wendel não mostrou, ele mostrou anel, pegar fogo, já falo sobre ele.

Então o `Math.max` e o `Math.min`, eles... os parâmetros dele não são obrigatórios, mas ele aceita quantos parâmetros você quiser passar pra ele. Quantos parâmetros você quiser passar, desde 0 até que quando você quiser. Ele vai tirar: o `Math.max`, ele traz o maior número daquele, entre aqueles valores; se você passar por parâmetro, `Math.min`, qual o menor valor daqueles que você passar para o parâmetro.

Então isso é bastante interessante, isso aqui pode ser bastante útil pra você. Por exemplo, se fez um `Math.max(1, 2, 3, 4, 8, ou -10)`, ele vai trazer o maior número pra você. Então o maior número é 8. Eu coloquei aqui menos 10 no final; será que ele terá sempre o maior? Se eu utilizar um dos meus valores aqui, só quem utilizar o `Math.min`, está mais... menos 10, que é menos 10, o menor número desses valores aqui.

## Math.max.apply com array

O uso legal disso é que você pode utilizar, por exemplo, com o array, utilizando aquela tática que a gente tem do... e do apply. Você pode utilizar um array chamado numbers, que vai ter esses números aqui, por exemplo, dando que é um array. Então, não vou dizer ao array. Você pode utilizar, por exemplo, o `Math.max.apply`, porque uma aceita o array como segundo parâmetro. O primeiro parâmetro você passa ao próprio Math, que vc diz do método que você faça, que o numbers que são aqui, ele é array de números. Ele vai tirar o valor máximo e o valor mínimo que você precisar.

Então ele é um objeto como qualquer outro. O apply, ou as funções, esses métodos que eu estou mostrando são funções e métodos como qualquer outra função, que tem também as mesmas propriedades que a gente usa para os nossos próprios métodos e para as nossas próprias funções, que ocorre após o apply, aqueles métodos de quem já viu, as propriedades, né, por exemplo, para nomear esse método. Então todos esses métodos de função que a gente tem, que já conhece, a gente sabe que tem também pra esses... pra esse método aqui, ok?

## Math.random

Então é algo bastante simples ali da gente trabalhar com o min, max, utilizando aquele, que é o método do Math, que ele vai trazer pra você. Como mora fora entre 0 e 1. Ele vai trazer um aleatório sempre, sempre maior que zero, é sempre menor que [1], tá? Aí, se eu quiser um número de 0 a 3, então você multiplica se aqui por três. Ele vai trazer sempre um número de 0 a 3, desde que não seja zero, desde que não seja o próprio 3. Sempre maior que zero, é sempre menor que 3.

E se eu quiser arredondar esse número, então você pode utilizar o `Math.floor` para arredondar de cima para baixo, e fazer de 0 a 2, por exemplo, e daí ele vai trazer sempre, obrigatório, 0, 2, 0, 1, 0, 1, não deu 2 ainda... 2. Então ele vai ter sempre um número pra baixo, de 0 2. Aí, se eu quiser de 1 a 3, eu uso `Math.ceil`. Ele vai trazer um número de 1 a 3, zero, e nunca... quase sempre o número de 1 a 3. Então você vê que você consegue brincar legal com esses números.

O objeto Math pode ajudar bastante se você precisar trabalhar como seno, cosseno, tangente, arco seno, cosseno, cosseno hiperbólico, ou qualquer outro tipo dessas coisas. Você tem também essas propriedades, esses métodos disponíveis no objeto Math. Dar uma olhadinha na documentação dele, que você vai ver que tem bastante método de propriedades legais. Se você precisar trabalhar com coisas matemáticas, você vai conseguir trabalhar utilizando o objeto, o que é bom.

## Desafio da semana 31

O desafio da semana 31, então, está lançado, e já estava no que tiver, de dar uma olhadinha lá. Vai ser baseado no nosso desafio final, já está a dar uma olhadinha. Se você tiver dúvida, já sabe, e me manda e-mail, abrir mais um ano de atividade e comenta no teu post Record, está? Me marca lá, para que eu possa ajudar você a resolver, entender a sua dúvida, seu problema, tá?

Está chegando no final do nosso curso, já estamos nas voltas finais aqui. Eu precisava passar esses métodos. Na semana que vem vai continuar vendo algumas coisas sobre... coisas sobre... sobre módulos, sobre testes, para que a gente possa finalizar o nosso curso, que você possa... e você possa entregar esse teu projeto final, está? Por enquanto ele vai continuar trabalhando nele até poder finalizar o curso, que a gente vai ter ainda mais umas duas ou três aulas, eu acho, está, ainda pela frente, mas a gente vai ver mais algumas coisas legais nas próximas semanas. Beleza? Fica ligado, então. Qualquer dúvida, já sabe onde me contatar. Um grande abraço, uma ótima semana e até semana que vem.
