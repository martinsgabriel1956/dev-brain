# Documentação do Mocha e code coverage

Voltamos com um curso JavaScript Ninja, Fernando Daciuk, que agora nós vamos dar uma olhada na documentação do Mocha. O módulo ideal é aquela interface que a gente tem para escrever testes. O site Mocha já está exposto aqui, e você consegue acessar e escrever isso de forma bem fácil utilizando Mocha.

## O site do Mocha

Conclusão pra você facilitar a visualização de algumas features, está? Ideal, ele tem seu suporte no browser. Ele tem suporte a async, incluindo o promises. Esses eu posso fazer teste com coverage reporting, então posso mostrar a quantidade de código coberto por testes. Diferença de suingue e suporte. Pode escolher que tenho mais do que uma vez JavaScript para rodar os testes. Então tem mais coisa aqui.

Está aqui a tabela de conteúdos do que ele faz, algumas fotos, da forma de instalação, como iniciar. Basicamente, instalação dele, que ele: `npm install -g mocha`, como ele já tinha mostrado para vocês, né. Para iniciar seu uso, ele: `npm install mocha`; de teste, queria que ele tenha o diretório de teste e executá-la. Habilitar o editor, escreve os teus testes, que ele está fazendo testes com um módulo `assert`, de equações só.

Você vê que ele [usa] `describe`. Aqui você vê que ele tem um `describe` dentro do outro, ou seja, você vale, você consegue... você pode utilizar isso aqui, um `describe` dentro do outro, para organizar como vão ficar todas as cenas. Só estou aqui em um `describe`; ele mostra que, se você tivesse um outro dentro, ele mostraria indentado aqui, e que iria mostrar todos os testes baseados nesses `describe`. O `describe` vai servir pra você criar um módulo, criar um envoltório para seus testes. Basicamente isso aqui você vai fazer os teus testes. Aí você rodou o Mocha e ele vai mostrar pra você o teste que você executou, fazendo você sonhos.

Que ele mostra algumas bibliotecas que você pode utilizar pra asserção, que é o should.js, expect.js. O tem, tem, tinha `assert`. Taí, o `should`... São vários estilos, de estilos de você escrever essa asserção. Tenho o Mercedes... tem ele no `expect`. Então a gente utilizou o Chai. Eu acho que o mais legal, sozinho, tinha a documentação mais completa, e o mais legal foi te utilizar. Ele tem vários formatos que você pode utilizar. Então, recomendo bastante [o] uso do Chai. Se você quiser testar outro, `expect`, `should`, você pode testar também, que ele funciona muito bem.

## Testes assíncronos e o done

Você pode fazer o teste de async. Você pode fazer testes async. Então pode salvar dados no banco. Você pode fazer vários tipos de teste. Ele só vai executar aquele teste quando terminar, está? Aqui, para você fazer o teste async, como, por exemplo, você precisa passar o método `done`. Passado esse método `done`, você executa ele. Ele é um método de resposta pra dizer [ao] Mocha que, quando executa ele ali, que você terminou a sua função.

Então ele está criando aqui um novo usuário, Luna, está salvando na base. Como você, aqui, provavelmente vai ser async, ele não sabe quando ele tem que terminar. Então você executa `done` aqui no final, e quando ele executar esse cara, é aí que ele vai, que ele vai finalizar esse teste, pra dizer se passou a tua asserção ou não. Ok.

Então, aqui tem várias falhas, coisas da documentação, trabalhar com promises, está? Tem várias coisas aqui que você pode utilizar.

## Hooks: before, after, beforeEach e afterEach

Ele tem alguns hooks que você pode utilizar, que é o `before`, `after`, `beforeEach`, `afterEach`. Quem são esses caras? Que o `before`, ele roda antes de todos os testes, está? Basta você colocar dentro dessa função `before`. Ele vai rodar antes de rodar os `it`, que são esses testes aqui que você escreveu. Então, o que é que se faz aqui dentro? Você coloca o `before`, faz uma função de callback aqui, e tudo [o que] tiver aqui dentro vai executar antes de começar a executar os testes. O `after` vai executar depois de rodar todos os testes.

