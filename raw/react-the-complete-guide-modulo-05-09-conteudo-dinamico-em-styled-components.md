# Conteúdo dinâmico em styled-components

Agora, você também pode se lembrar de que tínhamos uma pequena adição aqui, neste botão em que acabamos de trabalhar: quando estávamos mostrando pessoas, então, na verdade, a cor de fundo dos botões deveria mudar para vermelho, e aqui o estilo de hover deveria garantir que estilizássemos um botão de forma diferente se passássemos o mouse por cima dele, basicamente. Agora, como podemos mudar estilos condicionalmente assim ao usar styled components? Felizmente, é super, super simples.

## Passando uma prop

Temos um StyledButton aqui, certo? E queremos mudar alguns estilos com base em alguma circunstância fora do componente; então, neste caso, com base em showPersons. Bem, para isso, podemos simplesmente passar uma prop para o StyledButton, qualquer prop da nossa escolha, por exemplo alt, mas o nome é realmente com você, e então passar o valor, neste caso this.state.showPersons. Então basicamente o state que é importante para nós para mudar a estilização, e isso é showPersons, porque antes mudávamos estilos num bloco if. Agora só estou encaminhando esse state importante nesta prop alt para o StyledButton.

## Uma função entre ${}

Agora, a única pergunta é como podemos usar esta prop alt dentro do nosso componente StyledButton para mudar a cor de fundo, ou os estilos de hover. E, para isso, podemos usar um recurso bacana. Isto aqui, com as crases, é um template literal; é JavaScript normal, que no fim cria uma string. Agora, essa é uma string onde podemos injetar conteúdo dinamicamente, porém, com uma sintaxe especial. E, de novo, isto é só JavaScript, não tem nada a ver com React.

Você pode adicionar um cifrão e então duas chaves aqui; isto te permite inserir algo dinamicamente nesta string longa que é criada aqui. E aqui nós na verdade podemos colocar uma função, onde recebemos props, e então temos que retornar um valor que queremos renderizar neste lugar. E ali podemos verificar se props.alt, que é aquela prop que adicionei lá embaixo, se você se lembra, aqui alt, se isso é, no fim, true no nosso caso aqui ou não.

Então aqui podemos verificar props.alt com uma expressão ternária: se isso for true, então aqui queremos ter um fundo vermelho; caso contrário, queremos ter aquele fundo verde de antes. Então retornando uma string aqui.

Agora, esta expressão dinâmica aqui também é passada para o método button, e isso automaticamente pelo JavaScript. E esta também é uma sintaxe, ou um uso deste template literal, que o pacote styled-components entende. Se injetarmos uma função assim nessa string de estilo aqui, o pacote styled-components vai dar uma olhada nela e vai passar as props que passamos ao botão para aquela função; então podemos esperar isso como argumento para aquela função aqui, e então podemos usar as props aqui e retornar um texto, que deveria ser mostrado aqui e que deveria ser usado no estilo, no fim.

## Classes trocadas conforme a condição

E então, portanto, agora, se salvarmos isto e recarregarmos, você vê, este ainda é verde, mas, se você clicar nele, ele tem um fundo vermelho. E isto é tudo feito porque, na seção head, se inspecionarmos nossos estilos de novo, você vê, aqui temos estilos condicionais: temos background-color green e também temos o background-color red aqui, com uma classe CSS diferente. É um pouco difícil de ler, porque está otimizado e comprimido aqui, mas aqui você vê background-color red, e lá em cima você vê background-color green, e estas são classes CSS diferentes no fim, que são usadas para adicionar estas cores. E o pacote styled-components vai simplesmente trocar estas classes aqui; se você inspecionar o botão e observar a classe à direita, ele vai trocar estas classes com base na nossa condição. Então essa é toda a mágica, entre aspas, feita por aquele pacote.

E, claro, podemos usar a sintaxe aqui não só neste lugar, mas também usá-la aqui, para ter salmon como cor de fundo, ou lightgreen. Ou também lá embaixo, uma cor que usei antes, de black; então isso não muda. Então não precisamos mudá-la aqui; não precisamos adicionar esta sintaxe especial aqui.

Então, com isso, se agora recarregarmos: se eu clicar nele, temos um botão vermelho, com um fundo salmon se eu passar o mouse por cima dele; ou, se não estivermos vendo pessoas, temos um botão verde, com um lightgreen.

## Recomendação

Estes são styled components, e styled-components é um pacote que nos dá uma forma muito popular de combinar CSS e JavaScript, onde escrevemos CSS normal, mas o misturamos com esta sintaxe JavaScript, e o pacote styled-components então faz toda a mágica de extrair isto, colocar numa classe CSS e adicionar esta classe dinamicamente a este botão, que o método button, neste caso, cria. E então podemos usar isto aqui como um componente React normal, que só por acaso tem alguns estilos anexados a ele. Portanto, styled components definitivamente também são um pacote que posso recomendar que você dê uma olhada, se estiver pesquisando como estilizar seus componentes.
