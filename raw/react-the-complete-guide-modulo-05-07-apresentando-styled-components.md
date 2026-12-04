# Apresentando o styled-components

Então, demos uma olhada no Radium, que é um pacote que nos ajuda a estilizar componentes React. Outro pacote muito popular e biblioteca de terceiros que você pode usar para isso é o styled-components, a biblioteca styled-components. Agora, o que são styled components, ou do que se trata esta biblioteca? Esta biblioteca é toda sobre, adivinhe: estilizar componentes e tornar isso muito simples.

Em styled-components.com, você pode aprender tudo sobre ela aqui, se clicar em documentation, mas, claro, quero te apresentar a esta biblioteca e mostrar o básico central dela neste curso.

## Instalando e removendo o Radium

Agora, para começar com essa biblioteca, antes de tudo temos que instalá-la, e para isso podemos rodar este comando aqui. Então simplesmente copie isto, e então encerre seu servidor de desenvolvimento e simplesmente rode npm install --save styled-components no seu projeto React, e isto vai agora instalar este pacote como dependência.

Enquanto isso, já vou me livrar do meu import do Radium aqui e de todo o wrapper do Radium lá embaixo. Eles estão aí por enquanto, vou mantê-los temporariamente, para que você possa copiar e colar o style depois, mas não vamos configurá-lo assim em breve, no App.js. Também vou me livrar do Radium neste import aqui e ali, também vou me livrar do wrapper do Radium que temos no fim. Então vamos garantir que nos livramos de todos os nossos vestígios do Radium aqui, para que não estejamos usando o Radium em lugar nenhum, porque agora vamos trocar e vamos basicamente usar estilização CSS em JavaScript, com a ajuda deste pacote.

## Tagged templates

Então, com ele instalado, como este pacote funciona? Como podemos usar styled components? Claro, a documentação oficial, ou a página oficial, tem você coberto quanto a isso também, e o que você vê ali é que, no fim, você importa uma coisa daquele pacote styled-components, e então você tem esta sintaxe estranha lá embaixo, e agora isto é algo que você pode nunca ter visto antes. Há esta coisa de crase-crase aqui depois de parte do nosso código.

Isto é JavaScript normal, porém; é um recurso chamado tagged templates, e anexado você encontra um link onde pode aprender mais sobre ele. Não tem nada a ver com React; está disponível em JavaScript puro também. E, no fim, o que isto aqui é, é uma chamada de função: então button aqui seria uma função, ou um método no objeto styled, para ser preciso, e em vez de ter parênteses com argumentos de função, como você está acostumado, você tem em vez disso duas crases, entre as quais pode passar texto, e então este texto é, no fim, passado para este método button de uma forma especial, com a qual não temos que nos preocupar, sobre a qual você pode aprender mais naquele link anexado.

Só temos que notar que ele vai ser passado para este método button aqui de tal forma que este método usa o que quer que você passe, este texto aqui, como estilização para este, bem, botão que este método cria. Crases, em geral, podem ser usadas em JavaScript para criar um chamado template literal. Então, mesmo sem essa combinação de um método com crases, você pode criar strings em JavaScript só com crases, e anexado você também encontra um link que te apresenta template literals, caso você não os conheça. É um recurso JavaScript normal, não tem nada a ver com React, mas isto fica mais claro se o usarmos.

## styled.div

Então vamos voltar ao nosso projeto, e queremos estilizar a div aqui, no exemplo do Person.js, certo? Então, para fazer isso, vamos antes de tudo importar styled de styled-components. E então aqui, em vez de usar a div assim aqui, vamos comentar isto e vamos em vez disso retornar styled.div.

Este objeto styled que estamos importando de styled-components basicamente tem um método para cada elemento HTML que você poderia criar. Então você tem div aqui, você tem o button aqui, você tem uma tag âncora, você tem parágrafo, você tem uma tag h1, e assim por diante; você tem todos esses elementos HTML disponíveis aqui como métodos. E aqui queremos renderizar uma div.

Então usamos div agora, como você vê na documentação oficial; então usamos esta sintaxe estranha: div, no fim, como função, mas não a chamamos como tal. Em vez disso, usamos esta abordagem de tagged template e adicionamos duas crases depois dela. Então temos styled.div assim.

Agora, a pergunta óbvia é o que vai entre estas duas crases aqui, porém. Entre estas crases vão seus estilos. Então aqui podemos na verdade ir ao arquivo Person.css, descomentar isto temporariamente, e então copiar este estilo inteiro, e então comentar tudo, se quisermos de fato remover, ou comentar, o import do Person.css aqui. E agora, entre estas duas crases, adicionamos nosso estilo, porém sem o seletor Person, em vez disso só as propriedades de estilo, assim, para que simplesmente digamos que esta div deveria ter estes estilos.

Agora também podemos adicionar uma media query aqui, de novo sem este seletor, porém, só com a propriedade que queremos aplicar, e o pacote styled-components, por baixo dos panos, vai garantir que estes estilos, incluindo a media query, acabem nesta div que é criada aqui.

## O resultado é um componente React

Agora, no momento, temos código inválido, porém: temos algum outro código lá embaixo, que deveria ir entre nossas duas tags div, a tag de abertura e a de fechamento da div. Então, na verdade, a solução aqui é, ou uma solução é, pegar isto e criar um novo componente aqui. Então aqui podemos criar um novo componente, StyledDiv talvez, e ali criamos nossa styled.div, com esta sintaxe de template tag, copiando todo aquele código CSS aqui, sem seletores, como mencionado, e vamos estar prontos para seguir.

Agora, importante aqui: estou começando com o caractere maiúsculo porque planejo usar este componente bem aqui neste arquivo, aqui embaixo. Agora uso StyledDiv como um componente React normal, porque isso é realmente importante: todo método fornecido por este objeto styled, não importa se é div, h1 ou o que quer que seja, retorna um componente React.

Então aqui não estamos criando um componente React onde recebemos props e retornamos JSX. Não, porque isto já retorna nosso componente React; então isto já é um componente funcional ou baseado em classe, não sabemos. Então, em vez de criar uma função aqui, um componente funcional, simplesmente guardamos o resultado desta chamada de método na nossa constante StyledDiv aqui, porque isto já é um componente React válido, fornecido por aquela biblioteca de terceiros.

E, com isso, podemos reiniciar nosso servidor de desenvolvimento aqui, para que possamos ver isto em ação. Garanta que está usando uma versão recente do React para isto; no meu caso, estou usando React 16.10. E então você deveria conseguir clicar em Toggle Persons e de fato ver o que viu antes. E, só para provar que isto funciona: se eu remover a media query, você vê, agora tenho estas caixas maiores aqui em telas maiores, sempre 60 por cento da largura da minha tela; se eu a adicionar de novo e salvar e alternar, você vê, agora esta largura é aplicada.

Então agora a biblioteca styled-components está fazendo seu trabalho e está estilizando estes componentes e, portanto, de novo, temos uma boa mistura de CSS e JavaScript, tudo num arquivo, com a ajuda destes styled components.
