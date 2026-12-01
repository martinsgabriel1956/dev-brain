# Capítulo 10 — Defina os Erros Para Fora da Existência

O tratamento de exceções é uma das piores fontes de complexidade em sistemas de software. O código que lida com condições especiais é inerentemente mais difícil de escrever do que o código que lida com casos normais, e os desenvolvedores frequentemente definem exceções sem considerar como elas serão tratadas. Este capítulo discute por que as exceções contribuem desproporcionalmente para a complexidade e, em seguida, mostra como simplificar o tratamento de exceções. A principal lição geral deste capítulo é reduzir o número de lugares onde as exceções devem ser tratadas; em alguns casos, a semântica das operações pode ser modificada de modo que o comportamento normal lide com todas as situações e não haja nenhuma condição excepcional para relatar (daí o título deste capítulo).

> **Nota do Tradutor (N.T.):** O título original "Define Errors Out Of Existence" (frequentemente associado ao livro *A Philosophy of Software Design* de John Ousterhout) refere-se à prática de alterar ou redefinir a semântica e a interface de um sistema de forma que certas condições de erro percam o sentido e simplesmente deixem de existir no domínio do problema, passando a fazer parte do fluxo normal. A tradução "Defina os Erros Para Fora da Existência" foi escolhida para manter a força da premissa original do autor.

## 10.1 Por que exceções adicionam complexidade

Uso o termo *exceção* para me referir a qualquer condição incomum que altere o fluxo normal de controle em um programa. Muitas linguagens de programação incluem um mecanismo formal de exceções que permite que elas sejam lançadas por códigos de nível mais baixo e capturadas pelo código de escopo superior. No entanto, exceções podem ocorrer mesmo sem o uso de um mecanismo formal de notificação, como quando um método retorna um valor especial indicando que não concluiu seu comportamento normal. Todas essas formas de exceções contribuem para a complexidade.

Um trecho específico de código pode se deparar com exceções de diversas maneiras:

* Um chamador pode fornecer argumentos inválidos ou informações de configuração incorretas.
* Um método invocado pode não conseguir concluir a operação solicitada. Por exemplo, uma operação de E/S pode falhar, ou um recurso necessário pode estar indisponível.
* Em um sistema distribuído, pacotes de rede podem ser perdidos ou atrasados, servidores podem não responder em tempo hábil, ou os nós (*peers*) podem se comunicar de formas inesperadas.
* O código pode detectar *bugs*, inconsistências internas ou situações para as quais não está preparado para lidar.

Sistemas de grande porte precisam lidar com muitas condições excepcionais, principalmente se forem distribuídos ou se precisarem ser tolerantes a falhas. O tratamento de exceções pode representar uma fração significativa de todo o código de um sistema.

O código de tratamento de exceções é inerentemente mais difícil de escrever do que o código para o caso normal (caminho feliz). Uma exceção interrompe o fluxo normal do código; geralmente, isso significa que algo não funcionou como o esperado e que uma operação não pode ser concluída conforme planejado. Quando uma exceção ocorre, o programador pode lidar com ela de duas maneiras, e ambas podem ser complicadas. A primeira abordagem é seguir em frente e concluir o trabalho em andamento apesar da exceção. Por exemplo, se um pacote de rede for perdido, ele pode ser reenviado; se os dados estiverem corrompidos, talvez possam ser recuperados a partir de uma cópia redundante. A segunda abordagem é abortar a operação em andamento e reportar a exceção para os níveis superiores. No entanto, abortar pode ser complicado porque a exceção pode ter ocorrido em um ponto onde o estado do sistema está inconsistente (uma estrutura de dados pode ter sido inicializada apenas parcialmente); o código de tratamento de exceções deve restaurar a consistência, por exemplo, desfazendo quaisquer alterações feitas antes da ocorrência da exceção.

Além disso, o código de tratamento de exceções cria oportunidades para que mais exceções ocorram. Considere o caso de reenviar um pacote de rede perdido. Talvez o pacote não tenha sido realmente perdido, mas apenas atrasado. Nesse caso, reenviar o pacote fará com que pacotes duplicados cheguem ao destino (*peer*); isso introduz uma nova condição excepcional com a qual o destino precisará lidar. Ou considere o caso de recuperar dados perdidos a partir de uma cópia redundante: e se a cópia redundante também tiver sido perdida? As exceções secundárias que ocorrem durante a recuperação costumam ser mais sutis e complexas do que as exceções primárias. Se uma exceção for tratada abortando a operação em andamento, isso deverá ser reportado ao chamador como uma outra exceção. Para evitar uma cascata interminável de exceções, o desenvolvedor deve, em algum momento, encontrar uma maneira de tratar as exceções sem introduzir ainda mais exceções.

