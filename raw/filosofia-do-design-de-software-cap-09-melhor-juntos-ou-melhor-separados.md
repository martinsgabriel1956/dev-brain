# Capítulo 9 — Melhor Juntos ou Melhor Separados?

Uma das questões mais fundamentais no design de software é a seguinte: dadas duas partes de funcionalidade, elas devem ser implementadas juntas no mesmo lugar ou suas implementações devem ser separadas? Essa pergunta se aplica a todos os níveis de um sistema, como funções, métodos, classes e serviços. Por exemplo, o *buffering* deveria ser incluído na classe que fornece E/S de arquivos orientada a *stream*, ou deveria estar em uma classe separada? O *parsing* de uma requisição HTTP deveria ser implementado inteiramente em um único método, ou deveria ser dividido entre múltiplos métodos (ou até mesmo múltiplas classes)? Este capítulo discute os fatores a serem considerados ao tomar essas decisões. Alguns desses fatores já foram discutidos em capítulos anteriores, mas serão revisitados aqui para maior completude.

Ao decidir se devemos combinar ou separar, o objetivo é reduzir a complexidade do sistema como um todo e melhorar sua modularidade. Pode parecer que a melhor maneira de atingir esse objetivo seja dividir o sistema em um grande número de pequenos componentes: quanto menores os componentes, mais simples cada componente individual tende a ser. No entanto, o ato de subdividir cria uma complexidade adicional que não estava presente antes da subdivisão:

* Parte da complexidade vem apenas da quantidade de componentes: quanto mais componentes, mais difícil é acompanhar todos eles e mais difícil é encontrar um componente desejado dentro da grande coleção. A subdivisão geralmente resulta em mais interfaces, e cada nova interface adiciona complexidade.
* A subdivisão pode resultar em código adicional para gerenciar os componentes. Por exemplo, um trecho de código que usava um único objeto antes da subdivisão pode agora ter que gerenciar múltiplos objetos.
* A subdivisão cria separação: os componentes subdivididos ficarão mais distantes uns dos outros do que estavam antes da separação. Por exemplo, métodos que estavam juntos em uma única classe antes da subdivisão podem estar em classes diferentes depois, e possivelmente em arquivos diferentes. A separação torna mais difícil para os desenvolvedores verem os componentes ao mesmo tempo, ou até mesmo estarem cientes de sua existência. Se os componentes forem verdadeiramente independentes, a separação é boa: ela permite que o desenvolvedor se concentre em um único componente por vez, sem se distrair com os outros. Por outro lado, se houver dependências entre os componentes, a separação é ruim: os desenvolvedores acabarão alternando o tempo todo entre os componentes. Pior ainda, eles podem não estar cientes das dependências, o que pode levar a *bugs*.
* A subdivisão pode resultar em duplicação: o código que estava presente em uma única instância antes da subdivisão pode precisar estar presente em cada um dos componentes subdivididos.

Reunir trechos de código é mais benéfico se eles estiverem intimamente relacionados. Se os trechos não tiverem relação, provavelmente é melhor mantê-los separados. Aqui estão alguns indícios de que dois trechos de código estão relacionados:

* Eles compartilham informações; por exemplo, ambos os trechos de código podem depender da sintaxe de um tipo específico de documento.
* Eles são usados juntos: qualquer pessoa que use um dos trechos de código provavelmente usará o outro também. Essa forma de relacionamento só é convincente se for bidirecional. Como contraexemplo, um cache de blocos de disco quase sempre envolverá uma *hash table* (tabela de espalhamento), mas *hash tables* podem ser usadas em muitas situações que não envolvem caches de blocos; portanto, esses módulos devem ser separados.
* Eles se sobrepõem conceitualmente, no sentido de que existe uma categoria simples de nível mais alto que inclui ambos os trechos de código. Por exemplo, a busca por uma *substring* e a conversão de maiúsculas/minúsculas se enquadram na categoria de manipulação de *strings*; o controle de fluxo e a entrega confiável se enquadram na categoria de comunicação de rede.
* É difícil entender um dos trechos de código sem olhar para o outro.

O restante deste capítulo utiliza regras mais específicas, bem como exemplos, para mostrar quando faz sentido reunir trechos de código e quando faz sentido separá-los.

