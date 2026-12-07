# Compilação, interpretação, código fonte, código objeto, máquina virtual

Olá, pessoal, tudo bem com vocês? Vamos continuar nem a nossa explicação sobre os conceitos relacionados à programação.

Então veja bem: nós falamos lá atrás que, para você criar um programa, você precisa de quatro coisas: primeiro, escolher uma linguagem de programação; segundo, uma IDE, hum, terceiro, um compilador; e quarto, uma máquina virtual ou um gerador de código para executar o programa. Hum, o compilador é o cara que transforma o código fonte em código objeto, e a máquina virtual ou o gerador de código é o que permite o código objeto ser executado.

Então, nesse vídeo agora, nós vamos ver esses dois últimos tópicos no mesmo vídeo, porque eles estão extremamente relacionados, ok? E também vamos ver os tipos de código que a gente tem, que é código fonte e objeto. Então vamos lá, vamos ver cada um desses conceitos.

## Código fonte

O primeiro deles é código fonte. Que é o código fonte, pessoal? O código fonte é aquele escrito pelo programador em linguagem de programação. Todos aqueles exemplos que eu mostrei lá para vocês da solução do problema da média e escrito em várias linguagens diferentes, eu mostrei o código fonte, ou seja, o código escrito em cada uma das linguagens de programação. E este código aqui que nós programadores escrevemos, esse código, entretanto, pessoal, ele não é entendido pelo computador nem pelo sistema operacional. Ele tem que ser convertido em um código que possa ser executado.

## Compilação

É aí que começa a explicação do que a gente chama de compilação. Compilação é um processo que transforma o código fonte no que a gente chama de código objeto. Esse processo é feito por um software chamado compilador. Durante o processo de compilação, o compilador faz a análise léxica e sintática. Se tiver algum erro léxico ou sintático no meu código fonte, a compilação é abortada e o programador é obrigado a corrigir os erros que porventura existam.

Muito bem. Uma vez que o código fonte foi compilado e transformado em código objeto, esse código objeto vai ter que passar por um gerador de código para que seja feito um processo chamado construção, ou build. E aí sim esse código executável pode ser executado pelo sistema operacional. Este modelo de compilação e execução que você está vendo aqui é adotado por algumas linguagens, como, por exemplo, linguagem C e C++.

Só para você ter uma ideia de como esse procedimento funciona, eu vou voltar aqui na minha IDE Code::Blocks, onde eu abri um novo projeto que está nessa pastinha, `exemplo-media-cpp`, que é essa pastinha que está no meu sistema. Perceba que no meu projeto ele tem um arquivo chamado `main.cpp`, que é o código fonte. Esse mesmo arquivo `main.cpp` eu posso visualizá-lo aqui na pastinha onde está o meu projeto.

Quando eu aperto aqui no botão Build and Run, o que o Code::Blocks faz: ele aciona o compilador e o gerador de código, compila o projeto, gera o código e aí ele roda o programa pra mim. O programa está aqui, rodando. Legal.

Durante esse processo de compilação e geração de código, olha só o que aconteceu aqui na pasta do projeto: o Code::Blocks criou [uma] subpasta chamada `obj`. Se eu entrar aqui dentro dessa pasta, olha só, vai ter uma outra pasta e, dentro dela, o arquivo `main.o`. O ponto O é a extensão do arquivo objeto, ou não só do código objeto. Além disso, o Code::Blocks criou uma outra subpasta, chamada `bin`. Quando eu entro aqui dentro, ele criou um arquivo com a extensão `.exe`, e esse aqui é um arquivo executável, que eu consigo executá-lo simplesmente dando um duplo clique aqui.

Então, com essas ferramentas, como o Code::Blocks, o compilador e o gerador de código associado a ele, eu consegui efetuar esse processo que está ilustrado aqui.

## Interpretação

Entretanto, nem toda linguagem utiliza esse processo. Existe também um processo chamado interpretação, que é quando eu tenho um software chamado interpretador, que ele vai ler o código fonte e vai realizar análise léxica, sintática [e] a geração de código sob demanda. Ou seja, gradualmente o interpretador vai lendo o código fonte, traduzindo ele para o código executável e executando. Esse modelo de interpretação e execução é usado por várias linguagens, tais como PHP, JavaScript, Python. São as linguagens interpretadas.

## Abordagem híbrida

E nós temos ainda uma terceira abordagem, que é a abordagem híbrida. É quando eu tenho o código fonte, esse código fonte passa por uma pré-compilação, que faz a análise léxica e sintática também, gerando um código objeto que recebe o nome de bytecode. O bytecode é um código já pré-compilado, porém, ao invés de passar por um gerador de código e gerado um código executável, esse bytecode vai ser executado por uma máquina virtual, que faz a interpretação desse bytecode, e aí sim a geração de código sob demanda e a execução do programa.

Essa abordagem híbrida de compilação, interpretação e execução é adotada por algumas linguagens, tais como Java e o C#. A máquina virtual que executa o bytecode Java é chamada de JVM, Java Virtual Machine, e a máquina virtual que executa o bytecode C# é chamada de Microsoft .NET Framework.