O suporte das linguagens às exceções tende a ser prolixo e desajeitado, o que torna o código de tratamento de exceções difícil de ler. Por exemplo, considere o código a seguir, que lê uma coleção de *tweets* de um arquivo usando o suporte do Java para serialização e desserialização de objetos:

```java
try {
    FileInputStream fileStream =
        new FileInputStream(fileName);
    BufferedInputStream bufferedStream =
        new BufferedInputStream(fileStream);
    ObjectInputStream objectStream =
        new ObjectInputStream(bufferedStream);

    for (int i = 0; i < tweetsPerFile; i++) {
        tweets.add((Tweet) objectStream.readObject());
    }
}
catch (FileNotFoundException e) {
    ...
}
catch (ClassNotFoundException e) {
    ...
}
catch (EOFException e) {
    // Não é um problema: nem todos os arquivos de tweets têm um
    // conjunto completo de tweets.
}
catch (IOException e) {
    ...
}
catch (ClassCastException e) {
    ...
}
```

Apenas o código *boilerplate* básico dos blocos *try-catch* já representa mais linhas de código do que a operação do caso normal, isso sem sequer considerar o código que realmente trata as exceções. É difícil relacionar o código de tratamento de exceções com o código do fluxo normal: por exemplo, não é óbvio onde cada exceção é gerada. Uma abordagem alternativa é dividir o código em vários blocos *try* distintos; no caso extremo, poderia haver um *try* para cada linha de código capaz de gerar uma exceção. Isso deixaria claro onde as exceções ocorrem, mas os próprios blocos *try* quebram o fluxo do código e o tornam mais difícil de ler; além disso, parte do código de tratamento de exceções poderia acabar duplicada em múltiplos blocos *try*.

É difícil garantir que o código de tratamento de exceções realmente funcione. Algumas exceções, como erros de E/S, não podem ser geradas facilmente em um ambiente de testes, portanto, é difícil testar o código que lida com elas. Exceções não ocorrem com muita frequência em sistemas em execução, de modo que o código de tratamento de exceções raramente é executado. *Bugs* podem passar despercebidos por muito tempo, e quando o código de tratamento de exceções finalmente é necessário, há uma boa chance de que ele não funcione (um dos meus ditados favoritos é: "código que não foi executado não funciona").

Um estudo recente descobriu que mais de 90% das falhas catastróficas em sistemas distribuídos de uso intensivo de dados foram causadas por tratamentos incorretos de erros¹. Quando o código de tratamento de exceções falha, é difícil depurar o problema, uma vez que ele ocorre com muita infrequência.

> **Notas do Tradutor (N.T.):**
>
> * **Boilerplate:** Termo mantido, mas refere-se a códigos repetitivos de infraestrutura ou configuração básica necessários em muitas partes do programa.
> * **Unwinding:** Traduzido no contexto como "desfazendo", referindo-se à técnica de *stack unwinding* (reversão da pilha de chamadas e estados) ao encontrar um erro.

## 10.2 Exceções demais

Os programadores agravam os problemas relacionados ao tratamento de exceções definindo exceções desnecessárias. A maioria dos programadores aprende que é importante detectar e relatar erros; eles frequentemente interpretam isso como "quanto mais erros detectados, melhor". Isso leva a um estilo superdefensivo, onde qualquer coisa que pareça minimamente suspeita é rejeitada com uma exceção, o que resulta em uma proliferação de exceções desnecessárias que aumentam a complexidade do sistema.

Eu mesmo cometi esse erro no design da linguagem de *script* Tcl. O Tcl contém um comando `unset` que pode ser usado para remover uma variável. Eu defini o `unset` de forma que ele lance um erro se a variável não existir. Na época, eu achava que devia ser um *bug* se alguém tentasse deletar uma variável que não existisse, então o Tcl deveria relatar isso. No entanto, um dos usos mais comuns do `unset` é limpar estados temporários criados por alguma operação anterior. Muitas vezes é difícil prever exatamente qual estado foi criado, principalmente se a operação foi interrompida no meio do caminho. Assim, a coisa mais simples a se fazer é excluir todas as variáveis que possivelmente tenham sido criadas. A definição do `unset` torna isso inconveniente: os desenvolvedores acabam envolvendo as chamadas ao `unset` em declarações `catch` para capturar e ignorar os erros lançados pelo `unset`. Em retrospecto, a definição do comando `unset` é um dos maiores erros que cometi no design do Tcl.

É tentador usar exceções para evitar lidar com situações difíceis: em vez de descobrir uma maneira limpa de lidar com isso, simplesmente lance uma exceção e empurre o problema para o chamador. Alguns podem argumentar que essa abordagem empodera os chamadores, já que permite que cada um lide com a exceção de uma maneira diferente. No entanto, se você está tendo problemas para descobrir o que fazer em uma situação específica, há uma boa chance de que o chamador também não saiba o que fazer. Gerar uma exceção em uma situação como essa apenas repassa o problema para outra pessoa e aumenta a complexidade do sistema.