## 9.1 Reúna o código se a informação for compartilhada

A Seção 5.4 introduziu esse princípio no contexto de um projeto de implementação de um servidor HTTP. Em sua primeira implementação, o projeto utilizou dois métodos distintos em classes diferentes para ler e analisar as requisições HTTP. O primeiro método lia o texto de uma requisição de entrada a partir de um *socket* de rede e o colocava em um objeto *string*. O segundo método analisava a *string* para extrair os diversos componentes da requisição. Com essa decomposição, ambos os métodos acabavam tendo um conhecimento considerável sobre o formato das requisições HTTP: o primeiro método tentava apenas ler a requisição, não analisá-la, mas não conseguia identificar o fim da requisição sem fazer a maior parte do trabalho de análise (por exemplo, ele precisava analisar as linhas de cabeçalho para identificar o cabeçalho que continha o tamanho total da requisição). Por causa dessa informação compartilhada, é melhor tanto ler quanto analisar a requisição no mesmo lugar; quando as duas classes foram combinadas em uma só, o código ficou mais curto e mais simples.

> **Nota do Tradutor (N.T.):** O verbo original "parse" e o substantivo "parsing" foram traduzidos como "analisar" e "análise" para manter a norma culta formal do português. No entanto, no dia a dia da comunidade brasileira de desenvolvimento de software, é extremamente comum o uso dos termos adaptados "fazer o *parse*" ou "fazer o *parsing*".

## 9.2 Agrupe se isso simplificar a interface

Quando dois ou mais módulos são combinados em um único módulo, pode ser possível definir uma interface para o novo módulo que seja mais simples ou mais fácil de usar do que as interfaces originais. Isso geralmente acontece quando cada um dos módulos originais implementa parte da solução de um problema. No exemplo do servidor HTTP da seção anterior, os métodos originais exigiam uma interface para retornar a *string* da requisição HTTP do primeiro método e passá-la para o segundo. Quando os métodos foram combinados, essas interfaces foram eliminadas.

Além disso, quando a funcionalidade de duas ou mais classes é combinada, pode ser possível executar algumas funções automaticamente, de modo que a maioria dos usuários não precise ter conhecimento delas. A biblioteca de I/O do Java ilustra essa oportunidade. Se as classes `FileInputStream` e `BufferedInputStream` fossem combinadas e o armazenamento em *buffer* fosse fornecido por padrão, a grande maioria dos usuários sequer precisaria saber da existência do *buffer*. Uma classe `FileInputStream` combinada poderia fornecer métodos para desabilitar ou substituir o mecanismo de *buffer* padrão, mas a maioria dos usuários não precisaria aprender sobre eles.

## 9.3 Reunir para eliminar a duplicação

Se você encontrar o mesmo padrão de código se repetindo várias vezes, veja se é possível reorganizar o código para eliminar a repetição. Uma abordagem é extrair o código repetido para um método separado e substituir os trechos de código repetidos por chamadas para esse método. Essa abordagem é mais eficaz se o trecho de código repetido for longo e o método substituto tiver uma assinatura simples. Se o trecho tiver apenas uma ou duas linhas, pode não haver muito benefício em substituí-lo por uma chamada de método. Se o trecho interagir de maneira complexa com o seu ambiente (como, por exemplo, acessando diversas variáveis locais), então o método substituto pode exigir uma assinatura complexa (como muitos argumentos passados por referência), o que reduziria o seu valor.

Outra maneira de eliminar a duplicação é refatorar o código para que o trecho em questão precise ser executado em apenas um lugar. Suponha que você esteja escrevendo um método que precisa retornar erros em vários pontos diferentes, e as mesmas ações de limpeza precisem ser executadas em cada um desses pontos antes do retorno (veja a Figura 9.1 para um exemplo). Se a linguagem de programação suportar `goto`, você pode mover o código de limpeza para o final do método e, em seguida, usar o `goto` para pular para esse trecho em cada um dos pontos onde um retorno de erro for necessário, como na Figura 9.2. Instruções `goto` geralmente são consideradas uma má ideia e podem resultar em um código indecifrável se usadas de forma indiscriminada, mas são úteis em situações como esta, onde são utilizadas para escapar de códigos aninhados.