Ele tem também o `beforeEach`, que ele vai executar, por exemplo, lá, tem um código que eu vou rodar. Por exemplo, antes de cada teste eu preciso executar alguma coisa, eu preciso [a]locar algum dado, preciso fazer qualquer coisa: eu posso utilizar o `beforeEach` para fazer isso. Se você for utilizar a mesma quantidade de código, os mesmos códigos para cada teste, antes de cada teste você pode colocar no `beforeEach`. E se você quiser, por exemplo, limpar os testes, ou limpar uma variável qualquer depois de cada teste, você pode utilizar, por exemplo, `afterEach`, que ele vai rodar depois de cada teste executado.

Então, por exemplo, montar um `console.log`, que... colocar `before`, só pra você poder visualizar. E vou que [o] `console.log`, se ver aqui, ele roda `before`. E depois de ler os testes, a utilizar o `after`... `console.log`, logo você vê que aqui ele vai rodar, então, depois que ele executar todos os testes. E tem o `beforeEach`, que ele faz a execução de cada teste, que estão fora de cada teste, ele executa. Então ele dá `beforeEach` do teste, `beforeEach` do teste inteiro. `afterEach`, `afterEach`, `afterEach`, que ele vai executar depois de cada teste.

Então ele roda `before` antes de todos os testes; aí, antes do teste, ele roda o `beforeEach`; enquanto o teste... do `afterEach`. Do próximo, roda o `beforeEach`, esse teste, roda `afterEach`, até que, no final de todos, ele roda o `after`, que roda no final de todos os testes. Então, esses caras, você consegue utilizar essas funções aqui se você precisar fazer alguma coisa qualquer antes de executar cada teste, depois de executar cada teste. Quem tem vários testes aqui, várias coisas que você pode utilizar. É bastante interessante você dar uma lida na documentação se você quiser saber tudo o que o Mocha faz, porque ele tem bastante coisas interessantes que a gente pode visualizar. Ok.

## Code coverage

Bom, code coverage... e code coverage, quando ele, basicamente, você vai ficar como leitura de um código que acompanha tudo. Como assim? Verificar quanto do teu código está coberto por teste.

Quando você tem interesse em saber, por exemplo... você tem um... olha, o exemplo do nosso módulo de soma, que a gente não sabe quanto ele está coberto por teste. A gente sabe, como o módulo [é] pequeno, basicamente tudo que tem nele está coberto por um teste. A gente testou o retorno da função. No caso, aqui a gente testou se o método é uma função; se eu passar o 1 e 9, ele retorna 10; se eu passar 2 e 3, ele retorna 5. Ou seja, se eu passar valores diferentes, ele vai retornar a soma correta desses valores. Se eu passar só o parâmetro, ele traz um erro. Se eu passar algum parâmetro que não seja um número, ele também retorna o erro. Então, isso eu estou testando.

## Istanbul

Mas como, e como saber a quantidade do nosso código que está realmente coberto por teste? A gente pode utilizar, então, um módulo chamado Istanbul, que ele vai fazer esse teste de cobertura pra gente, pra mostrar pra gente quanto o código está coberto: isso aqui falta cobrir, isso aqui já está coberto, como quem tinha que estar ali. Está bom?

Pra começar, então, você vai usar o npm: `npm install -g istanbul`, pra instalá-lo globalmente. Se você tiver no Linux ou no Mac, provavelmente vai precisar do `sudo`. Isso aqui vai fazer instalação do Istanbul. Eu já tenho ele aqui no meu colo, e começou: o rodo Istanbul.