As exceções lançadas por uma classe fazem parte de sua interface; classes com muitas exceções possuem interfaces complexas e são mais rasas do que classes com menos exceções. Uma exceção é um elemento particularmente complexo de uma interface. Ela pode se propagar por vários níveis da pilha de execução antes de ser capturada, de modo que afeta não apenas o chamador do método, mas potencialmente também os chamadores de nível superior (e suas interfaces).

Lançar exceções é fácil; tratá-las é difícil. Portanto, a complexidade das exceções vem do código de tratamento de exceções. A melhor maneira de reduzir os danos à complexidade causados pelo tratamento de exceções é reduzir o número de locais onde as exceções precisam ser tratadas. O restante deste capítulo discutirá quatro técnicas para reduzir o número de manipuladores de exceções.

> **Nota do Tradutor (N.T.):** No texto original, o autor utiliza a expressão "*punt the problem*", uma analogia esportiva (do futebol americano) para quando um time chuta a bola para se livrar dela em uma situação desfavorável. No jargão técnico em português, a ideia foi adaptada para "empurrar o problema". O termo "*caller*" foi traduzido como "chamador", mantendo o padrão comum na área de desenvolvimento para o escopo que invoca um método ou função.

## 10.3 Elimine os erros por definição

A melhor maneira de eliminar a complexidade do tratamento de exceções é definir suas APIs de forma que não haja exceções para tratar: elimine os erros por definição. Isso pode parecer um sacrilégio, mas é muito eficaz na prática. Considere o comando `unset` do Tcl discutido acima. Em vez de lançar um erro quando o `unset` é chamado para excluir uma variável desconhecida, ele deveria simplesmente ter retornado sem fazer nada. Eu deveria ter mudado a definição de `unset` ligeiramente: em vez de excluir uma variável, o `unset` deve garantir que uma variável não exista mais. Com a primeira definição, o `unset` não consegue fazer o seu trabalho se a variável não existir, então gerar uma exceção faz sentido. Com a segunda definição, é perfeitamente natural que o `unset` seja invocado com o nome de uma variável que não existe. Nesse caso, seu trabalho já está feito, então ele pode simplesmente retornar. Não há mais um caso de erro a ser reportado.

> **Nota do Tradutor (N.T.):** A expressão original "*define errors out of existence*" foi traduzida como "elimine os erros por definição". No contexto de arquitetura e design de software, isso significa projetar a assinatura e o comportamento de uma API de tal forma que situações que normalmente causariam falhas passem a ser consideradas fluxos normais e válidos, removendo a necessidade de tratamento de exceções por parte de quem consome a interface.

## 10.4 Exemplo: exclusão de arquivos no Windows

A exclusão de arquivos fornece outro exemplo de como os erros podem ser eliminados por definição. O sistema operacional Windows não permite que um arquivo seja excluído se estiver aberto em um processo. Essa é uma fonte contínua de frustração para desenvolvedores e usuários. Para excluir um arquivo que está em uso, o usuário deve vasculhar o sistema para encontrar o processo que mantém o arquivo aberto e, em seguida, encerrar esse processo. Às vezes, os usuários desistem e reiniciam o sistema, apenas para conseguirem excluir um arquivo.

O sistema operacional Unix define a exclusão de arquivos de maneira mais elegante. No Unix, se um arquivo estiver aberto no momento em que é excluído, o Unix não o exclui imediatamente. Em vez disso, ele marca o arquivo para exclusão e, em seguida, a operação de exclusão retorna com sucesso. O nome do arquivo é removido de seu diretório, de modo que nenhum outro processo possa abrir o arquivo antigo e um novo arquivo com o mesmo nome possa ser criado, mas os dados do arquivo existente persistem. Os processos que já têm o arquivo aberto podem continuar a lê-lo e gravá-lo normalmente. Assim que o arquivo for fechado por todos os processos que o estão acessando, seus dados são liberados.

A abordagem do Unix elimina por definição dois tipos diferentes de erros. Primeiro, a operação de exclusão não retorna mais um erro se o arquivo estiver atualmente em uso; a exclusão é bem-sucedida e o arquivo será eventualmente excluído. Segundo, excluir um arquivo que está em uso não cria exceções para os processos que o estão utilizando. Uma abordagem possível para esse problema seria excluir o arquivo imediatamente e marcar todas as instâncias abertas desse arquivo para desativá-las; quaisquer tentativas de outros processos de ler ou gravar no arquivo excluído falhariam. No entanto, essa abordagem criaria novos erros para esses processos precisarem lidar. Em vez disso, o Unix permite que eles continuem acessando o arquivo normalmente; adiar a exclusão do arquivo faz com que os erros deixem de existir.