Só para você ter uma ideia, eu vou vim aqui na minha IDE Eclipse, onde eu tenho o código fonte de um programa Java que eu escrevi, que está dentro de uma pasta chamada `exemplo-media-java`. Se eu vir aqui nessa pasta, eu vou encontrar aqui a `src`, que é a abreviação de source, ou seja, fonte. Dentro dela vai estar o meu código fonte, que é o `Main.java`, que é o arquivo que está aberto aqui no Eclipse. Porém, o Eclipse também criou uma subpasta chamada `bin`, onde ele gravou o arquivo lá, `Main.class`, que é o bytecode, ou seja, o código pré-compilado a partir do meu código `.java`. Este arquivo com a extensão `.class`, para ele ser executado, eu tenho que executar a partir da máquina virtual.

Dessa forma, quando o desenvolvedor for entregar um produto desenvolvido em Java, ele tem que entregar não só os arquivos pré-compilados, como também a máquina virtual do Java, para que o programa possa ser executado.

A linguagem C#, da mesma forma: você escreveu o código fonte do seu programa aqui no Visual Studio, que é aqui, no meu caso, está na pasta `exemplo-media-csharp`, é o arquivo chama `Program.cs`. Se você olhar aqui na pasta normal, o arquivo está aqui, o código fonte. Porém, quando você manda compilar o projeto aqui, e compilar o projeto, o compilador do C# grava o bytecode compilado na pastinha `bin` na forma de um arquivo `.exe`. Porém, este não é um arquivo `.exe` comum. Quando executado, este arquivo vai acionar a máquina virtual Microsoft .NET Framework, e aí sim ele é executado em cima da máquina virtual.

## Vantagens da compilação e da interpretação

Muito bem, pessoal, existem vantagens e desvantagens da compilação e na interpretação. Uma vantagem da compilação é a velocidade do programa. Como todo o processo de compilação e geração de código é feito previamente, é natural que o programa vai ficar mais rápido. Além disso, quando você está mexendo com uma linguagem compilada, você tem um maior auxílio do compilador antes da execução, porque o compilador, ele faz a análise léxica e sintática e não deixa você nem executar se tiver algum erro léxico ou sintático no seu programa.

A interpretação, por outro lado, tem algumas vantagens. Uma delas é a flexibilidade de manutenção do aplicativo em produção. Se você tem um aplicativo que já está rodando lá na empresa que te contratou e você precisa alterar alguma coisa nesse aplicativo, basta você trocar uma ou mais dos arquivos pontos que o programa continua executando normalmente. Você não precisa recompilar todo o aplicativo para que ele volte a funcionar.

Outra vantagem da interpretação é que você tem linguagens mais expressivas. Para entender o que é uma linguagem expressiva exige um pouco de conhecimento, mas, só para você ter uma ideia, é quando você consegue escrever uma solução elegante e complexa em poucas linhas.

Outra grande vantagem da interpretação é que você não precisa compilar o código fonte para rodá-lo em plataformas diferentes. Se você quer que o seu programa rode em Windows, Linux ou Mac, você não tem que mudar nada no seu código fonte, bastando ter um interpretador para cada uma destas plataformas.

Já a abordagem híbrida do Java e do C#, ela pega algumas vantagens dos dois mundos. Eu marquei com uma seta grossa aquelas vantagens que são muito bem aproveitadas na abordagem híbrida, e eu marquei com setas mais finas as vantagens [que] são parcialmente aproveitadas pela abordagem híbrida.

## As três abordagens em camadas

Para você visualizar como cada uma das três abordagens funciona, eu fiz um desenho esquemático. No caso das linguagens compiladas, você escreve o seu código fonte, compila esse código fonte para código objeto e, finalmente, você gera o código executável. Esse código executável, ele vai ser específico para cada sistema operacional e vai rodar logo em cima do sistema operacional, que está rodando em cima do hardware.

As linguagens interpretadas já funcionam um pouco diferente. Você escreve o seu código fonte e aí esse código fonte vai ser interpretado por um interpretador específico para o sistema operacional que você estiver usando. Perceba que, quando você tem uma linguagem compilada, se você quiser rodar o seu mesmo programa em outro sistema operacional, você vai ter que recompilar e gerar outro executável específico para aquele sistema operacional, enquanto que, na linguagem interpretada, basta você trocar o interpretador que o mesmo código fonte vai funcionar em outro sistema operacional.

As linguagens híbridas, como Java e C#, funciona da seguinte forma: você escreve seu código fonte, esse código fonte é pré-compilado para o bytecode e, finalmente, esse bytecode vai ser executado por uma máquina virtual específica do sistema operacional que você estiver usando. Se você quiser que o seu bytecode rode em outro sistema operacional, basta você trocar a máquina virtual.

## Resumo

Muito bem, pessoal, neste vídeo nós aprendemos várias coisas. A primeira coisa foi esse tipo de código, que é o código fonte e código objeto. O código fonte é aquele em que o programador escreve; o código objeto é aquele código que já é compilado, é feita a análise léxica e sintática, é gerado o código objeto. No caso das abordagens híbridas, como a linguagem Java e C#, esse código objeto recebe o nome de bytecode.

Nós também discutimos os modelos de execução, que é a compilação e interpretação e a abordagem híbrida. Cada um desses modelos tem vantagens e desvantagens. A abordagem híbrida pega um pouco das vantagens de cada um. No caso da abordagem híbrida, o programa, ele executa com uma máquina virtual. No caso da compilação, eu preciso de um gerador de código para gerar um arquivo executável.

Com essa aula, nós encerramos a explicação das quatro coisas necessárias para se criar um programa, que é escolher uma linguagem de programação, uma IDE e um compilador e um gerador de código, uma máquina virtual. No caso do Java, vai ser uma máquina virtual.

Então é isso, pessoal. Um grande abraço. Bons estudos, até a próxima.