Pra saber, só pra você ter uma ideia, essa estrutura que eu tenho hoje: então criou uma pasta de módulos por causa dos meus pacotes no `package.json`. Quer dizer: eu tenho o Chai, então eu dou de `node_modules`; eles, eu tenho lá o pacote do Chai, que eu instalei pelo `package.json`, para cuidar das minhas dependências. E tenho esse `src` e `test`, que são os meus diretórios: vai ser o `src`, com o código, e o `test`, que [é] o meu diretório de teste.

Como é que você executa coverage? Esse teste, primeiro, você vai executar `istanbul`, e `istanbul cover`. Como a gente vai utilizar o Mocha, a gente precisa utilizar o `_mocha`, que vem junto com o... logo, do Mocha. No Windows ele pode ter alguns problemas se você não tiver instalado no local, então a gente vai fazer isso aqui: `npm install --save-dev mocha`, porque você está lá: Mocha localmente na minha aplicação aqui, para eu poder testar somente para ambientes de desenvolvimento; por isso, `--save-dev`, está?

E olha que eu tenho milhares... tal Mocha. Beleza. E sabor que eu vou fazer: vou mandar o Istanbul, eu vou passar o caminho do `node_modules`, `.bin`, `_mocha`, quando ele vai embora. Esse cara que vai trazer os testes daí. Eu vou passar esse comando do `_mocha`, como você executasse um Mocha normal, né. E vou passar o diretório de teste, lá, se eu precisar passar. Se for o `test` mesmo o nome do teu diretório, e todos os teus testes estiverem na raiz, você não precisa passar nada, é só executar isso aqui. Se não, você precisa passar o nome do teu diretório, e se ele tiver, o nome dos teus arquivos que você quer testar. Como nós estamos já no diretório correto, vamos executar só dessa forma.

O que que ele vai fazer? Olha só: ele vai executar os testes, vai passar todos os testes. Vai dizer que ele escreveu um coverage object nesse caminho, que ele escreveu um report nesse caminho aqui, e ele vai dizer que o estado, o resumo do nosso tudo, da nossa cobertura de código.

## Statements, branches, functions e lines

Então eu tenho 100% de cobertura para os meus statements, no caso, que são as minhas instruções. Eu tenho 100% de cobertura para branches, que, no caso, não entrou no lugar de instruções, que são ifs, while, for, por exemplo, um if, else, switch, enfim. Tenho 100% de cobertura para todas as minhas funções. Tenho cem por cento de cobertura para as minhas linhas. Então, todo meu código está coberto por testes.

Se você vem agora de o diretório `coverage`, aqui dentro... Só que legal. `clear`, só pra você poder visualizar. Se eu acessar o diretório `coverage`, dentro dele, disse, o diretório aqui. Ele pode... se acessar, ele sabe que você tem um HTML e um endereço HTML, CSS e JavaScript.

O que [é] esse cara aqui? Isso aqui, na verdade, é uma interface HTML que ele criou para que você possa visualizar o coverage no browser. Por exemplo, se você executar isso aqui no browser, você vê... o servidor aqui só para facilitar, mas você pode executar direto o `index.html` aqui da... o browser vai executar aqui na porta 9 mil, `http-server -p 9000`.

Olha só: ele vai mostrar que eu tenho no meu diretório, né. Aqui toda minha cobertura, como [está] minha cobertura no código. Se acessar `src`, eu vou ter o meu arquivo `sum.js`, que é o meu, o meu, é um padrão. E aqui eu vou ver... aqui eu digo: todo o meu código coberto por testes. Então, basicamente, os meus testes estão passando uma vez por aqui, tô passando quatro vezes por aqui, uma vez por aqui, três vezes por aqui. Aqui ele mostra quantas vezes teus testes estão passando pelo teu código. Aqui eu, eu consigo ver: aqui, 100% do meu código está coberto com o teste.

## Cobertura parcial: comentando os testes