Pode parecer estranho que o Unix permita que um processo continue a ler e gravar em um arquivo condenado, mas nunca encontrei uma situação em que isso causasse problemas significativos. A definição de exclusão de arquivos do Unix é muito mais simples de se trabalhar, tanto para desenvolvedores quanto para usuários, do que a definição do Windows.

> **Nota do Tradutor (N.T.):**
>
> * As expressões originais "*defined away*" e "*defines errors out of existence*" referem-se a uma prática de design de software em que as regras do sistema são arquitetadas de tal forma que condições que normalmente gerariam falhas deixam de ser consideradas erros. Optou-se por traduzir o conceito como "eliminados por definição" e "faz com que os erros deixem de existir" para manter a clareza no jargão técnico brasileiro.
> * O termo original "*kill that process*" foi adaptado para "encerrar esse processo", mantendo o rigor acadêmico/técnico esperado na literatura de sistemas operacionais, embora no dia a dia da comunidade de TI no Brasil o jargão "matar o processo" também seja amplamente utilizado.

## 10.5 Exemplo: método substring do Java

Como um último exemplo, considere a classe `String` do Java e seu método `substring`. Dados dois índices em uma *string*, o `substring` retorna a *substring* começando no caractere indicado pelo primeiro índice e terminando no caractere imediatamente anterior ao segundo índice. No entanto, se qualquer um dos índices estiver fora dos limites da *string*, então o `substring` lança uma exceção `IndexOutOfBoundsException`. Essa exceção é desnecessária e complica o uso desse método. Frequentemente me vejo em uma situação onde um ou ambos os índices podem estar fora do intervalo da *string*, e eu gostaria de extrair todos os caracteres na *string* que se sobrepõem ao intervalo especificado. Infelizmente, isso exige que eu verifique cada um dos índices e os arredonde para cima, até o zero, ou para baixo, até o final da *string*; uma chamada de método de uma única linha agora se transforma em 5 a 10 linhas de código.

O método `substring` do Java seria mais fácil de usar se realizasse esse ajuste automaticamente, de modo a implementar a seguinte API: "retorna os caracteres da *string* (se houver) com índice maior ou igual a `beginIndex` e menor que `endIndex`." Essa é uma API simples e natural, e ela elimina a exceção `IndexOutOfBoundsException` por definição. O comportamento do método agora é bem definido mesmo se um ou ambos os índices forem negativos, ou se o `beginIndex` for maior que o `endIndex`. Essa abordagem simplifica a API do método enquanto aumenta sua funcionalidade, o que torna o método mais profundo. Muitas outras linguagens adotaram a abordagem livre de erros; por exemplo, o Python retorna um resultado vazio para fatias de listas fora dos limites.

Quando defendo a eliminação de erros por definição, as pessoas às vezes argumentam que o lançamento de erros captura *bugs*; se os erros forem eliminados por definição, isso não resultaria em um software com mais *bugs*? Talvez seja por isso que os desenvolvedores do Java decidiram que o `substring` deveria lançar exceções. A abordagem baseada em erros pode capturar alguns *bugs*, mas também aumenta a complexidade, o que resulta em outros *bugs*. Na abordagem com erros, os desenvolvedores devem escrever código adicional para evitar ou ignorar os erros, e isso aumenta a probabilidade de *bugs*; ou eles podem esquecer de escrever o código adicional, caso em que erros inesperados podem ser lançados em tempo de execução. Por outro lado, eliminar erros por definição simplifica as APIs e reduz a quantidade de código que deve ser escrita.

No geral, a melhor maneira de reduzir *bugs* é tornar o software mais simples.

## 10.6 Mascarar exceções

A segunda técnica para reduzir o número de lugares onde as exceções devem ser tratadas é o *mascaramento de exceções*. Com essa abordagem, uma condição excepcional é detectada e tratada em um nível baixo do sistema, para que os níveis mais altos do software não precisem ter conhecimento da condição. O mascaramento de exceções é particularmente comum em sistemas distribuídos. Por exemplo, em um protocolo de transporte de rede como o TCP, os pacotes podem ser descartados por vários motivos, como corrupção e congestionamento. O TCP mascara a perda de pacotes reenviando os pacotes perdidos dentro de sua própria implementação, de modo que todos os dados acabam passando e os clientes não percebem os pacotes descartados.

Um exemplo mais controverso de mascaramento ocorre no sistema de arquivos de rede NFS. Se um servidor de arquivos NFS travar ou deixar de responder por qualquer motivo, os clientes reenviam suas solicitações ao servidor repetidas vezes até que o problema seja finalmente resolvido. O código de baixo nível do sistema de arquivos no cliente não relata nenhuma exceção à aplicação solicitante. A operação em andamento (e, consequentemente, a aplicação) simplesmente trava até que a operação possa ser concluída com êxito. Se o travamento durar mais do que um curto período, o cliente NFS imprime mensagens no console do usuário no formato "NFS server xyzzy not responding still trying".

