# Trabalhando com props

Agora que sabemos como exibir conteúdo dinâmico, vamos tornar nosso componente configurável, flexível e dinâmico. Para elementos HTML normais, podemos passar atributos, como className, que podemos adicionar a qualquer elemento HTML; o elemento input também teria o atributo value, por exemplo.

## Atributos no componente

Agora, para Person, seria legal se pudéssemos dizer name e talvez passar Max, e age e talvez passar 28, e, para o segundo uso, talvez queiramos passar Manu e a idade de 29, e, para o terceiro uso, talvez queiramos usar Stephanie e passar uma idade de 26; essa não é minha namorada, aliás. Então, se fizermos isso, queremos exibir isso, e talvez até queiramos ir além e, para Manu, também queremos dividir isto em tag de abertura e de fechamento e também exibir alguma informação adicional, como My Hobbies, que poderia ser Racing.

Agora, com tudo isso no lugar, temos que mudar algo no nosso componente Person para lidar com essa entrada, porque, por padrão, claro, se salvarmos isto e recarregarmos o app, nossa saída não muda, porque não estamos usando essa informação. Como faríamos, como o React saberia o que fazer com isso?

## O objeto props

Bem, ele de fato é capaz de pegar esses atributos e nos dá acesso, dentro do nosso componente que os recebe, a um objeto chamado props. Agora, na verdade, o nome aqui é com você, mas você vai receber um argumento na sua função, um argumento que é passado para ela por padrão pelo React, que é um objeto com todas as propriedades deste componente, e propriedades significa os atributos que você adiciona no seu componente. Agora, no mundo do React, isso é chamado de props, e é por isso que chamei este argumento de props, e eu recomendo fortemente fazer isso, para que todos os outros entendam seu código também; teoricamente, você é livre para nomeá-lo de outra forma, porém.

Então agora que temos props, podemos obter acesso àquela coisa de name e age. Então poderíamos dizer I am, e vou usar chaves simples para exibir algo dinâmico, I am props.name and I am years old. Agora, aqui, vou manter as chaves, mas substituir o cálculo aleatório por props.age: I'm props.name and I'm props.age years old.

Vamos agora salvar isto e vamos ver o que acontece se isto recarregar agora na nossa aplicação; se não recarregar, recarregue manualmente. Você deveria ver I'm Max and 28 years old, Manu e Stephanie, e todas as idades.

## O melhor dos dois mundos

Então agora temos o melhor dos dois mundos: temos um componente reutilizável, que tem um template claramente definido, mas, dentro dele, usamos conteúdo dinâmico, que definimos de fora, no lugar onde de fato usamos nosso componente. Isso o torna realmente reutilizável; pense em todas as possibilidades, que também vamos explorar neste curso. Ter um componente de input onde você pode definir o type de fora, ter este componente Person, que poderia ser estilizado como um cartão, para exibir conteúdo dinâmico ou diferente para as diferentes pessoas; esse é realmente um mundo incrível de recursos que podemos acessar aqui, e é um passo importante rumo a construir componentes ótimos e flexíveis.

E quanto aos hobbies aqui, porém? Vamos dar uma olhada em como podemos usar conteúdo que é passado não como atributo, mas entre as tags de abertura e de fechamento, na próxima aula.
