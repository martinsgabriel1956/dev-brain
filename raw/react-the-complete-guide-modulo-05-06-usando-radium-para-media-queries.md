# Usando o Radium para media queries

Na última aula, adicionamos o Radium e começamos a usá-lo para mudar nosso botão e adicionar um pseudosseletor, o pseudosseletor hover. Agora, isso é bom, claro, mas também podemos usar o Radium para usar media queries.

Agora, vou fazer isto num componente person. Ali temos uma classe Person, e poderíamos, claro, facilmente adicionar uma media query aqui, onde dizemos: se o min-width for, digamos, 500px, então sobrescrevemos nossa classe Person para ter uma largura de 450px e não usar mais porcentagens. Poderíamos absolutamente fazer isso, mas vou comentar esta solução, porque não quero usar minha classe CSS; quero te mostrar como fazer com o Radium, o que você pode precisar em algumas ocasiões, se quiser dar escopo a ela num componente, ou se quiser mudá-la dinamicamente.

## A media query como propriedade

Então, para isso, vou adicionar um novo style, e, claro, você pode nomear esta constante como quiser, na minha função aqui, e ali agora de novo vou usar um seletor especial, que vai parecer realmente estranho, mas que funciona graças ao Radium. E não se esqueça de envolver seu export com Radium lá embaixo; caso contrário, não vai funcionar. E agora você pode escrever sua media query aqui: @media (min-width: 500px), e então definir os estilos como um objeto JavaScript.

Este ainda é um nome de propriedade JavaScript, e eu sei que isto parece superestranho, mas, como é uma string, é um nome válido, e o Radium vai fazer o parse dele e, claro, entendê-lo, porque é uma media query e, entre os pseudosseletores, é algo que o Radium entende.

Agora, aqui poderíamos dizer que queremos definir a largura do elemento ao qual aplicamos o style como 450px; então largura fixa, que não cresce dinamicamente. E agora quero atribuir isto ao meu componente aqui: quero atribuir o style, e eu tenho minha classe adicionada, mas também tenho meu style, que vai sobrescrever a configuração da minha classe, pelas regras padrão do CSS, não por causa do Radium.

## O StyleRoot

E agora deveríamos ver o seguinte se eu recarregar a aplicação ou alternar as pessoas. Agora, como você pode ver, agora recebemos um erro de que o plugin requer addCSS; por exemplo, ao usar keyframes ou, importante para nós, media queries, precisamos envolver nossa aplicação num componente StyleRoot.

Este é um componente disponibilizado pelo Radium e, embora envolver o export com Radium seja suficiente para os seus pseudosseletores, para basicamente transformar seletores como media queries, ou outras animações com keyframes, precisamos envolver a aplicação inteira num componente especial fornecido pelo Radium.

Ali podemos simplesmente importar StyleRoot de radium. Com este primeiro import do Radium aqui, estamos importando o export padrão daquele arquivo, e então importamos um export nomeado, StyleRoot, e agora podemos simplesmente envolver nossa aplicação inteira com isso. Então o que podemos fazer é simplesmente ir aqui, opa, não no person, desculpe, na instrução return, e simplesmente envolver tudo, a div inteira com o className App, no StyleRoot, assim.

Agora, se salvarmos isto e recarregarmos a aplicação, cliquei nisto de novo: agora funciona sem erro. E, se eu redimensionar isto, você vê que as caixas só ficam no meio, mas não estão mais crescendo em largura. Elas estão crescendo até 60 por cento do tamanho, porém, se eu ficar abaixo do limite da minha media query, que era 500px. Então ali, se eu ficar abaixo desse limite, ela vai basicamente ficar em 60 por cento; se eu ficar acima, vai ficar na largura fixa de 450px.

## O que lembrar

Importante: envolva sua aplicação inteira no componente raiz, só ali, com o componente StyleRoot fornecido pelo Radium, para que você possa acessar com segurança recursos avançados, para chamá-los assim, como media queries. Para pseudosseletor sozinho, você não precisa fazer isso. Qualquer que seja o recurso que você use, você tem que envolver um componente onde planeja usar recursos do Radium, como media queries, como pseudosseletores: você tem que envolver o export com a função Radium, basicamente, que você importa do pacote radium. Então, usar o Radium é uma forma de obter o melhor dos dois mundos: estilos com escopo e recursos avançados de CSS, como pseudosseletores e media queries.