## 9.4 Separe o código de uso geral do código de uso específico

Se um módulo contém um mecanismo que pode ser usado para diversos propósitos diferentes, então ele deve fornecer apenas esse mecanismo de uso geral. Ele não deve incluir código que especialize o mecanismo para um uso em particular, nem deve conter outros mecanismos de uso geral. O código de uso específico associado a um mecanismo de uso geral normalmente deve ir para um módulo diferente (tipicamente um associado a esse propósito em particular). A discussão sobre o editor de interface gráfica (GUI) no Capítulo 6 ilustrou esse princípio: o melhor design foi aquele em que a classe de texto forneceu operações de texto de uso geral, enquanto as operações específicas da interface do usuário (como excluir a seleção) foram implementadas no módulo de interface do usuário. Essa abordagem eliminou o vazamento de informações e as interfaces adicionais que estavam presentes em um design anterior, onde as operações especializadas de interface do usuário eram implementadas na classe de texto.

> **🚩 Sinal de Alerta: Repetição 🚩**
>
> Se o mesmo trecho de código (ou um código quase idêntico) aparece repetidas vezes, isso é um sinal de alerta de que você não encontrou as abstrações corretas.

```cpp
switch (common->opcode) {
    case DATA: {
        DataHeader* header = received->getStart<DataHeader>();
        if (header == NULL) {
            LOG(WARNING, "%s packet from %s too short (%u bytes)",
                    opcodeSymbol(common->opcode),
                    received->sender->toString(),
                    received->len);
            return;
        }
        ...
    case GRANT: {
        GrantHeader* header = received->getStart<GrantHeader>();
        if (header == NULL) {
            LOG(WARNING, "%s packet from %s too short (%u bytes)",
                    opcodeSymbol(common->opcode),
                    received->sender->toString(),
                    received->len);
            return;
        }
        ...
    case RESEND: {
        ResendHeader* header = received->getStart<ResendHeader>();
        if (header == NULL) {
            LOG(WARNING, "%s packet from %s too short (%u bytes)",
                    opcodeSymbol(common->opcode),
                    received->sender->toString(),
                    received->len);
            return;
        }
        ...
}
```

**Figura 9.1:** Este código processa pacotes de rede recebidos de diferentes tipos; para cada tipo, se o pacote for muito curto para aquele tipo, uma mensagem é registrada (*logged*). Nesta versão do código, a instrução `LOG` é duplicada para vários tipos diferentes de pacotes.

```cpp
switch (common->opcode) {
    case DATA: {
        DataHeader* header = received->getStart<DataHeader>();
        if (header == NULL)
            goto packetTooShort;
        ...
    case GRANT: {
        GrantHeader* header = received->getStart<GrantHeader>();
        if (header == NULL)
            goto packetTooShort;
        ...
    case RESEND: {
        ResendHeader* header = received->getStart<ResendHeader>();
        if (header == NULL)
            goto packetTooShort;
        ...
}
...
packetTooShort:
LOG(WARNING, "%s packet from %s too short (%u bytes)",
        opcodeSymbol(common->opcode),
        received->sender->toString(),
        received->len);
return;
```

**Figura 9.2:** Uma reorganização do código da Figura 9.1 para que haja apenas uma cópia da instrução `LOG`.

## 9.5 Exemplo: cursor de inserção e seleção

As próximas seções exploram dois exemplos que ilustram os princípios discutidos acima. No primeiro exemplo, a melhor abordagem é separar os trechos de código relevantes; no segundo exemplo, é melhor juntá-los.

O primeiro exemplo consiste no cursor de inserção e na seleção no projeto do editor de GUI do Capítulo 6. O editor exibe uma linha vertical piscante indicando onde o texto digitado pelo usuário aparecerá no documento. Ele também exibe um intervalo de caracteres destacado chamado de *seleção*, que é usado para copiar ou excluir texto. O cursor de inserção está sempre visível, mas há momentos em que nenhum texto é selecionado. Se a seleção existir, o cursor de inserção estará sempre posicionado em uma de suas extremidades.

