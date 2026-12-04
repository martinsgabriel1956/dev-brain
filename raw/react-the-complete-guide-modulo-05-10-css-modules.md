# CSS Modules

Então, styled components são uma forma bem boa de misturar JavaScript e CSS e obter componentes, elementos HTML, com certos estilos possivelmente dinâmicos adicionados a eles. Agora, muita gente gosta de styled components, e você provavelmente já consegue dizer por quê.

Agora, eu também gosto de styled components, mas pessoalmente também sou fã de ter CSS que tem escopo num certo arquivo, ou escopo num certo componente, e ainda vive dentro de arquivos CSS. Pessoalmente, não sou o maior fã desta mistura de CSS e JavaScript, já que ela incha um pouco os arquivos JavaScript. Temos todo aquele código extra ali, e, em muitas IDEs ou ambientes, você só tem suporte fraco da IDE ao escrever código aqui. O autocompletar e assim por diante para comandos CSS e valores CSS é muito melhor em arquivos CSS, tipicamente. Então você pode absolutamente usar aquilo, mas pessoalmente não sou o maior fã, e por isso quero te mostrar mais uma forma de dar escopo a estilos nos seus componentes; então de escrever estilos que só se aplicam a um componente específico, em vez da aplicação inteira, porque isso é uma coisa importante.

## O problema de mover tudo para o CSS global

Frequentemente, você realmente quer garantir que seus estilos não se apliquem em todo lugar, a todo lugar na sua aplicação, mas só a certas partes. Por exemplo, se fôssemos pegar este código aqui e, temporariamente, nos despedir de querer mudá-lo dinamicamente às vezes; se pegarmos este código aqui e o adicionarmos ao App.css, então poderíamos colocar isto aqui numa classe Button, digamos. Então vamos mover isto para cá, e então aqui temos qualquer coisa com uma classe Button, e um estado de hover que recebe este estilo. E então aqui, claro, não temos este código dinâmico, mas só temos green aqui, e só temos lightgreen lá embaixo, e este seria código válido.

Mas agora tudo com uma classe Button vai receber estes estilos, o que significa que, se eu adicionar a classe Button aqui a este botão lá embaixo, e para isso vou revertê-lo para um botão normal, sem usar o styled component, remover o atributo alt e só adicionar um className aqui de Button, então, claro, este botão receberia aquele estilo, mas qualquer outro botão em qualquer outro lugar no app, com o mesmo nome de classe, receberia o mesmo estilo também.

Então, se tivermos um botão no Person.js, não temos, mas, se tivéssemos um aqui que também tivesse esta classe CSS Button, ele receberia o mesmo estilo, e, claro, não é isso que você quer. Você quer garantir, em vez disso, que seus estilos tenham escopo num certo componente, e isso pode ser alcançado com um conceito novo também: CSS Modules.

## Ejetando a configuração (react-scripts 1)

Para isso, vou remover o StyledButton aqui, porque não preciso mais dele; remover o styled component. E agora, para CSS Modules funcionarem, precisamos ajustar um pouco a configuração do nosso projeto, a configuração de build subjacente; então a configuração que pega nosso código, o transforma e o empacota, para ser preciso.

Precisamos ajustar a configuração se estivermos usando react-scripts versão 1 aqui. Eu recomendo esta versão porque, com ela, você de fato tem uma configuração inicial onde tem um componente baseado em classe aqui, o que torna mais fácil acompanhar neste curso, onde primeiro começamos com componentes baseados em classe e depois focamos em componentes funcionais com hooks em mais detalhe. Então é por isso que estou usando a versão 1 aqui. Se você estiver usando react-scripts versão 2 ou superior, tem uma abordagem alternativa para habilitar este recurso que estou prestes a te mostrar aqui; porém, estou usando a versão 1, então vou te mostrar a abordagem que funciona com esta versão.

Para isso, você precisa encerrar seu servidor de desenvolvimento e então rodar npm run eject na pasta do seu projeto, rodando este script. O que isto vai fazer é ejetar desta configuração por baixo dos panos, onde você não tem realmente acesso ao arquivo de configuração do webpack subjacente e assim por diante, e te dar acesso aos arquivos de configuração, para que você possa ajustar como seu código é empacotado e assim por diante, e há algo que vamos precisar ajustar ali.

Então, se você rodar npm run eject aqui, vão te perguntar se você quer ejetar, e você pode responder y, de yes, e você pode receber um erro, como estou recebendo aqui, de que você tem mudanças não commitadas. Para isso, vou só adicionar e fazer um commit. Isso só se aplica se você estiver usando Git para controle de versão; se não estiver usando isso, não vai receber esse erro. Então vou criar um commit rapidamente e então rodar npm run eject de novo e dizer y, de yes, aqui.

