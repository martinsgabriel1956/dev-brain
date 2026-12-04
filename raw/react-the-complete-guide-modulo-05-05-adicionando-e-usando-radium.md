# Adicionando e usando o Radium

Então, agora que você aprendeu a definir estilos e classes dinamicamente, vamos voltar às limitações dos estilos inline sobre as quais aprendemos. O mais importante para nós agora: o fato de não podermos atribuir um estilo de hover ao nosso botão. Hover, que em CSS você simplesmente criaria com :hover, é um pseudosseletor, o que significa que é um seletor baseado em algum outro seletor, indicado por aqueles dois-pontos.

Agora, não podemos atribuir isso na nossa aplicação atual. Ali temos nosso objeto JavaScript style, onde atribuímos ou criamos alguns estilos para o botão, mas hover, sim, como o configuraríamos aqui, certo? Hover não é uma propriedade CSS.

Então poderíamos corrigir isso, claro, estilizando o botão no arquivo CSS, mas eu já mencionei que este estilo então não teria escopo só neste componente, e todos os botões da nossa aplicação receberiam a estilização. Sim, poderíamos contornar isso com alguns IDs ou classes CSS únicos, mas ter a possibilidade de usar estes estilos inline aqui também pode ser bem legal, porque, como já fazemos, você pode editá-los no seu código, porque tudo é JavaScript. Então seria bom se pudéssemos de fato usar pseudosseletores e media queries nos nossos estilos inline normais de JavaScript, e, por padrão, isso, claro, não é possível, mas podemos adicionar um pacote de terceiros que é bem popular para adicionar essa funcionalidade à nossa aplicação. Então vamos fazer exatamente isso.

## Instalando o pacote

Para isso, precisamos instalar um novo pacote, e aqui eu abro meu terminal normal, no meu Mac, ou, no Windows, seria o prompt de comando. Este é só um terminal integrado ao Microsoft Visual Studio Code; você também pode abri-lo pelas opções, via terminal integrado. Agora, este é o mesmo terminal que você tem na sua máquina se o acessar normalmente, mas navegado automaticamente para a pasta do seu projeto, e ali vou agora instalar um pacote com npm install. Vou adicionar --save para também salvar uma entrada no package.json, para que também fixemos o número da versão e possamos compartilhar nosso projeto facilmente, e então o pacote se chama radium.

Simplesmente aperte Enter agora, e isto vai baixar e adicionar este pacote ao projeto, para que possamos começar a usá-lo. O Radium é um pacote popular para React que nos permite usar estilos inline com pseudosseletores e media queries; então, bem incrível.

## Envolvendo o export com Radium

Agora que ele está instalado, podemos fechar o terminal de novo e podemos começar a usá-lo. Agora, para começar a usá-lo, antes de tudo temos que importá-lo no arquivo em que queremos usá-lo, e este poderia ser qualquer um dos seus arquivos: poderia ser o arquivo App.js, poderia ser o arquivo do person também, claro. Vamos trabalhar no arquivo App.js, porém, porque há um botão onde quero adicionar um estado de hover.

Para conseguir fazer isso, antes de tudo preciso importar o Radium. Então adicione uma instrução import aqui, a posição não importa, mas deveria ficar no topo do arquivo: vou importar Radium de radium; esta é a sintaxe que você pode usar. Agora, com isso importado, você pode rolar até o fim, onde exporta seu app, e ali você pode chamar Radium como uma função e envolver seu app com ela.

Agora, isto se chama um higher-order component, algo que também vamos criar no nosso projeto do curso mais tarde. Pode parecer superchique, mas no fim é só um componente envolvendo seu componente, adicionando, meio que injetando, alguma funcionalidade extra; neste caso, alguma sintaxe extra, que vai fazer o parse dos seus estilos e entender alguns recursos extras que você agora pode começar a usar.

Você pode usar isto tanto em componentes criados com class e extends Component quanto em componentes funcionais. Então ali, se adicionarmos o Radium importando Radium de radium, também podemos exportar Radium(person) aqui; ambos funcionam.

## O pseudosseletor :hover

Agora, com isso adicionado, podemos começar a adicionar, ou usar, alguns recursos novos, e, claro, fazemos isso no nosso style, porque o Radium é todo sobre estilos. Aqui está um style que vai ser atribuído ao botão no fim. Quero adicionar um estilo de hover e, com o Radium adicionado e envolvendo seu export, você pode simplesmente adicionar uma nova propriedade ":hover", ou qualquer outro pseudosseletor. Todos os pseudosseletores são suportados.

Você precisa envolvê-los em aspas, porém, porque, como começam com dois-pontos, não são nomes de propriedade JavaScript válidos; como strings, porém, eles são. Como você sabe, você pode criar propriedades JavaScript como strings, ou, se não tiver um caractere inválido nelas, como fizemos antes, como todas estas outras propriedades.

Agora, o valor simplesmente é seu conjunto de estilos para o estado de hover; então outro objeto JavaScript, onde vou agora definir a cor de fundo como lightgreen para o botão verde, e a cor do texto como black, talvez. E também vou, claro, sobrescrever o hover lá embaixo, onde sobrescrevo minha cor de fundo. Ali vou simplesmente definir style, e agora não .hover, porque é uma string; precisamos usar colchetes. Então aqui atribuímos então um novo valor, um novo objeto JavaScript, onde usamos lightred e texto black, assim.

Com isto, estamos usando um recurso do Radium: poder atribuir uma propriedade que é um pseudosseletor CSS válido e aproveitar o Radium para ainda fazê-la funcionar. Agora, se você salvar isto e todos os outros arquivos e recarregar sua aplicação, se passar o mouse por cima do botão, vai ver a estilização mudada, também para o botão vermelho, porém; ali não está sobrescrevendo para lightred. Então vamos tentar uma cor diferente. Salmon funciona; então lightred não existia, mas, se eu mudar para salmon agora, funciona também.

Então isto é bem legal, porque agora você tem o melhor dos dois mundos: você tem os pseudosseletores CSS normais que pode adicionar, e ainda tem estilos com escopo, que pode editar facilmente de dentro do seu código JavaScript, como você pode ver aqui. Agora, o Radium não te limita a usar pseudosseletores como fizemos; você também pode adicionar media queries. Vamos talvez fazer isso no componente person, e vamos fazer isso na próxima aula.
