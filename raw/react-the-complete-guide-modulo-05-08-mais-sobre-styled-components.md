# Mais sobre styled-components

Agora, styled components são bons, mas como eles de fato funcionam? Que truque de mágica estão fazendo? Bem, para isso, vamos inspecionar isto nas ferramentas de desenvolvedor.

## Classes geradas e tags style no head

O que vemos ali, se inspecionarmos estas divs renderizadas, é que elas têm classes CSS anexadas a elas, classes com nomes muito estranhos, que nós certamente não definimos. Estes nomes de classe são adicionados automaticamente pela biblioteca styled-components, porque lembre-se de que estas divs aqui são na verdade a saída deste método div, certo? Não estamos renderizando uma div; estamos renderizando uma StyledDiv aqui, que é o resultado de chamar o método div aqui, no fim, com esta notação de tagged template. Então este método div retorna um componente React, que no fim renderiza uma div normal, uma div normal com uma classe CSS assim.

E de onde vem o conteúdo desta classe? Bem, podemos ver isso no head deste documento. Ali vamos ver uma tag style, ou múltiplas tags style, na verdade. E, se dermos uma olhada nestas tags style, esta tag style aqui especificamente, com estes atributos aqui, vemos que há este nome de classe estranho de novo, e, um pouco depois, encontramos os estilos que configuramos aqui.

Então os estilos que configuramos aqui não são adicionados como estilos inline; em vez disso, o pacote styled-components os pega, os coloca em seletores de classe CSS e os adiciona ao head do documento, e então só adiciona a classe CSS apropriada à div que é retornada por este componente, ou que é criada como parte deste componente.

É assim que styled components funcionam por baixo dos panos, o que é ótimo, porque isso significa que você não está trabalhando com estilos inline, que podem ter certas desvantagens. Por exemplo, você não está realmente aproveitando a natureza em cascata do CSS com eles. Não; em vez disso, você tem classes CSS normais, gerenciadas automaticamente para você pelo styled-components, o que torna isto uma solução realmente ótima.

## Um StyledButton no App.js

Vamos também aplicá-lo ao App.js. No App.js, também temos alguns estilos aqui, que adicionamos antes com o Radium, assim como fizemos no Person.js. Ali, a propósito, também podemos nos livrar daquela constante style aqui; não precisamos mais dela com styled components. Mas no App é a mesma coisa: temos esta constante style. Não precisamos mais dela assim, porque não estamos mais usando o Radium.

Agora, esta constante style aqui é importante para o nosso botão. Então, no fim, o que queremos criar é um styled button, certo? Agora, de novo, podemos fazer isso com o pacote styled-components. E, nota lateral: claro, você também pode guardar seus styled components em arquivos separados e então reutilizá-los em múltiplos arquivos, se precisar. Aqui eu só por acaso preciso daquela div neste componente Person e daquele botão no componente App, mas você poderia absolutamente compartilhá-los entre arquivos.

Então aqui estou importando styled de styled-components de novo e, com isso, quero criar meu styled button. Então aqui vou ter meu StyledButton. Claro, você pode nomear esta constante como quiser, e ali eu o crio com styled.button, assim, de novo usando esta sintaxe de tagged template aqui.

## CSS normal entre as crases

Agora, aqui temos nosso style, que podemos copiar daquela constante style e adicionar aqui no nosso template literal. Agora, não precisamos das aspas aqui, porque estamos escrevendo CSS normal aqui. Isso é importante: você escreve CSS normal aqui. Então você também precisaria usar propriedades CSS normais. Você não está mais usando camel case aqui, porque o que você escreve aqui vai acabar no head do seu documento, entre tags style, como você viu antes.

Então escrevemos CSS normal aqui; não precisamos aderir a nenhuma sintaxe JavaScript especial aqui, porque é só CSS. Então vamos adicionar ponto e vírgula no fim de cada linha, remover todas as aspas e nos livrar de todas as notações camel case.

Agora, o legal sobre styled components é que você pode simplesmente adicionar um pseudosseletor hover assim, com um pequeno ajuste: você precisa adicionar o símbolo & na frente dele, e isto vai dizer ao pacote styled-components que isto pertence a este botão que é criado, e que ali ele deveria aplicar o estilo de hover, ou estar ciente deste estilo de hover. Que aqui temos a cor de fundo lightgreen, assim, e a cor black, assim. Então é assim que traduziríamos isto para CSS normal, aplicado a este botão que é criado por este método button, no fim.

## Usando o StyledButton

E agora podemos usar aquele StyledButton. Então vamos descer aqui e vamos substituir nosso botão aqui por StyledButton. Agora, importante: não aplicamos mais o estilo inline assim. Ainda podemos adicionar onClick, porém, porque este componente button, que é criado pelo pacote styled-components, tem todas as props normais que todo botão tem. Então onClick e assim por diante ainda estão disponíveis ali.

Se agora salvarmos isso e recarregarmos, ainda vemos o botão aqui, e você vê o efeito de hover quando passo o mouse por cima dele. E, só para provar de novo que isto vem do styled-components: se eu fosse remover temporariamente aquele código de hover aqui, você vê, agora não tenho efeito de hover aqui. Então isso é realmente o styled-components fazendo seu trabalho. Vamos reativá-lo, porém.
