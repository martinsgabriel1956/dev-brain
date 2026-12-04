# Apps web React da vida real

Então, na última aula eu expliquei que o React trata de componentes e que componentes são incríveis. Vamos ver isso de verdade numa página web real.

## reactjs.org

Aqui está o reactjs.org, que é a página web oficial do time do React. Se dermos uma olhada, ela é na verdade construída com React (claro). Isso parece uma página web normal, e é; mas podemos dividi-la em componentes.

Temos este componente Header e, dentro dele, temos estes componentes Single Navigation Item. Temos este componente Starting Image/Call-To-Action aqui e temos todos os nossos elementos aqui embaixo, onde eles divulgam o React e do que ele se trata. Vemos mais componentes aqui, como estes componentes Image Code Snippet, com algumas descrições à esquerda deles. Todas essas coisas são basicamente blocos de construção que podemos, claro, facilmente considerar pedaços reutilizáveis, e na verdade eles estão reutilizando este elemento aqui. Temos um elemento aqui e então o mesmo elemento, com conteúdo diferente, sendo usado abaixo dele.

Agora, você pode fazer tudo isso no código, na mão, só com HTML, JavaScript e CSS, mas aí vai ter que repetir seu código de novo e de novo. Aqui, com componentes, você constrói seus próprios elementos HTML, por assim dizer, e então só reutiliza esses elementos. Por trás dos panos, este elemento HTML já tem todo esse conteúdo dentro dele, e vamos ver isso em detalhe daqui a pouco.

## Udemy

Outro bom exemplo seria a Udemy. Aqui na página da Udemy, onde eu pesquisei por Vue.js (uma alternativa ao React), vemos que há muitos componentes também. Temos este Header inteiro com o componente Search Bar. Temos este componente Search Results Summary, que nos permite filtrar os resultados da pesquisa, e também temos os próprios resultados da pesquisa. Temos componentes List Item reutilizados aqui. Cada um deles tem uma imagem e um título diferente, mas, no fundo, são todos iguais. Todos têm a mesma estrutura, e a Udemy também usa um framework JavaScript para conseguir isso e para permitir um desenvolvimento mais fácil e, isto é importante, manter e atualizar esta página.

Então é por isso que componentes são incríveis e por que nós, como desenvolvedores, provavelmente queremos usar componentes, e é por isso que o React trata de componentes.