Como seria se o meu código não tivesse coberto por testes? Por exemplo, vou deixar só o teste de função, para você poder visualizar. Vou deixar só de função para você visualizar, e executar aqui o Mocha. Só executa o Mocha. Ele vai passar, vai dizer que tem um teste passando, porque eu tenho o teste dizendo que o meu, o meu módulo `sum` retorna uma função.

Só é possível executar o Istanbul [cover], `_mocha`... `cover`, `_mocha`. Que vai acontecer? Ele vai trazer o report para mim, dizendo que eu tenho 36 por cento dos meus statements cobertos por código, 0 por cento de branches, de zero por cento de functions, e 33... 36 por cento de [linhas] cobertas pelo código.

Da [tela]... pra visualizar que a tela, disse, vai ficar vermelho. Vai mostrar que isso aqui ainda não está coberto por um código. Ele mostra só que está coberto, que é essa exportação aqui. [Ele] não pode estar passando uma vez por aqui... ninguém está passando uma vez por aqui, porque eu tô inserindo ele aqui no meu módulo, [no] teste meu. Então ele está passando uma vez pelo `module.exports`. Ele está passando uma vez pela função, porque ele precisa passar a função pra frente, mas ele não está fazendo nada com ela. Ele está fazendo a leitura dessas outras funções aqui, tá?

Então, por isso que eu ainda tenho 36 por cento, apesar de não ter praticamente nenhum teste, ter um único teste que mostra que ele retorne essa função. Eu tenho só 36 mil... 36 por cento do novo código coberto por teste.

Então, essa cobertura [vai] atual[izando] conforme eu me escrevendo os meus testes. Era só vou comentando aqui, aos poucos. Descomentei, rodei o Mocha, e ela só passou dois testes. Mandei o Istanbul, e agora já aumentou um pouquinho. Agora os meus statements... olha só, vou executar aqui. Agora eu dei os meus statements: 81 por cento das minhas instruções cobertos por teste; 75 por cento das vezes, você seja, esse aqui não está coberto por testes, ou seja, ele não tá entrando aqui. Esse aqui também não está entrando, não está coberto por testes. Possui 75 por cento das minhas, isso que ele tá... ele está testando alguma coisa que seja parente, por algum motivo. Cem por cento das minhas funções estão sendo executadas: ele executa, que ele chega [a] executar a função, mas ele não está testando por ela o retorno dela. E 81 por cento das minhas linhas estão cobertas por testes. Falta duas linhas aqui [que] eu publiquei teste.

Se eu [des]comentar esse próximo teste aqui, executar novamente o Istanbul, três testes vão passar. O meu teste, a minha cobertura, já vai aumentar um pouquinho mais forte. Então tenho: foi 81, 75, 100, 81. Isso aqui vai pra... aumentou um pouquinho, adaptando, ou testando a mesma ordem em cima. Manteve a cobertura.

Agora vou testar o primeiro erro. Testei o primeiro erro. Olha só: agora já aumentou a cobertura, que estava amarelinha; ele já ficou verdinho. Ou seja, testei o primeiro `if` aqui; ele está passando no teste, está passando por aqui, está testando esse. Beleza. Falta cobrir ainda esse `if`, aqui. Como faço para cobrir? Esse meu próximo teste cobre aquele último. Rodando aqui o Istanbul... Olha só: agora eu tenho 100 influenciando no código, sendo coberto por testes. Executar aqui a 100%, ou seja, todo meu código está coberto por testes.

## Cobertura não garante que o código funciona

Bom, o coverage, acha que ele não vai garantir que o teu código tenha funcionando 100%, mas ele pode te dar uma boa garantia. Ele... porque não vai garantir que está funcionando 100%? Porque você pode ter escrito um teste que ele não testa realmente, de... Ele simplesmente... simplismente posso testar: `expect`... o `1`... é outro. Isso não vai testar nada. Ou então pode mudar: isso não vai dizer nada no teu código. Ele vai cobrir por algum... e alguma, alguma parte do código, ele vai ter cobertura, só que ele não vai testar nada.

