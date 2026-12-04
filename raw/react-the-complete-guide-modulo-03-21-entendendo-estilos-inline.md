# Entendendo estilos inline

Na última aula, mencionei que temos formas diferentes de estilizar a aplicação; vamos estilizar este botão de forma diferente. No arquivo App.js, que é onde temos esse botão, quero estilizar este botão com algo que se chama estilos inline. Não há nada de errado em usar arquivos e classes CSS, e isso pode até ser a forma preferida, mas o que você também vê com frequência em apps React é que você na verdade projeta seus estilos em JavaScript. Como isso funciona?

## Um objeto JavaScript de estilo

Vamos entrar naquela função render e criar uma nova constante, que vou chamar de style; o nome é com você. Este é um objeto JavaScript e, como você talvez saiba, as propriedades de estilo CSS têm representações em JavaScript, por exemplo, backgroundColor, camel case em vez de um hífen, porque background-color assim seria um nome de propriedade JavaScript inválido; você poderia envolvê-lo em aspas para usá-lo, porém. Vou usar a representação em camel case, porém, e então atribuo um valor, que é uma string, que pode ser uma cor, por exemplo, white.

Também podemos definir a font como inherit, para usar nossa fonte ao redor; também podemos configurar border, não border-color, só uma border de 1px solid e então talvez blue, e poderíamos também adicionar algum padding, talvez 8px. Garanta que você envolve todos esses valores em aspas, porque estamos escrevendo JavaScript aqui; estes têm que ser strings.

## A propriedade style

Agora posso ir até o botão, colocar onClick numa nova linha para tornar isto um pouco mais fácil de ler e adicionar uma propriedade style. Esta é na verdade o atributo style normal disponibilizado pelo JSX, e style, como você já pode ver, deveria receber um valor dinâmico aqui. Vou simplesmente passar style aqui, referindo-me a esta constante style, que está definida no método render, do qual esta expressão de return aqui faz parte; então não posso simplesmente usar style assim, não é uma propriedade de classe, é uma variável normal, ou, na verdade, como nunca a mudamos, uma constante deste método render.

Vamos ver se isto tem algum efeito: se salvarmos isto, de fato vemos que o botão parece diferente agora. Podemos melhorar isto um pouco mais, antes de tudo corrigindo este erro e adicionando px à nossa border, para que este estilo seja aplicado também, e definindo o cursor como pointer, para que tenhamos o cursor de ponteiro ao passar por cima dele. Agora vamos salvar isto: vemos aquela borda azul e vemos aquele cursor de novo.

## O preço: sem hover

Agora, ele não muda ao passar o mouse, e, na verdade, estilizar esse efeito de hover é bem difícil ao usar estilos inline. Esta já é uma restrição, mas tenho um módulo inteiro neste curso onde te mostro algumas soluções inteligentes para estilizar componentes React, o que realmente pode ser algo em que você pode colocar muito pensamento.

Sempre esteja ciente: você pode usar um arquivo CSS; então os estilos definidos aqui são globais. Então, se mudarmos button aqui, todos os botões no nosso app inteiro vão ser mudados. Então isso talvez não seja o que você quer, mas, por outro lado, você pode usar a sintaxe CSS normal; ou você usa estilos inline, como faz aqui. Então o estilo fica com escopo no componente, ou no elemento ao qual você de fato o adiciona, mas você tem algumas restrições de não conseguir aproveitar todo o poder do CSS.

Como mencionei, vou ter um módulo inteiro sobre isto, porque há um caminho de ouro no meio, onde você pode dar escopo aos estilos e ainda usar todos os recursos do CSS; mais sobre isso mais tarde. Por enquanto, esteja ciente de que temos essas duas formas diferentes de estilo no momento: use estilos inline, como fazemos aqui, sempre que quiser dar escopo a um estilo e garantir que ele só se aplique a este único elemento e a nenhum outro elemento no seu app, ou mesmo no mesmo componente.