Os usuários do NFS costumam reclamar do fato de que suas aplicações travam enquanto aguardam que um servidor NFS retome a operação normal. Muitas pessoas sugeriram que o NFS deveria abortar as operações com uma exceção em vez de travar. No entanto, relatar exceções tornaria as coisas piores, e não melhores. Não há muito que uma aplicação possa fazer se perder o acesso aos seus arquivos. Uma possibilidade seria a aplicação tentar a operação de arquivo novamente, mas isso ainda travaria a aplicação, e é mais fácil realizar a nova tentativa em um único lugar na camada do NFS, em vez de fazer isso em cada chamada de sistema de arquivos de cada aplicação (um compilador não deveria ter que se preocupar com isso!). A outra alternativa é que as aplicações abortem e retornem erros para seus chamadores. É improvável que os chamadores soubessem o que fazer também, então eles abortariam da mesma forma, resultando em um colapso do ambiente de trabalho do usuário. Os usuários continuariam sem conseguir realizar nenhum trabalho enquanto o servidor de arquivos estivesse fora do ar, e teriam que reiniciar todas as suas aplicações assim que o servidor de arquivos voltasse a funcionar.

Assim, a melhor alternativa é que o NFS mascare os erros e trave as aplicações. Com essa abordagem, as aplicações não precisam de nenhum código para lidar com problemas no servidor e podem ser retomadas perfeitamente assim que o servidor voltar à vida. Se os usuários se cansarem de esperar, eles sempre podem abortar as aplicações manualmente.

O mascaramento de exceções não funciona em todas as situações, mas é uma ferramenta poderosa nas situações em que se aplica. Ele resulta em classes mais profundas, já que reduz a interface da classe (menos exceções para os usuários precisarem conhecer) e adiciona funcionalidade na forma do código que mascara a exceção. O mascaramento de exceções é um exemplo de empurrar a complexidade para baixo.

> **Nota do Tradutor (N.T.):**
>
> * ***Hang / Hanging:*** Traduzido como "travar" / "travamento", termo amplamente utilizado na computação em PT-BR para descrever um processo que congela aguardando resposta.
> * ***Deeper classes:*** Traduzido literalmente como "classes mais profundas". É um conceito popularizado pelo autor John Ousterhout no livro *A Philosophy of Software Design*, referindo-se a classes de software que possuem interfaces simples, mas encapsulam grande complexidade interna.
> * ***Pulling complexity downward:*** Traduzido como "empurrar a complexidade para baixo" (lidar com os problemas nas camadas mais baixas do sistema, livrando as camadas superiores ou usuários dessa carga).

## 10.7 Agregação de exceções

A terceira técnica para reduzir a complexidade relacionada a exceções é a *agregação de exceções*. A ideia por trás da agregação de exceções é lidar com muitas exceções através de um único trecho de código; em vez de escrever tratadores distintos para inúmeras exceções individuais, lida-se com todas elas em um único lugar com um único tratador.

Considere como lidar com parâmetros ausentes em um servidor Web. Um servidor Web implementa uma coleção de URLs. Quando o servidor recebe uma URL de entrada, ele a despacha para um método de serviço específico daquela URL para processá-la e gerar uma resposta. A URL contém vários parâmetros que são usados para gerar a resposta. Cada método de serviço chamará um método de nível mais baixo (vamos chamá-lo de `getParameter`) para extrair os parâmetros de que precisa da URL. Se a URL não contiver o parâmetro desejado, `getParameter` lança uma exceção.

Quando os alunos de uma turma de design de software implementaram esse tipo de servidor, muitos deles envolveram cada chamada distinta ao `getParameter` em um tratador de exceção separado para capturar as exceções `NoSuchParameter`, como ilustrado na Figura 10.1. Isso resultou em um grande número de tratadores, todos fazendo essencialmente a mesma coisa (gerar uma resposta de erro).

```java
Dispatcher:
...
if (...) {
    handleUrl1(...);
} else if (...) {
    handleUrl2(...);
} else if (...) {
    handleUrl3(...);
} else if (...)
    ...
}
...
```

```java
handleUrl1:
...
try {
    ... getParameter("photo_id")
    ...
} catch (NoSuchParameter e) {
    ...
}
...
try {
    ... getParameter("message")
    ...
} catch (NoSuchParameter e) {
    ...
}
...
```

```java
handleUrl2:
...
try {
    ... getParameter("user_id")
    ...
} catch (NoSuchParameter e) {
    ...
}
...
```