A seleção e o cursor de inserção estão relacionados de algumas maneiras. Por exemplo, o cursor está sempre posicionado em uma das extremidades da seleção, e o cursor e a seleção tendem a ser manipulados juntos: clicar e arrastar o mouse define ambos, e a inserção de texto primeiro exclui o texto selecionado, se houver, e depois insere o novo texto na posição do cursor. Assim, pode parecer lógico usar um único objeto para gerenciar tanto a seleção quanto o cursor, e uma equipe de projeto adotou essa abordagem. O objeto armazenava duas posições no arquivo, juntamente com booleanos indicando qual extremidade era o cursor e se a seleção existia.

No entanto, o objeto combinado era pouco prático. Ele não trazia nenhum benefício para o código de nível mais alto, já que o código de nível mais alto ainda precisava estar ciente da seleção e do cursor como entidades distintas, e os manipulava separadamente (durante a inserção de texto, ele primeiro invocava um método no objeto combinado para excluir o texto selecionado; depois invocava outro método para recuperar a posição do cursor a fim de inserir o novo texto). Na verdade, o objeto combinado era mais complexo de implementar do que objetos separados. Ele evitava armazenar a posição do cursor como uma entidade separada, mas, em vez disso, precisava armazenar um booleano indicando qual extremidade da seleção era o cursor. Para recuperar a posição do cursor, o objeto combinado precisava primeiro testar o booleano e então escolher a extremidade apropriada da seleção.

Neste caso, a seleção e o cursor não estavam intimamente relacionados o suficiente para serem combinados. Quando o código foi revisado para separar a seleção e o cursor, tanto o uso quanto a implementação se tornaram mais simples. Objetos separados forneceram uma interface mais simples do que um objeto combinado do qual as informações de seleção e cursor precisavam ser extraídas. A implementação do cursor também ficou mais simples porque a posição do cursor passou a ser representada diretamente, em vez de indiretamente por meio de uma seleção e um booleano. De fato, na versão revisada, não foram usadas classes especiais nem para a seleção nem para o cursor. Em vez disso, uma nova classe `Position` foi introduzida para representar um local no arquivo (um número de linha e um caractere dentro da linha). A seleção foi representada por dois `Positions` e o cursor por um. `Positions` também encontraram outros usos no projeto. Este exemplo também demonstra os benefícios de uma interface de nível mais baixo, porém de uso mais geral, que foram discutidos no Capítulo 6.

> 🚩 **Sinal de Alerta: Mistura de Específico com Geral** 🚩
>
> Este sinal de alerta ocorre quando um mecanismo de uso geral também contém um código especializado para um uso particular desse mecanismo. Isso torna o mecanismo mais complicado e cria vazamento de informações entre o mecanismo e o caso de uso específico: modificações futuras no caso de uso provavelmente exigirão mudanças também no mecanismo subjacente.

---

**Nota do Tradutor (N.T.):**

* **GUI (Graphical User Interface):** A sigla foi mantida por ser o padrão amplamente adotado e reconhecido na área de desenvolvimento de software no Brasil (Interface Gráfica do Usuário).
* **Red Flag:** Traduzido como "Sinal de Alerta" para se adequar ao jargão de engenharia de software no Brasil, indicando um possível problema de design ou arquitetura de código (semelhante ao conceito de *code smell*).
* **Awkward:** Traduzido contextualmente como "pouco prático" em vez de sua tradução literal ("desajeitado"), pois descreve melhor um design de código ineficiente.

## 9.6 Exemplo: classe separada para registro de logs

O segundo exemplo envolvia o registro de erros em um projeto estudantil. Uma classe continha várias sequências de código como a seguinte:

```java
try {
    rpcConn = connectionPool.getConnection(dest);
} catch (IOException e) {
    NetworkErrorLogger.logRpcOpenError(req, dest, e);
    return null;
}
```

Em vez de registrar o erro no ponto onde ele foi detectado, um método separado em uma classe especial de registro de erros era invocado. A classe de registro de erros foi definida no final do mesmo arquivo-fonte:

```java
private static class NetworkErrorLogger {
    /**
     * Exibe informações relevantes sobre um erro que ocorre ao tentar
     * abrir uma conexão para enviar uma RPC.
     *
     * @param req
     *   A requisição RPC que teria sido enviada através
     *   da conexão
     * @param dest
     *   O destino da RPC
     * @param e
     *   O erro capturado
     */
    public static void logRpcOpenError(RpcRequest req,
            AddrPortTuple dest, Exception e) {
        logger.log(Level.WARNING, "Cannot send message: " + req +
            ". \n" + "Unable to find or open connection to " +
            dest + ":" + e);
    }
    ...
}
```