E agora o que você tem é uma nova pasta scripts e uma pasta config, e, naquela pasta config aqui, você vai encontrar um arquivo webpack.config.dev.js e um arquivo webpack.config.prod.js. Estes são os arquivos de configuração que já são usados por baixo dos panos por este ferramental do React aqui. Você vai ver que o arquivo package.json também mudou: temos bem mais pacotes aqui agora. Estes são, no fim, pacotes usados por baixo dos panos pelo create-react-app para te dar aquele servidor de desenvolvimento e fazer o build do seu app e empacotá-lo.

## modules e localIdentName no css-loader

E, se você acessar esta configuração do webpack, que é a ferramenta usada para tudo isso agora, então há muitas coisas que você pode ajustar, e você só deveria ajustá-las se realmente souber o que está fazendo. Há uma opção específica que é importante para nós, porém. Se você rolar para baixo até encontrar esta coisa test css aqui, vai ver que estamos usando o css-loader, e ali você vai encontrar algumas opções. E agora esta é a parte que você pode ajustar e que deveria ajustar.

Se o seu arquivo de configuração parecer um pouco diferente, também confira a aula em texto depois desta aula, onde mostro arquivos de configuração com aparência diferente e como você os ajustaria. Então dê uma olhada naquela aula nesse caso. Se parecer assim, então aqui está o que você precisa ajustar nas opções aqui.

Você tem importLoaders: 1. Agora ali você também precisa adicionar uma entrada modules e defini-la como true, e então uma entrada localIdentName, que você define como uma string que deveria parecer assim: colchetes name, underscore underscore, colchetes local entre os colchetes, underscore underscore, colchetes hash:base64:5.

Agora, isso parece muito estranho. O que tudo isso significa? Isto habilita o recurso de CSS Modules, que estamos prestes a usar, e isto vai ser usado por esse recurso para gerar dinamicamente nomes de classe CSS únicos, no fim.

Agora também precisamos fazer o mesmo no arquivo de produção. Então você pode copiar estas duas linhas, ir ao arquivo de produção da configuração do webpack e também procurar pelo test css ali, e ali também adicionar estas duas entradas a estas opções do css-loader. Agora, com isso, você pode rodar npm start de novo, e deveria agora ainda funcionar muito bem, sem nenhum problema.

## import classes from './App.css'

Agora, o que ganhamos adicionando estes itens de configuração, porém? Se formos ao App.js, agora podemos importar daquele arquivo CSS de uma forma diferente. Podemos importar classes de, por exemplo, e você pode nomear isto aqui como quiser. Agora, esta é uma forma diferente de importar do arquivo CSS, que agora é suportada pelo script de build subjacente, por causa dos ajustes que acabamos de fazer.

O que isto vai fazer é importar todas as classes que exportamos aqui, por exemplo Button, que vou rotular com o B maiúsculo; não precisa fazer isso, só quero fazer para ficar alinhado com App. Vai importar estas classes aqui, no fim, como propriedades neste objeto.

O que isto significa? Significa que, se descermos ao nosso botão, eu não adiciono Button assim. Em vez disso, aqui adicionamos algo dinamicamente: apontamos para classes.Button. Agora, precisamos ter cuidado aqui, porque já tenho uma constante classes aqui. Então, para evitar conflitos de nome, vou renomeá-la para assignedClasses aqui, e aqui, e aqui, e o que eu empurro aqui também não é red, mas em vez disso classes.red, referindo-se àquele import que estamos importando do arquivo CSS, e aqui é classes.bold.

Agora também precisamos ajustar isto aqui e apontar para classes.App. Então, efetivamente, estou apontando para propriedades neste objeto classes, e as propriedades para as quais estou apontando são nomes de classe que configurei no App.css: App, red, bold, Button.

## O que acontece no build

Agora, o que estou fazendo aqui? O recurso de CSS Modules é um recurso aplicado por alguma ferramenta que é parte do processo de build. Então o processo que pega nosso código e então o compila, o transforma e o empacota, e este processo simplesmente detecta este tipo de import de um arquivo CSS e entende que não queremos só adicionar o CSS como ele é, mas, em vez disso, ele agora olha dentro do arquivo CSS, transforma cada nome de classe aqui num único, num aleatório único, e nos retorna um mapa destes nomes de classe únicos gerados, mapeados para os nomes de classe que escolhemos aqui, como propriedades neste objeto, que importamos.

Então cada nome de classe que temos no arquivo CSS agora é uma propriedade deste objeto importado, e o valor de cada propriedade vai ser este nome de classe único gerado aleatoriamente por este pacote. O resultado é que, se eu agora salvar isto, você vai ver que tudo ainda funciona, mas, se analisarmos este botão, você vê que a classe que ele tem agora é na verdade App, Button, algum hash aleatório. É isto que quero dizer: este é este nome gerado aleatoriamente, seguindo nossa convenção de nomes que configuramos na configuração do webpack, no fim.