```java
handleUrl3:
...
try {
    ... getParameter("login")
    ...
} catch (NoSuchParameter e) {
    ...
}
...
try {
    ... getParameter("password")
    ...
} catch (NoSuchParameter e) {
    ...
}
...
```

**Figura 10.1:** O código na parte superior despacha para um dentre vários métodos em um servidor Web, cada um encarregado de lidar com uma URL específica. Cada um desses métodos (na parte inferior) utiliza parâmetros da requisição HTTP de entrada. Nesta figura, há um tratador de exceção separado para cada chamada ao `getParameter`; o que resulta em código duplicado.

Uma abordagem melhor é agregar as exceções. Em vez de capturar as exceções nos métodos de serviço individuais, deixe-as se propagarem até o método de despacho de nível superior do servidor Web, como na Figura 10.2. Um único tratador neste método consegue capturar todas as exceções e gerar uma resposta de erro apropriada para os parâmetros ausentes.

A abordagem de agregação pode ser levada ainda mais longe no exemplo da Web. Existem muitos outros erros, além da ausência de parâmetros, que podem ocorrer durante o processamento de uma página Web; por exemplo, um parâmetro pode não ter a sintaxe correta (o método de serviço esperava um número inteiro, mas o valor recebido foi "xyz"), ou o usuário pode não ter permissão para a operação solicitada. Em cada caso, o erro deve resultar em uma resposta de erro; os erros diferem apenas na mensagem a ser incluída na resposta ("parâmetro 'quantidade' não presente na URL" ou "valor inválido 'xyz' para o parâmetro 'quantidade'; deve ser um número inteiro positivo"). Dessa forma, todas as condições que resultam em uma resposta de erro podem ser tratadas por um único tratador de exceções de nível superior. A mensagem de erro pode ser gerada no momento em que a exceção é lançada e incluída como uma variável no registro da exceção; por exemplo, `getParameter` gerará a mensagem "parâmetro 'quantidade' não presente na URL". O tratador de nível superior extrai a mensagem da exceção e a incorpora na resposta de erro.

```java
Dispatcher:
...
try {
    if (...) {
        handleUrl1(...);
    } else if (...) {
        handleUrl2(...);
    } else if (...) {
        handleUrl3(...);
    } else if (...)
        ...
    }
} catch (NoSuchParameter e) {
    send error response;
}
...
```

```java
handleUrl1:
... getParameter("photo_id")
... getParameter("message")
```

```java
handleUrl2:
... getParameter("user_id")
```

```java
handleUrl3:
... getParameter("login")
... getParameter("password")
```

**Figura 10.2:** Este código é funcionalmente equivalente ao da Figura 10.1, mas o tratamento de exceções foi agregado: um único tratador de exceções no despachante (*dispatcher*) captura todas as exceções `NoSuchParameter` vindas de todos os métodos específicos de URL.

A agregação descrita no parágrafo anterior possui boas propriedades do ponto de vista de encapsulamento e ocultação de informações. O tratador de exceções de nível superior encapsula o conhecimento sobre como gerar respostas de erro, mas não sabe nada sobre os erros específicos em si; ele apenas utiliza a mensagem de erro fornecida na exceção. O método `getParameter` encapsula o conhecimento sobre como extrair um parâmetro de uma URL, e também sabe como descrever os erros de extração de forma legível para humanos. Essas duas informações estão intimamente relacionadas, portanto, faz sentido que elas permaneçam no mesmo lugar. No entanto, o `getParameter` não sabe nada sobre a sintaxe de uma resposta de erro HTTP. À medida que novas funcionalidades são adicionadas ao servidor Web, novos métodos, similares ao `getParameter`, podem ser criados contendo seus próprios erros. Se os novos métodos lançarem exceções da mesma maneira que o `getParameter` (gerando exceções que herdam da mesma superclasse e incluindo uma mensagem de erro em cada exceção), eles poderão se integrar ao sistema existente sem nenhuma outra alteração: o tratador de nível superior gerará automaticamente as respostas de erro para eles.

Este exemplo ilustra um padrão de projeto (*design pattern*) de grande utilidade geral para o tratamento de exceções. Se um sistema processa uma série de requisições, é útil definir uma exceção que aborte a requisição atual, limpe o estado do sistema e continue com a próxima requisição. A exceção é capturada em um único lugar, próximo ao topo do *loop* de tratamento de requisições do sistema. Essa exceção pode ser lançada em qualquer ponto do processamento de uma requisição com o intuito de abortá-la; diferentes subclasses da exceção podem ser definidas para diferentes condições. Exceções deste tipo devem ser claramente diferenciadas das exceções que são fatais para todo o sistema.