A classe `NetworkErrorLogger` continha vários métodos, como `logRpcSendError` e `logRpcReceiveError`, cada um deles registrando um tipo diferente de erro.

Essa separação adicionou complexidade sem nenhum benefício. Os métodos de *logging* eram rasos (*shallow*): a maioria consistia em uma única linha de código, mas exigiam uma quantidade considerável de documentação. Cada método era invocado em apenas um único lugar. Os métodos de *logging* eram altamente dependentes de suas invocações: alguém lendo a invocação muito provavelmente alternaria para o método de *logging* para ter certeza de que a informação correta estava sendo registrada; da mesma forma, alguém lendo o método de *logging* provavelmente alternaria para o local de invocação para entender o propósito do método.

Neste exemplo, seria melhor eliminar os métodos de *logging* e colocar as instruções de *logging* diretamente nos locais onde os erros foram detectados. Isso tornaria o código mais fácil de ler e eliminaria as interfaces necessárias para os métodos de *logging*.

---

**Nota do Tradutor (N.T.):**

* **Logging:** O termo "logging" (e suas variações como *log*) foi mantido ou levemente adaptado, pois é amplamente consagrado no vocabulário técnico de desenvolvimento de software no Brasil.
* **Shallow:** A tradução literal "rasos" foi utilizada acompanhada do termo original, pois faz referência direta ao conceito de "*shallow methods/classes*" (métodos/classes rasos), muito discutido na literatura de arquitetura de software (especialmente na obra *A Philosophy of Software Design*, de onde este trecho parece ter sido extraído) para descrever componentes que possuem uma interface complexa, mas fazem muito pouco internamente.

## 9.7 Dividindo e unindo métodos

A questão de quando subdividir se aplica não apenas a classes, mas também a métodos: há momentos em que é melhor dividir um método existente em vários métodos menores? Ou dois métodos menores deveriam ser combinados em um só maior? Métodos longos tendem a ser mais difíceis de entender do que os mais curtos, então muitas pessoas argumentam que o tamanho por si só é uma boa justificativa para quebrar um método. Muitas vezes, alunos em salas de aula recebem critérios rígidos, como "Divida qualquer método com mais de 20 linhas!"

No entanto, o tamanho por si só raramente é um bom motivo para dividir um método. Em geral, os desenvolvedores tendem a fragmentar os métodos em excesso. A divisão de um método introduz interfaces adicionais, o que aumenta a complexidade. Isso também separa as partes do método original, tornando o código mais difícil de ler se essas partes estiverem, de fato, relacionadas. Você não deve quebrar um método a menos que isso torne o sistema como um todo mais simples; discutirei como isso pode acontecer a seguir.

Métodos longos nem sempre são ruins. Por exemplo, suponha que um método contenha cinco blocos de código de 20 linhas que são executados em ordem. Se os blocos forem relativamente independentes, o método poderá ser lido e compreendido um bloco de cada vez; não há muito benefício em mover cada um dos blocos para um método separado. Se os blocos tiverem interações complexas, é ainda mais importante mantê-los juntos para que os leitores possam ver todo o código de uma só vez; se cada bloco estiver em um método separado, os leitores terão que ficar alternando entre esses métodos espalhados para entender como eles funcionam juntos. Métodos contendo centenas de linhas de código são aceitáveis se tiverem uma assinatura simples e forem fáceis de ler. Esses métodos são profundos (muita funcionalidade, interface simples), o que é bom.

