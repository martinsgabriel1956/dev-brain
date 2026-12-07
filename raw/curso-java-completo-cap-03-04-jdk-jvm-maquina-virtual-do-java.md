# JDK/JVM: máquina virtual do Java

Muito bem. Agora vou falar de uma coisa muito importante para entender, inclusive para quem é iniciante, que é a JVM, que [é] a máquina virtual Java. Essa máquina virtual do Java, pessoal, ela é necessária para executar sistemas em Java, e também você vai precisar dela enquanto programador para desenvolver os seus aplicativos em Java.

Vamos supor que você faz um aplicativo, aí você vai distribuir esse aplicativo para os seus clientes. Lá no computador do seu cliente, você vai ter que instalar [a] JVM para você poder executar o aplicativo que você fez em Java.

## Compilação e interpretação

Para a gente entender isso aqui direitinho, vamos explicar rapidamente aqui o que é compilação e interpretação. Você já deve ter ouvido falar na palavra compilador. Compilador é aquele programa, é aquele utilitário que transforma o código-fonte que o programador escreveu em um código compilado que pode ser executado pelo computador. Dois exemplos de linguagens que são tipicamente compiladas são as linguagens C e C++.

Por outro lado, você tem as linguagens interpretadas. Interpretador é um utilitário que pega o código-fonte e ele vai gradualmente interpretando aquele código e transformando ele para código executável. Dois exemplos de linguagens tipicamente interpretadas são PHP e JavaScript. Muito bem.

E, por fim, a gente tem algumas linguagens que adotam uma abordagem híbrida. Elas são pré-compiladas e depois o código gerado pela pré-compilação, ele é executado numa máquina virtual, que é o caso das linguagens Java e C Sharp, por exemplo. Muito bem, pessoal.

## Linguagem compilada

Dentro disso aqui a gente tem uma discussão muito interessante. Veja bem essa figura. Ela mostra o cenário de uma linguagem compilada. Aqui tem um programinha exemplo escrito na linguagem C++. Quando a linguagem é compilada, esse código-fonte aqui é escrito pelo programador. Ele tem que passar por um compilador, e esse compilador, junto com outras ferramentas que geram o arquivo executável, ele vai gerar o arquivo executável específico para aquela plataforma que você estiver usando.

Então, por exemplo, vamos supor que você tenha um computador, que é o hardware. Nesse computador eu instalei o Windows, que é um sistema operacional. Em cima desse sistema vai ter que rodar um programa executável específico para o Windows. O que isso significa? Significa que, se eu quiser pegar esse mesmo programa que eu escrevi no código-fonte em C++ e quiser executar esse programa, por exemplo, na plataforma macOS, eu vou ter que ter um outro compilador para traduzir esse código aqui para o executável para Mac. E aí sim esse executável vai rodar em cima do Mac. É esse o mesmo raciocínio: vale para o Linux e para outra plataforma qualquer.

O que é o problema disso aqui, pessoal? O problema é justamente a portabilidade. Não necessariamente esse código vai funcionar certinho para todas as plataformas, bastando apenas trocar o compilador. Eventualmente você vai ter que fazer alguma alteração nesse código.

As linguagens compiladas, elas têm a vantagem de serem muito rápidas, porque o código gerado é específico e roda diretamente em cima do sistema operacional. Por outro lado, você tem o problema da portabilidade, porque você tem um trabalho, um débito técnico pra você resolver quando você vai mudar de uma plataforma para outra.

## Linguagem interpretada

Muito bem. Por outro lado, as linguagens interpretadas já funciona de uma forma diferente. Aqui eu tenho aquele mesmo programa escrito em PHP. E como funciona a execução de um programa em PHP? O PHP, ele distribui o interpretador para cada uma das plataformas de sistema operacional. Então existe um interpretador para Windows, para Mac, para Linux e assim por diante. Isso permite que o mesmo código, sem nenhuma alteração, ele execute em sistemas operacionais diferentes. Isso é muito bacana.

Porém, como a análise do código e a geração do executável, ela é feita just-in-time, ou seja, ela é feita no momento que você está executando, esses programas tendem a ser mais lentos.

Então aqui você tem uma balança para você pesar: por um lado, as linguagens compiladas são mais rápidas e, por outro lado, as linguagens interpretadas, elas são mais flexíveis em relação à portabilidade e manutenção.

Existem outras questões aqui também importantes de serem discutidas. Por exemplo, a linguagem compilada é muito menos suscetível a bugs, porque o compilador ajuda você a verificar o seu código, verificar os tipos, e isso torna o sistema menos suscetível a ter erros depois, na hora que for rodar no cliente. As linguagens interpretadas, elas são mais difíceis de programar. Por quê? Porque ela é mais relaxada, a tipagem dele é mais fraca, e isso pode ser uma brecha pra bugs e problema se não for feito de forma correta.

Então essa balança entre a compilação e a interpretação, ela é muito complicada, depende muito do contexto. Se você opta por um lado, você vai ter prejuízo do outro, e vice-versa.

## Abordagem híbrida

Diante dessa polêmica, é aí que surgiram as linguagens que têm uma abordagem híbrida. Aqui eu tenho aquele mesmo programa escrito em Java. E o que é que acontece agora? Esse programa vai passar por um pré-compilador. Esse compilador, ele vai gerar o que a gente chama de bytecode, que é uma representação intermediária do código, já compilada, já garantida que está correta do ponto de vista sintático. E aí sim esse código, que já foi verificado, ele vai rodar em cima de uma máquina virtual.

Se o sistema é o Windows, eu vou ter a máquina virtual do Java para o Windows. Se o sistema for macOS, eu vou ter a máquina virtual do Java para o macOS. Se for Linux, para Linux, e assim por diante.

Essa abordagem híbrida, ela conseguiu obter vantagens dos dois mundos. Por um lado, você faz uma pré-compilação, você tem a verificação de tipos, mas, por outro lado, você tem a portabilidade muito facilitada, porque o mesmo bytecode que é gerado na compilação, ele é executado sem nenhuma alteração em qualquer uma das máquinas virtuais.

## Resumo

Então é isso, pessoal. Nós aprendemos que o modelo de execução do Java, ele é uma abordagem híbrida entre a compilação e a interpretação. O código-fonte é compilado para bytecode, que é uma representação intermediária, porém já está verificada, e aí esse bytecode, por sua vez, vai ser executado pela máquina virtual específica do sistema operacional.

Esse processo de executar o bytecode é chamado de compilação just-in-time. Essa compilação just-in-time é muito mais rápida que a interpretação, porque o bytecode, ele já está otimizado e garantido que isso está correto sintaticamente.

Beleza, pessoal, então é isso por essa aula. Um grande abraço. Bons estudos e até a próxima.
