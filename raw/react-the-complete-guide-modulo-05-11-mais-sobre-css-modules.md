# Mais sobre CSS Modules

Agora vamos também aplicar CSS Modules ao Person.js. Então ali, em vez de StyledDiv, vou usar uma div normal aqui, só assim; basicamente o que tínhamos antes. Mas agora vou importar do arquivo CSS de novo, de novo usando esta sintaxe aqui, para importar classes daquele arquivo. Agora podemos nos livrar daquele styled; não precisamos mais dele. Não precisamos mais daquele import.

E agora aqui só quero adicionar className, classes., e agora depende de você o que quer usar ali. E aqui vou atribuir a classe .Person, e isso significa que agora, no Person.css, precisamos garantir que temos uma classe Person assim, o que temos. E então, de novo, isto vai ser transformado num nome de classe único, aleatório ou pseudoaleatório, e ser mapeado para esta propriedade Person no objeto importado, para que possamos acessar o nome de classe gerado aqui e atribuí-lo à div.

## CSS normal, inclusive media queries

E, claro, aqui podemos então também usar a media query, só assim. Isto vai funcionar porque aqui, e isso é realmente importante com CSS Modules, você escreve código CSS normal, você tem arquivos CSS normais; só a forma como você os adiciona é especial. E, portanto, agora aqui, se alternarmos isto, temos o mesmo estilo de person que tínhamos antes, onde as caixas não ficam mais largas que 450 pixels e, caso contrário, ocupam 60 por cento da largura.

## Por que o curso segue com CSS Modules

Então isto é CSS Modules e, no fim, claro, depende de você o que prefere. Eu só sou fã de ter meu código JavaScript e o código CSS separados, e com CSS Modules isso é muito simples, ao mesmo tempo que tem o poder de dar escopo ao CSS em certos componentes, para que o que definimos aqui nesta classe Person não se aplique a toda classe Person no app inteiro, mas só a classes Person usadas nos arquivos onde importamos do arquivo Person.css assim.

E esta é uma sintaxe de que, portanto, gosto muito. Se você preferir uma das outras sintaxes, pode, claro, usá-la também: você pode usar styled components ou o Radium. Ao longo deste curso, porém, vou usar CSS Modules, como mostrado aqui, por causa desta separação de CSS e JavaScript, o que, na minha opinião, também torna mais fácil focar no JavaScript.

## react-scripts 2.x ou superior: .module.css

Agora, uma última palavra sobre uma forma alternativa de usar CSS Modules, se você estiver usando react-scripts 2.x ou superior. Quando mencionei que você ejeta, mencionei que você só precisa fazer isso na versão 1. Se você estiver usando 2.x ou superior, pode usar a sintaxe automaticamente. A única adição que você precisa fazer é que precisa importar de .module.css e renomear seu arquivo CSS para .module.css, e então isto vai funcionar automaticamente, sem ejetar.

Aqui não vou fazer isso, porque já ejetamos e está tudo bem assim, mas, se você estiver usando uma versão mais recente do react-scripts, pode economizar a etapa de ejetar e só importar de um arquivo .module.css, e CSS Modules vão ser liberados.