```mermaid
flowchart TD
    classDef intClass fill:#ffffff,stroke:#000,stroke-width:2px;
    classDef impClass fill:#e0e0e0,stroke:#000,stroke-width:1px,stroke-dasharray: 5 5;
    classDef callClass fill:#ffffff,stroke:#000,stroke-width:1px;

    subgraph A ["(a)"]
        direction TB
        C_A[Chamadores] --> I_A[Interface]
        I_A --- Im_A[Implementação]
    end

    subgraph B ["(b)"]
        direction TB
        C_B[Chamadores] --> I_B[Interface]
        I_B --- Im_B[Implementação]
        Im_B --> I_B2[Interface]
        I_B2 --- Im_B2[Implementação]
    end

    subgraph C ["(c) (raramente funciona)"]
        direction TB
        C_C[Chamadores] --> I_C1[Interface]
        C_C --> I_C2[Interface]
        I_C1 --- Im_C1[Implementação]
        I_C2 --- Im_C2[Implementação]
    end

    subgraph D ["(d) (evite!)"]
        direction TB
        C_D[Chamadores] --> I_D1[Interface]
        C_D --> I_D2[Interface]
        I_D1 --- Im_D1[Implementação]
        I_D2 --- Im_D2[Implementação]
        Im_D1 -.-> I_D2
        Im_D2 -.-> I_D3[Interface]
        I_D3 --- Im_D3[Implementação]
    end

    class C_A,C_B,C_C,C_D callClass
    class I_A,I_B,I_B2,I_C1,I_C2,I_D1,I_D2,I_D3 intClass
    class Im_A,Im_B,Im_B2,Im_C1,Im_C2,Im_D1,Im_D2,Im_D3 impClass
```

**Figura 9.3:** Um método (a) pode ser dividido extraindo uma subtarefa (b) ou dividindo sua funcionalidade em dois métodos separados (c). Um método não deve ser dividido se isso resultar em métodos rasos, como em (d).

Ao projetar métodos, o objetivo mais importante é fornecer abstrações limpas. **Cada método deve fazer uma coisa e fazê-la por completo.** O método deve ter uma interface simples, para que os usuários não precisem ter muita informação em mente para usá-lo corretamente. O método deve ser profundo: sua interface deve ser muito mais simples que sua implementação. Se um método possui todas essas propriedades, então provavelmente não importa se ele é longo ou não.

Dividir um método só faz sentido se resultar em abstrações mais limpas no geral. Existem duas maneiras de fazer isso, que estão diagramadas na Figura 9.3. A melhor maneira é extraindo uma subtarefa para um método separado, como mostrado na Figura 9.3(b). A subdivisão resulta em um método filho contendo a subtarefa e um método pai contendo o restante do método original; o pai invoca o filho. A interface do novo método pai é a mesma do método original. Essa forma de subdivisão faz sentido se houver uma subtarefa que seja claramente separável do resto do método original, o que significa que (a) alguém lendo o método filho não precisa saber nada sobre o método pai e (b) alguém lendo o método pai não precisa entender a implementação do método filho. Tipicamente, isso significa que o método filho é de propósito relativamente geral: ele poderia, concebivelmente, ser usado por outros métodos além do pai. Se você fizer uma divisão dessa forma e depois se pegar alternando entre o pai e o filho para entender como eles funcionam juntos, isso é um sinal de alerta ("Métodos Siameses") indicando que a divisão provavelmente foi uma má ideia.

A segunda maneira de quebrar um método é dividi-lo em dois métodos separados, cada um visível para os chamadores do método original, como na Figura 9.3(c). Isso faz sentido se o método original tinha uma interface excessivamente complexa por tentar fazer várias coisas que não estavam intimamente relacionadas. Se for esse o caso, pode ser possível dividir a funcionalidade do método em dois ou mais métodos menores, cada um com apenas uma parte da funcionalidade do método original. Se você fizer uma divisão assim, a interface de cada um dos métodos resultantes deve ser mais simples que a interface do método original. Idealmente, a maioria dos chamadores deve precisar invocar apenas um dos dois novos métodos; se os chamadores precisarem invocar ambos os novos métodos, isso adicionará complexidade, o que torna menos provável que a divisão seja uma boa ideia. Os novos métodos serão mais focados no que fazem. É um bom sinal se os novos métodos forem de propósito mais geral do que o método original (ou seja, você consegue imaginar usá-los separadamente em outras situações).

Divisões da forma mostrada na Figura 9.3(c) raramente fazem sentido, pois resultam em chamadores tendo que lidar com vários métodos em vez de um só. Ao dividir dessa maneira, você corre o risco de acabar com diversos métodos rasos, como na Figura 9.3(d). Se o chamador tiver que invocar cada um dos métodos separadamente, passando o estado de um lado para o outro entre eles, então a divisão não é uma boa ideia. Se você estiver considerando uma divisão como a da Figura 9.3(c), deve julgá-la com base em se ela simplifica as coisas para os chamadores.