A agregação de exceções funciona melhor se a exceção se propagar por vários níveis na pilha (*stack*) antes de ser tratada; isso permite que mais exceções vindas de mais métodos sejam tratadas no mesmo local. Isso é exatamente o oposto do mascaramento de exceções (*exception masking*): o mascaramento costuma funcionar melhor quando uma exceção é tratada em um método de baixo nível. No mascaramento, o método de baixo nível normalmente é um método de biblioteca utilizado por muitos outros métodos, de forma que permitir a propagação da exceção aumentaria a quantidade de lugares onde ela precisaria ser tratada. Mascaramento e agregação são semelhantes no sentido de que ambas as abordagens posicionam um tratador de exceções onde ele consegue capturar o maior número delas, eliminando assim diversos tratadores que, caso contrário, precisariam ser criados.

Outro exemplo de agregação de exceções ocorre no sistema de armazenamento RAMCloud em seu processo de recuperação de falhas (*crash recovery*). Um sistema RAMCloud é composto por uma coleção de servidores de armazenamento que mantêm múltiplas cópias de cada objeto, permitindo que o sistema se recupere de uma variedade de falhas. Por exemplo, se um servidor falhar de forma crítica (*crash*) e perder todos os seus dados, o RAMCloud reconstrói os dados perdidos usando as cópias armazenadas em outros servidores. Os erros também podem acontecer em uma escala menor; por exemplo, um servidor pode descobrir que um objeto individual está corrompido.

O RAMCloud não possui mecanismos de recuperação isolados para cada tipo diferente de erro. Em vez disso, o RAMCloud "promove" muitos erros menores a erros maiores. O sistema poderia, em tese, lidar com um objeto corrompido restaurando unicamente aquele objeto a partir de uma cópia de segurança. No entanto, ele não faz isso. Em vez disso, ao descobrir um objeto corrompido, ele força a falha (*crash*) do servidor que contém o objeto. O RAMCloud adota essa abordagem porque a recuperação de falhas críticas é bastante complexa, e esse método minimizou a quantidade de diferentes mecanismos de recuperação que precisariam ser desenvolvidos. A criação de um mecanismo de recuperação para servidores paralisados era inevitável, então o RAMCloud reaproveita esse mesmo mecanismo para os demais tipos de recuperação. Isso reduziu o volume de código a ser escrito e também fez com que a recuperação de falhas do servidor fosse invocada com mais frequência. Como resultado, tornou-se muito mais provável que eventuais falhas (*bugs*) no próprio processo de recuperação fossem descobertas e corrigidas.

Uma desvantagem de promover um objeto corrompido a uma falha de servidor completa é que isso eleva consideravelmente o custo da recuperação. Esse não é um problema no RAMCloud, já que a corrupção de objetos é algo bastante raro. Contudo, a promoção de erros pode não fazer sentido para falhas que ocorrem com muita frequência. Como exemplo, seria inviável travar um servidor inteiro toda vez que um de seus pacotes de rede fosse perdido.

Uma maneira de enxergar a agregação de exceções é que ela substitui vários mecanismos de propósito específico, cada um desenhado para uma situação particular, por um único mecanismo de uso geral capaz de lidar com múltiplas situações. Isso fornece mais uma ilustração clara dos benefícios dos mecanismos de uso geral.

> **Notas do Tradutor (N.T.):**
>
> * **Exception Masking (Mascaramento de Exceções):** Refere-se à prática de capturar uma exceção em um nível baixo de código e "escondê-la" (lidando com o erro sem lançá-lo para os níveis superiores). Mantivemos uma tradução direta e amplamente usada no mercado de desenvolvimento do Brasil.
> * **Crash / Crash Recovery:** No dia a dia de TI no Brasil, os termos em inglês costumam ser utilizados ("o servidor deu crash"). A tradução adotada foi "falha crítica", "travar" e "recuperação de falhas" para manter a naturalidade acadêmica e técnica.

## 10.8 Simplesmente travar?

A quarta técnica para reduzir a complexidade relacionada ao tratamento de exceções é travar a aplicação. Na maioria das aplicações, haverá certos erros que não vale a pena tentar tratar. Normalmente, esses erros são difíceis ou impossíveis de lidar e não ocorrem com muita frequência. A atitude mais simples a se tomar em resposta a esses erros é imprimir informações de diagnóstico e, em seguida, abortar a aplicação.

Um exemplo são os erros de "falta de memória" que ocorrem durante a alocação de armazenamento. Considere a função `malloc` em C, que retorna `NULL` se não conseguir alocar o bloco de memória desejado. Este é um comportamento infeliz, pois pressupõe que absolutamente todo chamador do `malloc` verificará o valor de retorno e tomará as medidas apropriadas caso não haja memória. As aplicações contêm inúmeras chamadas ao `malloc`, então verificar o resultado após cada chamada adicionaria uma complexidade significativa. Se um programador esquecer de fazer a verificação (o que é bastante provável), a aplicação irá desreferenciar um ponteiro nulo se a memória acabar, resultando em um travamento que camufla o problema real.

