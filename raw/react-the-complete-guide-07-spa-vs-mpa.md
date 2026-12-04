# Single page applications e multi-page applications

Quando falamos de React, ou também de Angular e Vue, como observação, também temos que ter em mente que podemos construir essencialmente dois tipos de aplicações web com todas essas bibliotecas e frameworks. Podemos construir uma single page application ou uma multi-page application.

## A diferença

Agora, qual é a diferença? Numa single page application, recebemos de volta do servidor só um único arquivo HTML, e recebemos esse arquivo na primeira vez que o usuário visita a página; então, na primeira vez que o usuário visita o example.com. Daí em diante, tudo é gerenciado com JavaScript; com React. A página inteira consiste em componentes que são renderizados e tratados pelo JavaScript.

Por outro lado, numa multi-page application, recebemos de volta várias páginas HTML, em que cada página tem o conteúdo de uma dada rota; uma dada URL que visitamos. Por exemplo, para example.com e example.com/users, recebemos de volta duas páginas diferentes. Isso é importante. Em multi-page applications, também podemos usar o React, mas só para criar pequenos widgets, por assim dizer; componentes contidos individualmente que jogamos naquela página, mas a "página inteira" não é gerenciada pelo React.

Também vemos isso em algumas páginas, mas a abordagem mais popular hoje em dia é usar a abordagem de single page application, porque, se você gerencia a página inteira com JavaScript, nunca precisa voltar ao servidor e recarregar a página. Essa é uma experiência de usuário incrível, porque tudo acontece instantaneamente. Mesmo que o usuário precise esperar, você está mostrando um spinner ou ainda está apresentando um app web reativo; não está só mostrando uma página de carregamento em que o usuário não consegue fazer nada.

## Componentes e chamadas ao ReactDOM.render

Então, em single page applications, nossa página é construída com componentes, e todo componente é um componente React. A página inteira também é gerenciada por um componente React raiz, que fica exclusivamente sob o controle do React. Numa multi-page application, por outro lado, também poderíamos dividir nosso app em componentes teóricos, mas, na verdade, boa parte da página vai ser só código HTML e CSS normal e alguns widgets que jogamos dentro, como uma galeria de imagens ou algo assim, gerenciados pelo React. Então, a página inteira não está sob o controle do React. Os widgets individuais não sabem da existência uns dos outros.

Portanto, no caso da single page application, que é o caso que vamos cobrir neste curso, normalmente só temos uma chamada ao ReactDOM.render. Você viu esse método nas aulas anteriores, em que criamos nosso primeiro app. Agora, só precisamos de uma chamada ao ReactDOM.render porque só temos um componente App raiz, que é montado no DOM e que hospeda todos os outros componentes React. Numa multi-page application, normalmente chamaríamos o ReactDOM.render mais vezes, para renderizar nossos diferentes componentes em diferentes lugares do app. Você viu que o ReactDOM.render permite escolher um lugar no seu código HTML onde quer renderizar seu app. Portanto, você tem esses widgets que não sabem da existência uns dos outros.

Agora, você também pode construir uma aplicação assim, e o código React que você escreve não vai mudar. Este curso, na verdade, cobre as duas, mas vou focar no caso da single page application, já que ela também nos permite usar algumas bibliotecas, como o React Router. É a forma mais popular de criar apps web hoje em dia e também a abordagem que eu só posso recomendar a você.