Então, os teus testes, eles precisam ser limpos, precisam ser pequenos, não podem... Eles têm que ser limpos da mesma forma como [você] escreve código, da mesma forma como você está aprendendo a escrever código limpo. Os teus testes também precisam estar escritos no formato de código limpo. Eles não podem ser muito grandes. Teus testes, eles têm que testar uma parte. Princípio no seu... decidem persistência testes unitários.

## Testes unitários e testes como documentação

Basicamente, esses testes que [a gente] está fazendo são testes de unidade, que eles testam uma única parte do teu código por vez. Testei o erro, testei outro erro, testei o retorno da cada teste vai fazer, vai testar uma única parte do código. Isso se chama testes unitários, ou testes de unidade. Então, é importante que os teus testes, eles mantenham o sempre esse padrão: além de serem testes limpos, serem pequenos, e que testem realmente aquilo que o código está fazendo.

A ideia do teste é exatamente essa: ele serve para automatizar aquilo que você faria manualmente. E, de quebra, você ainda ganha com uma pequena documentação do teu código, que ele vai te dizer o que o teu código faz. Basicamente, você vai acabar ganhando, de quebra, uma documentação do teu código quando você executar os teus testes.

## O plugin de coverage do Atom

Então, é interessante também, se você utilizar o Atom... tem alguns outros editores também têm isso, mas o Atom, ele tem um plugin chamado, ele, como forte, já que você consegue utilizar aqui. Ele convence, no caso, do disco. E, se você utilizar aquilo, ele é convicto de que ele faz, ou ele mostra, quanto do teu projeto está coberto por testes, e ele mostra no arquivo aqui a cobertura de teste.

Por exemplo, se eu remover algum teste daqui... por exemplo, vou remover esse aqui, que testa a soma dos valores, e vou rodar novamente o Istanbul. Ele vai gerar aquela pastinha `coverage` novamente, e vai atualizar o arquivo, e, olha só, ele vai ver aqui: tudo isso aqui está coberto por um código, menos a linha que está marcada de vermelho. Então, o Atom tem essa funcionalidade, que você consegue utilizar.

E você vê que não adianta você simplesmente executar o código. Você precisa encontrar o código e rodar o coverage, porque ele pega informações dessa pastinha `coverage` aqui. Então você roda novamente o Istanbul, ele vai atualizar o coverage, e daí você atualiza aqui, que ele vai fazer a atualização pra você, e vai mostrar o que está coberto por teste, o que é que não está coberto por... Dá pra tirar daqui. Enquanto a gente tiver ele como INFO, jogou de novo. Ele vai esconder os testes, ou os arquivos, que estão cobertos ou não.

## Desafio da semana 33

Então, basicamente, era isso que eu queria mostrar sobre isso pra vocês. Tem bastante coisa ainda que a gente pode ver sobre o teste, que ele pode ver. Eu queria só mostrar uma introdução mesmo pra vocês, para você ter uma ideia de como fazer teste escrito. E era isso que eu queria mostrar.

O desafio da semana 33 vai ser uma continuação dos desafios anteriores. É uma continuação dos desafios, onde você vai continuar fazendo aquele módulo em que a gente começou no primeiro ano, do primeiro desafio do nosso projeto final.

E se você tiver alguma dúvida, já sabe: me mandou um e-mail, abriu mais de videogame, comentando que é um pouco ético, mandar... você entendeu que eu vou ter um problema. Se tiver alguma dúvida com relação a isso, que eu, me... teste, se quiser entrar mais a fundo, conversar um pouco, trocar uma ideia sobre isso. Minha vida está quente, vai trocar, mas eu, em relação a isso, para ver um pouco mais sobre essa parte de código, TDD, BDD, é quase de está. Como você cobriu o teu código ali melhor, com testar.

Bom, era isso que eu queria mostrar, então, para essa semana. Desejo a você uma ótima semana, um ótimo estudo, e até a próxima.