Além disso, não há muito que uma aplicação possa fazer quando descobre que a memória está esgotada. Em princípio, a aplicação poderia procurar por memória desnecessária para liberar, mas se a aplicação tivesse memória desnecessária, ela já poderia tê-la liberado, o que teria evitado o erro de falta de memória desde o início. Os sistemas atuais têm tanta memória que ela quase nunca se esgota; se isso acontecer, geralmente indica um *bug* na aplicação. Portanto, raramente faz sentido tentar tratar erros de falta de memória; isso cria muita complexidade para pouquíssimo benefício.

Uma abordagem melhor é definir um novo método `ckalloc`, que chama o `malloc`, verifica o resultado e aborta a aplicação com uma mensagem de erro se a memória estiver esgotada. A aplicação nunca invoca o `malloc` diretamente; ela sempre invoca o `ckalloc`.

Em linguagens mais recentes, como C++ e Java, o operador `new` lança uma exceção se a memória estiver esgotada. Não faz muito sentido capturar essa exceção, já que há uma boa chance de que o tratador de exceções também tente alocar memória, o que também falhará. A memória alocada dinamicamente é um elemento tão fundamental de qualquer aplicação moderna que não faz sentido a aplicação continuar rodando se a memória estiver esgotada; é melhor travar assim que o erro for detectado.

Existem muitos outros exemplos de erros em que travar a aplicação faz sentido. Para a maioria dos programas, se um erro de E/S ocorrer durante a leitura ou gravação de um arquivo aberto (como um erro físico no disco rígido), ou se um *socket* de rede não puder ser aberto, não há muito que a aplicação possa fazer para se recuperar, então abortar com uma mensagem de erro clara é uma abordagem sensata. Esses erros são raros, portanto, é improvável que afetem a usabilidade geral da aplicação. Abortar com uma mensagem de erro também é apropriado se uma aplicação encontrar um erro interno, como uma estrutura de dados inconsistente. Condições como essa provavelmente indicam *bugs* no programa.

Se é ou não aceitável travar diante de um erro específico, isso depende da aplicação. Para um sistema de armazenamento replicado, não é apropriado abortar devido a um erro de E/S. Em vez disso, o sistema deve usar dados replicados para recuperar qualquer informação que tenha sido perdida. Os mecanismos de recuperação adicionarão uma complexidade considerável ao programa, mas recuperar dados perdidos é uma parte essencial do valor que o sistema fornece aos seus usuários.

## 10.9 Indo longe demais

Eliminar exceções por definição, ou mascará-las dentro de um módulo, só faz sentido se a informação da exceção não for necessária fora do módulo. Isso se mostrou verdadeiro para os exemplos deste capítulo, como o comando `unset` do Tcl e o método `substring` do Java; nas raras situações em que quem faz a chamada se importa com os casos especiais detectados pelas exceções, existem outras maneiras de obter essa informação.

No entanto, é possível levar essa ideia longe demais. Em um módulo de comunicação de rede, uma equipe de estudantes mascarou todas as exceções de rede: se ocorresse um erro de rede, o módulo o capturava, descartava e continuava como se não houvesse problema algum. Isso significava que as aplicações que usavam o módulo não tinham como descobrir se mensagens haviam sido perdidas ou se um servidor par havia falhado; sem essas informações, era impossível construir aplicações robustas. Neste caso, é essencial que o módulo exponha as exceções, mesmo que elas adicionem complexidade à interface do módulo.

Com exceções, assim como em muitas outras áreas do design de software, você deve determinar o que é e o que não é importante. As coisas que não são importantes devem ser ocultadas, e quanto mais delas, melhor. Mas quando algo é importante, deve ser exposto (o Capítulo 21 abordará este tópico em mais detalhes).

## 10.10 Conclusão

Casos especiais de qualquer tipo tornam o código mais difícil de entender e aumentam a probabilidade de *bugs*. Este capítulo focou nas exceções, que são uma das fontes mais significativas de código de casos especiais, e discutiu como reduzir o número de lugares onde as exceções precisam ser tratadas. A melhor maneira de fazer isso é redefinindo a semântica para eliminar as condições de erro. Para exceções que não podem ser eliminadas na sua definição, você deve procurar oportunidades para mascará-las em baixo nível, de modo que seu impacto seja limitado, ou agregar vários manipuladores de casos especiais em um único manipulador mais genérico. Juntas, essas técnicas podem ter um impacto significativo na complexidade geral do sistema.

---

¹ Ding Yuan et. al., "Simple Testing Can Prevent Most Critical Failures: An Analysis of Production Failures in Distributed Data-Intensive Systems," 2014 USENIX Conference on Operating System Design and Implementation.