Isto tem garantia de ser único só neste componente, só no componente App, então não pode conflitar com outros componentes, porque só aqui estou importando do App.css dessa forma. Se eu usar, digamos, o nome de classe Button escrito assim em outra parte do meu app, ele não vai conflitar com os estilos aqui, porque isto na verdade não vai ser aplicado como uma classe Button ao elemento, mas como este nome gerado. Esta é a ideia por trás de CSS Modules e, portanto, eles nos permitem mover código para arquivos CSS e ainda importá-lo de uma forma que tem escopo neste componente.

## Estilos dinâmicos com CSS Modules

Agora, a pergunta, claro, é como podemos agora implementar tais mudanças de estilo dinâmicas. Agora não estamos mais definindo os estilos no código JavaScript, mas em arquivos CSS. Bem, só temos que adicionar classes CSS diferentes com base nos estilos que queremos.

Então podemos ir ao App.css e então ali podemos adicionar uma nova classe, Red. E aqui eu especifico um seletor de que isto só tem efeito se estiver num elemento que também tem uma classe Button, e ali, em Button.Red, agora podemos definir background-color como red. E também adiciono Button.Red:hover para definir estilos de hover específicos, onde quero usar background-color e defini-lo como salmon. Agora, o estilo de hover padrão do botão ainda vai se aplicar, mas isto vai sobrescrever a cor de fundo; a cor aqui vai ser mantida.

Então agora, com isso, adicionamos uma nova classe. E, a propósito, esta não é para ser confundida com esta classe red: esta tem um r minúsculo, esta tem um R maiúsculo, e esta também só tem efeito se estiver num botão.

Então agora, no App.js, podemos mudar nossas classes aqui no botão dinamicamente, com base na condição que temos para isso. Então poderíamos dizer que temos, digamos, não aquela constante style aqui, mas lá em cima, abaixo de persons talvez, temos uma variável btnClass, que inicialmente é um array onde só temos classes.Button, com um B maiúsculo. E lembre-se: isto vai simplesmente ser um ponteiro para este nome de classe único que é gerado pelo pacote de CSS Modules, e é esta classe Button que vou aplicar lá embaixo.

Então aqui vou adicionar btnClass.join, assim. Então, como temos um array aqui, quero unir todas as classes que estão ali juntas, com um espaço em branco no meio. Podemos, claro, também nomeá-la btnClasses, se você preferir assim.

E agora aqui, neste lugar onde precisamos mudar estilos dinamicamente, definimos btnClass, ou não a definimos, mas empurramos uma nova classe para ela, e essa é classes.Red, R maiúsculo, usando esta classe Red especial que acabamos de adicionar. Então agora isto vai ser um array: btnClass vai ser um array com a classe Button e com a classe Red, e as duas combinadas aqui vão ter este efeito.

Então agora, com isso, se salvarmos isto e recarregarmos, você vai ver que, se eu alterno, temos o botão vermelho com o fundo salmon; se não alternamos, temos o botão verde com o fundo verde. E você vai ver à direita que uma nova classe é adicionada quando alternamos. Então é assim que poderíamos implementar isto com CSS Modules: simplesmente adicionamos classes CSS diferentes.

## Outra forma: seletor .App button

E outra forma de implementar isto seria dizer: bem, em vez da minha classe App, todo botão deveria ter este estilo. Então aqui poderíamos dizer .App button, assim, usando o seletor de tag button aqui, não uma classe. Este é só um seletor de tag agora; só App como seletor de classe. E então aqui dizemos: bem, qualquer botão com a classe Red dentro da nossa classe App vai ter estes estilos.

Então agora usamos um seletor CSS mais complexo, ou um pouco mais complexo. Dizemos: todo botão dentro de um elemento que tem a classe App deveria ter aquele estilo, e todo botão dentro de um elemento com a classe App que também tem a classe Red deveria ter estes estilos. Agora, como meu botão aqui está dentro de um elemento com a classe App, este botão vai receber estes estilos.

E então poderíamos simplificar isto aqui para dizer que só queremos adicionar btnClass aqui, e btnClass não é um array, mas btnClass é igual a classes.Red aqui; então à minha classe especial, que quero adicionar eventualmente. E, por padrão, btnClass simplesmente é vazia. Então, por padrão, vamos ao lugar onde btnClass é definida aqui, porque não estamos trabalhando com uma classe Button padrão, mas qualquer botão dentro de um elemento decorado com a classe App vai ter aquele estilo, e teríamos o mesmo efeito de antes.