Há também situações em que um sistema pode se tornar mais simples unindo métodos. Por exemplo, unir métodos pode substituir dois métodos rasos por um mais profundo; pode eliminar a duplicação de código; pode eliminar dependências entre os métodos originais ou estruturas de dados intermediárias; pode resultar em um melhor encapsulamento, de modo que o conhecimento antes presente em vários lugares fique agora isolado em um único lugar; ou pode resultar em uma interface mais simples, conforme discutido na Seção 9.2.

> 🚩 **Sinal de Alerta: Métodos Siameses** 🚩
>
> Deve ser possível entender cada método de forma independente. Se você não consegue entender a implementação de um método sem também entender a implementação de outro, isso é um sinal de alerta. Esse sinal de alerta pode ocorrer em outros contextos também: se dois trechos de código estiverem fisicamente separados, mas cada um só puder ser compreendido olhando para o outro, isso é um sinal de alerta.

---

**Notas do Tradutor (N.T.):**

* **Métodos Siameses:** Tradução adaptada para o termo original "*Conjoined Methods*". A expressão foi traduzida dessa maneira para capturar a ideia de dependência extrema e forte acoplamento entre dois blocos de código que não deveriam ter sido separados, refletindo a metáfora visual de partes que sobrevivem apenas juntas na arquitetura de software.

## 9.8 Uma opinião diferente: Clean Code

No livro *Clean Code*¹, Robert Martin argumenta que as funções devem ser divididas baseando-se apenas no seu tamanho. Ele afirma que as funções devem ser extremamente curtas, e que até mesmo 10 linhas é algo longo demais:

> A primeira regra sobre funções é que elas devem ser pequenas. A segunda regra sobre funções é que elas devem ser ainda menores do que isso... Blocos dentro de instruções `if`, instruções `else`, instruções `while` e assim por diante devem ter apenas uma linha de comprimento. Provavelmente, essa linha deve ser uma chamada de função... Isso também implica que as funções não devem ser grandes o suficiente para abrigar estruturas aninhadas. Portanto, o nível de indentação de uma função não deve ser maior que um ou dois. Isso, é claro, torna as funções mais fáceis de ler e entender.

Concordo que funções mais curtas são, em geral, mais fáceis de entender do que as mais longas. No entanto, uma vez que uma função é reduzida a algumas dezenas de linhas, é improvável que reduções adicionais de tamanho tenham muito impacto na legibilidade. Uma questão mais importante é: dividir uma função reduz a complexidade geral do sistema? Em outras palavras, é mais fácil ler várias funções curtas e entender como elas funcionam juntas do que ler uma única função maior? Mais funções significam mais interfaces para documentar e aprender. Se as funções forem criadas pequenas demais, elas perdem a sua independência, resultando em funções unidas que precisam ser lidas e compreendidas em conjunto. Quando isso acontece, é melhor manter a função maior, para que todo o código relacionado fique em um só lugar. A profundidade é mais importante do que o tamanho: primeiro, torne as funções profundas e, em seguida, tente torná-las curtas o suficiente para serem lidas com facilidade. Não sacrifique a profundidade em prol do tamanho.

---

¹ *Clean Code*, Robert C. Martin, Pearson Education, Inc., Boston, MA, 2009.

---

**Notas do Tradutor (N.T.):**

* ***Length* vs. *Depth*:** O termo original *length* foi traduzido como "tamanho" (e não estritamente "comprimento") para soar mais natural ao jargão de desenvolvimento brasileiro quando nos referimos à quantidade de linhas de código, contrastando com a *depth* ("profundidade", ou seja, a utilidade e robustez da função).
* ***Conjoined functions*:** Traduzido como "funções unidas". No contexto técnico do Brasil, isso descreve funções com alto "acoplamento", em que uma não faz sentido sem a outra.

## 9.9 Conclusão

A decisão de dividir ou unir módulos deve ser baseada na complexidade. Escolha a estrutura que resulte no melhor ocultamento de informação, no menor número de dependências e nas interfaces mais profundas.
