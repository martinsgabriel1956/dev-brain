# Capítulo 20 — Projetando para Desempenho

Até este ponto, a discussão sobre o design de software tem focado na complexidade; o objetivo tem sido tornar o software o mais simples e compreensível possível. Mas e se você estiver trabalhando em um sistema que precisa ser rápido? Como as considerações de desempenho devem afetar o processo de design? Este capítulo discute como alcançar alto desempenho sem sacrificar um design limpo. A ideia mais importante continua sendo a simplicidade: a simplicidade não apenas melhora o design de um sistema, mas geralmente torna os sistemas mais rápidos.

## 20.1 Como pensar sobre desempenho

A primeira questão a ser abordada é: "o quanto você deve se preocupar com o desempenho durante o processo normal de desenvolvimento?" Se você tentar otimizar cada instrução para obter velocidade máxima, isso atrasará o desenvolvimento e criará muita complexidade desnecessária. Além disso, muitas dessas "otimizações" na verdade não ajudarão no desempenho. Por outro lado, se você ignorar completamente os problemas de desempenho, é fácil acabar com um grande número de ineficiências significativas espalhadas por todo o código; o sistema resultante pode facilmente ser de 5 a 10 vezes mais lento do que precisaria ser. Nesse cenário de "morte por mil cortes", é difícil voltar mais tarde e melhorar o desempenho, porque não existe uma única melhoria que trará muito impacto.

A melhor abordagem é algo entre esses extremos, onde você utiliza conhecimentos básicos de desempenho para escolher alternativas de design que sejam "naturalmente eficientes", mas que também sejam limpas e simples. A chave é desenvolver uma consciência de quais operações são fundamentalmente custosas. Aqui estão alguns exemplos de operações que são relativamente caras hoje em dia:

* **Comunicação de rede:** mesmo dentro de um data center, uma troca de mensagens de ida e volta (round-trip) pode levar de 10 a 50 µs, o que equivale a dezenas de milhares de tempos de instrução. Viagens de ida e volta em redes de longa distância (wide-area) podem levar de 10 a 100 ms.
* **E/S para armazenamento secundário:** operações de E/S em disco geralmente levam de 5 a 10 ms, o que equivale a milhões de tempos de instrução. O armazenamento em flash leva de 10 a 100 µs. Novas memórias não voláteis emergentes podem ser tão rápidas quanto 1 µs, mas isso ainda equivale a cerca de 2000 tempos de instrução.
* **Alocação dinâmica de memória** (`malloc` em C, `new` em C++ ou Java) normalmente envolve uma sobrecarga (*overhead*) significativa para alocação, liberação e coleta de lixo (*garbage collection*).
* **Falhas de cache (*cache misses*):** buscar dados da memória DRAM para um cache no processador (*on-chip*) leva algumas centenas de tempos de instrução; em muitos programas, o desempenho geral é determinado tanto pelas falhas de cache quanto pelos custos computacionais.

A melhor maneira de aprender quais coisas são caras é rodar *microbenchmarks* (pequenos programas que medem o custo de uma única operação de forma isolada). No projeto RAMCloud, criamos um programa simples que fornece um framework para *microbenchmarks*. Levou alguns dias para criar o framework, mas ele torna possível adicionar novos *microbenchmarks* em cinco ou dez minutos. Isso nos permitiu acumular dezenas de *microbenchmarks*. Usamos ambos para entender o desempenho de bibliotecas existentes utilizadas no RAMCloud, e também para medir o desempenho de novas classes escritas para o RAMCloud.

Assim que você tiver uma noção geral do que é caro e do que é barato, poderá usar essa informação para escolher operações mais baratas sempre que possível. Em muitos casos, uma abordagem mais eficiente será tão simples quanto uma abordagem mais lenta. Por exemplo, ao armazenar uma grande coleção de objetos que serão consultados usando um valor de chave, você poderia usar uma tabela hash (*hash table*) ou um mapa ordenado (*ordered map*). Ambos estão comumente disponíveis em pacotes de bibliotecas, e ambos são simples e limpos de usar. No entanto, tabelas hash podem facilmente ser de 5 a 10 vezes mais rápidas. Portanto, você deve usar uma tabela hash a menos que precise das propriedades de ordenação fornecidas pelo mapa.

Como outro exemplo, considere a alocação de um array de estruturas em uma linguagem como C ou C++. Existem duas maneiras de fazer isso. Uma delas é fazer com que o array armazene ponteiros para as estruturas, e nesse caso você deve primeiro alocar espaço para o array, para então alocar espaço para cada estrutura individualmente. É muito mais eficiente armazenar as próprias estruturas no array, de modo que você só precise alocar um grande bloco para tudo.

Se a única maneira de melhorar a eficiência for adicionando complexidade, então a escolha é mais difícil. Se o design mais eficiente adicionar apenas uma pequena quantidade de complexidade, e se a complexidade for ocultada, de modo que não afete nenhuma interface, então pode valer a pena (mas cuidado: a complexidade é incremental). Se o design mais rápido adicionar muita complexidade de implementação, ou se resultar em interfaces mais complicadas, então pode ser melhor começar com a abordagem mais simples e otimizar depois, caso o desempenho acabe se tornando um problema. No entanto, se você tiver evidências claras de que o desempenho será importante em uma situação específica, então você pode muito bem implementar a abordagem mais rápida imediatamente.

No projeto RAMCloud, um de nossos objetivos gerais era fornecer a menor latência possível para as máquinas clientes acessarem o sistema de armazenamento através da rede do data center. Como resultado, decidimos usar um hardware especial para a rede, o que permitiu que o RAMCloud ignorasse o kernel e se comunicasse diretamente com o controlador de interface de rede para enviar e receber pacotes. Tomamos essa decisão mesmo sabendo que isso adicionaria complexidade, porque sabíamos por medições anteriores que uma rede baseada no kernel seria lenta demais para atender às nossas necessidades. Em quase todo o resto do sistema RAMCloud, conseguimos projetar com foco na simplicidade; acertar em cheio nessa grande questão facilitou muitas outras coisas.

Em geral, um código mais simples tende a rodar mais rápido do que um código complexo. Se você eliminou os casos especiais e exceções na definição do design, então nenhum código será necessário para checar esses casos e o sistema rodará mais rápido. Classes profundas (*deep classes*) são mais eficientes do que as rasas (*shallow ones*), porque elas realizam mais trabalho a cada chamada de método. Classes rasas resultam em mais travessias de camadas (*layer crossings*), e cada travessia adiciona sobrecarga.

---

**N.T. (Nota do Tradutor):**

* *"Morte por mil cortes" (Death by a thousand cuts):* Uma expressão idiomática que, no contexto de engenharia de software, descreve quando um sistema falha ou fica lento não por um erro catastrofal único, mas pelo acúmulo de várias pequenas ineficiências ou pequenos problemas ignorados ao longo do tempo.

## 20.2 Meça antes (e depois) de modificar

Mas suponha que o seu sistema ainda esteja muito lento, mesmo que você o tenha projetado conforme descrito anteriormente. É tentador se apressar e começar a fazer ajustes de desempenho com base nas suas intuições sobre o que está lento. Não faça isso! As intuições dos programadores sobre desempenho não são confiáveis. Isso é verdade até mesmo para desenvolvedores experientes. Se você começar a fazer alterações baseadas na intuição, perderá tempo com coisas que, na realidade, não melhoram o desempenho e provavelmente tornará o sistema mais complicado no processo.

Antes de fazer qualquer alteração, meça o comportamento atual do sistema. Isso serve a dois propósitos. Primeiro, as medições identificarão os locais onde o ajuste de desempenho terá o maior impacto. Não é suficiente medir apenas o desempenho de alto nível do sistema. Isso pode lhe dizer que o sistema está lento demais, mas não dirá o porquê. Você precisará medir mais a fundo para identificar detalhadamente os fatores que contribuem para o desempenho geral; o objetivo é identificar um pequeno número de pontos muito específicos onde o sistema está gastando muito tempo atualmente, e onde você tem ideias para melhorias.

O segundo propósito das medições é fornecer uma linha de base, para que você possa medir novamente o desempenho após fazer suas alterações e garantir que ele realmente melhorou. Se as mudanças não fizeram uma diferença mensurável no desempenho, reverta-as (a menos que tenham tornado o sistema mais simples). Não faz sentido manter a complexidade, a menos que ela proporcione um aumento significativo de velocidade.

## 20.3 Projete em torno do caminho crítico

Neste ponto, vamos supor que você analisou cuidadosamente o desempenho e identificou um trecho de código que é lento o suficiente para afetar a performance geral do sistema. A melhor forma de melhorar seu desempenho é com uma mudança "fundamental", como a introdução de um cache, ou o uso de uma abordagem algorítmica diferente (uma árvore balanceada em vez de uma lista, por exemplo). Nossa decisão de contornar o kernel para a comunicação de rede no RAMCloud é um exemplo de correção fundamental. Se você conseguir identificar uma correção fundamental, poderá implementá-la usando as técnicas de design discutidas nos capítulos anteriores.

Infelizmente, às vezes surgirão situações em que não há uma correção fundamental. Isso nos leva à questão central deste capítulo, que é como reprojetar um trecho de código existente para que ele seja executado mais rapidamente. Esse deve ser o seu último recurso e não deve acontecer com frequência, mas há casos em que isso pode fazer uma grande diferença. A ideia principal é projetar o código em torno do caminho crítico.

Comece perguntando a si mesmo qual é a menor quantidade de código que deve ser executada para realizar a tarefa desejada no caso mais comum. Desconsidere qualquer estrutura de código existente. Em vez disso, imagine que você está escrevendo um novo método que implementa apenas o caminho crítico, que é a quantidade mínima de código que deve ser executada no caso mais comum. O código atual provavelmente está abarrotado de casos especiais; ignore-os neste exercício. O código atual pode passar por várias chamadas de método no caminho crítico; em vez disso, imagine que você pudesse colocar todo o código relevante em um único método. O código atual também pode usar uma variedade de variáveis e estruturas de dados; considere apenas os dados necessários para o caminho crítico e assuma a estrutura de dados que for mais conveniente para ele. Por exemplo, pode fazer sentido combinar várias variáveis em um único valor. Assuma que você poderia reprojetar completamente o sistema a fim de minimizar o código que deve ser executado para o caminho crítico. Vamos chamar esse código de "o ideal".

O código ideal provavelmente entra em conflito com a sua estrutura de classes existente, e pode não ser prático, mas fornece um bom alvo: ele representa o mais simples e rápido que o código pode chegar a ser. O próximo passo é procurar um novo design que chegue o mais perto possível do ideal, mantendo, ao mesmo tempo, uma estrutura limpa. Você pode aplicar todas as ideias de design dos capítulos anteriores deste livro, mas com a restrição adicional de manter o código ideal (em sua maior parte) intacto. Talvez você tenha que adicionar um pouco de código extra ao ideal para permitir abstrações limpas; por exemplo, se o código envolver uma busca em tabela *hash*, não há problema em introduzir uma chamada de método extra para uma classe de tabela *hash* de uso geral.

Na minha experiência, quase sempre é possível encontrar um design que seja limpo e simples, e que ainda assim chegue muito perto do ideal.

Uma das coisas mais importantes que acontecem nesse processo é a remoção de casos especiais do caminho crítico. Quando o código é lento, muitas vezes é porque ele precisa lidar com uma variedade de situações, e o código acaba sendo estruturado para simplificar o tratamento de todos esses diferentes casos. Cada caso especial adiciona um pouco de código ao caminho crítico, na forma de declarações condicionais e/ou chamadas de método extras. Cada uma dessas adições torna o código um pouco mais lento. Ao reprojetar buscando desempenho, tente minimizar o número de casos especiais que você precisa verificar. Idealmente, haverá uma única instrução *if* no início, que detecta todos os casos especiais com apenas um teste. No caso normal, apenas esse teste precisará ser feito, após o qual o caminho crítico poderá ser executado sem testes adicionais para casos especiais. Se o teste inicial falhar (o que significa que ocorreu um caso especial), o código pode se desviar para um local separado, fora do caminho crítico, para lidar com ele. O desempenho não é tão importante para casos especiais, então você pode estruturar o código desses casos visando a simplicidade em vez da performance.

## 20.4 Um exemplo: Buffers do RAMCloud

Vamos considerar um exemplo no qual a classe Buffer do sistema de armazenamento RAMCloud foi otimizada para atingir uma aceleração de cerca de 2x para as operações mais comuns.

O RAMCloud usa objetos Buffer para gerenciar arrays de memória de tamanho variável, como mensagens de solicitação e resposta para chamadas de procedimento remoto. Os Buffers são projetados para reduzir as sobrecargas (*overheads*) de cópia de memória e de alocação dinâmica de armazenamento. Um Buffer armazena o que parece ser um array linear de bytes, mas, por questões de eficiência, ele permite que o armazenamento subjacente seja dividido em múltiplos fragmentos (*chunks*) não contíguos de memória, como mostrado na Figura 20.1. Um Buffer é criado anexando *chunks* de dados. Cada chunk é *externo* ou *interno*. Se um chunk for externo, seu armazenamento pertence ao chamador; o Buffer mantém uma referência para esse armazenamento. Chunks externos são normalmente usados para fragmentos grandes a fim de evitar cópias de memória. Se um chunk for interno, o Buffer é dono do armazenamento desse chunk; os dados fornecidos pelo chamador são copiados para o armazenamento interno do Buffer.

```mermaid
flowchart TD
    subgraph Lógico ["Array Lógico"]
        direction LR
        L1[ ] --- L2[ ] --- L3[ ] --- L4[ ] --- L5[ ]
    end

    subgraph BufferObj ["Objeto Buffer"]
        BA[Alocação Integrada]
        EA[Alocação Extra]
    end

    subgraph Externos ["Chunks Externos"]
        EX1[Chunk Externo 1]
        EX2[Chunk Externo 2]
    end

    L1 -.-> BA
    L2 -.-> EX1
    L3 -.-> EX2
    L4 -.-> BA
    L5 -.-> EA

    style Lógico fill:none,stroke:#000,stroke-dasharray: 5 5
    style BufferObj fill:none,stroke:#000,stroke-width:2px
```

**Figura 20.1:** Um objeto Buffer usa uma coleção de chunks de memória para armazenar o que parece ser um array linear de bytes. Os chunks internos pertencem ao Buffer e são liberados quando o Buffer é destruído; os chunks externos não pertencem ao Buffer.

Cada Buffer contém uma pequena *alocação* integrada, que é um bloco de memória disponível para armazenar chunks internos. Se esse espaço se esgotar, o Buffer cria alocações adicionais, que devem ser liberadas quando o Buffer for destruído. Os chunks internos são convenientes para fragmentos pequenos, onde os custos de cópia de memória são insignificantes. A Figura 20.1 mostra um Buffer com 5 chunks: o primeiro chunk é interno, os dois seguintes são externos e os dois últimos chunks são internos.

A própria classe Buffer representa uma "correção fundamental", no sentido de que elimina cópias de memória dispendiosas que teriam sido necessárias sem ela. Por exemplo, ao montar uma mensagem de resposta contendo um cabeçalho curto e o conteúdo de um objeto grande no sistema de armazenamento RAMCloud, o RAMCloud usa um Buffer com dois chunks. O primeiro chunk é interno e contém o cabeçalho; o segundo chunk é externo e faz referência ao conteúdo do objeto no sistema de armazenamento RAMCloud. A resposta pode ser reunida no Buffer sem copiar o objeto grande.

Apesar da abordagem fundamental de permitir chunks não contíguos, não tentamos otimizar o código da classe Buffer na implementação original. Com o tempo, no entanto, notamos Buffers sendo usados em cada vez mais situações; por exemplo, pelo menos quatro Buffers são criados durante a execução de cada chamada de procedimento remoto. Com o tempo, ficou claro que acelerar a implementação do Buffer poderia ter um impacto notável no desempenho geral do sistema. Decidimos ver se conseguíamos melhorar o desempenho da classe Buffer.

A operação mais comum para o Buffer é alocar espaço para uma pequena quantidade de novos dados usando um chunk interno. Isso acontece, por exemplo, ao criar cabeçalhos para mensagens de solicitação e resposta. Decidimos usar essa operação como o caminho crítico para otimização. No caso mais simples possível, o espaço pode ser alocado ampliando o último chunk existente no Buffer. No entanto, isso só é possível se o último chunk existente for interno e se houver espaço suficiente em sua alocação para acomodar os novos dados. O código ideal realizaria uma única verificação para confirmar que a abordagem simples é possível e, em seguida, ajustaria o tamanho do chunk existente.

A Figura 20.2 mostra o código original para o caminho crítico, que começa com o método `Buffer::alloc`. No caso mais rápido possível, `Buffer::alloc` chama `Buffer::allocateAppend`, que por sua vez chama `Buffer::Allocation::allocateAppend`. Do ponto de vista do desempenho, esse código tem dois problemas. O primeiro problema é que múltiplos casos especiais são verificados individualmente e, às vezes, repetidamente. Primeiro, `Buffer::allocateAppend` verifica se o Buffer possui atualmente alguma alocação. Em seguida, o código verifica duas vezes para ver se a alocação atual tem espaço suficiente para os novos dados: uma vez em `Buffer::Allocation::allocateAppend`, e novamente quando seu valor de retorno é testado por `Buffer::allocateAppend`. Além disso, em vez de tentar expandir o último chunk diretamente, o código aloca um novo espaço sem considerar de forma alguma o último chunk. Depois, `Buffer::alloc` verifica se o espaço alocado por acaso é adjacente ao último chunk, caso em que ele mescla o novo espaço com o chunk existente. Isso resulta em verificações adicionais. No geral, esse código testa 6 condições distintas no caminho crítico.

O segundo problema com o código original é que ele tem camadas demais, e todas elas são rasas. Isso é um problema tanto de desempenho quanto de design. O caminho crítico faz duas chamadas de método adicionais, além da invocação original de `Buffer::alloc`. Cada chamada de método consome um tempo adicional e, em um desses casos, o resultado da chamada deve ser verificado por quem a chamou, o que resulta em outro caso especial a ser considerado. O Capítulo 7 discutiu como as abstrações normalmente deveriam mudar à medida que você passa de uma camada para outra, mas todos os três métodos na Figura 20.2 têm assinaturas idênticas e fornecem essencialmente a mesma abstração; isso é um sinal de alerta (*red flag*). O método `Buffer::allocateAppend` é quase um método de repasse (*pass-through*); sua única contribuição é criar uma nova alocação, se necessário. As camadas extras tornam o código mais lento e mais complicado.

Para corrigir esses problemas, refatoramos a classe Buffer para que seu design ficasse centrado nos caminhos mais críticos para o desempenho. Consideramos não apenas o código de alocação acima, mas vários outros caminhos comumente executados, como recuperar o número total de bytes de dados atualmente armazenados em um Buffer. Para cada um desses caminhos críticos, tentamos identificar a menor quantidade de código que deve ser executada no caso comum. Em seguida, projetamos o restante da classe em torno desses caminhos críticos. Também aplicamos os princípios de design deste livro para simplificar a classe em geral. Por exemplo, eliminamos camadas rasas, criamos abstrações internas mais profundas e reduzimos o número de casos especiais a serem verificados. A classe refatorada é 20% menor que a versão original (1.476 linhas de código, contra 1.886 linhas no original).

```cpp
char* Buffer::alloc(int numBytes)
{
    char* data = allocateAppend(numBytes);
    Buffer::Chunk* lastChunk = this->chunksTail;
    if ((lastChunk != NULL && lastChunk->isInternal()) &&
        (data - lastChunk->length == lastChunk->data)) {
        // Caminho rápido: amplia o Chunk existente.
        lastChunk->length += numBytes;
        this->totalLength += numBytes;
    } else {
        // Cria um novo Chunk a partir dos dados alocados.
        append(data, numBytes);
    }
    return data;
}

// Aloca um novo espaço no final do Buffer; usa espaço no final
// da última alocação atual, se possível; caso contrário, cria uma
// nova alocação. Retorna um ponteiro para o novo espaço.
char* Buffer::allocateAppend(int size) {
    void* data;
    if (this->allocations != NULL) {
        data = this->allocations->allocateAppend(size);
        if (data != NULL) {
            // Caminho rápido
            return data;
        }
    }
    data = newAllocation(0, size)->allocateAppend(size);
    assert(data != NULL);
    return data;
}

// Tenta alocar espaço no final de uma alocação existente. Retorna
// um ponteiro para o novo espaço, ou NULL se não houver espaço suficiente.
char* Buffer::Allocation::allocateAppend(int size) {
    if ((this->chunkTop - this->appendTop) < size)
        return NULL;
    char* retVal = &data[this->appendTop];
    this->appendTop += size;
    return retVal;
}
```

**Figura 20.2:** O código original para alocar um novo espaço no final de um Buffer, usando um chunk interno.

```cpp
char* Buffer::alloc(int numBytes) {
    if (this->availableAppendBytes >= numBytes) {
        // Há espaço extra logo após o último chunk atual,
        // então podemos alocar a nova região ali.
        Buffer::Chunk* chunk = this->lastChunk;
        char* result = chunk->data + chunk->length;
        chunk->length += numBytes;
        this->availableAppendBytes -= numBytes;
        this->totalLength += numBytes;
        return result;
    }

    // Teremos que criar um novo chunk.
    ...
}
```

**Figura 20.3:** O novo código para alocar um novo espaço em um chunk interno de um Buffer.

A Figura 20.3 mostra o novo caminho crítico para a alocação de espaço interno em um Buffer. O novo código não é apenas mais rápido, mas também mais fácil de ler, já que evita abstrações rasas. O caminho inteiro é tratado em um único método e usa um único teste para descartar todos os casos especiais. O novo código introduz uma nova variável de instância, `availableAppendBytes`, a fim de simplificar o caminho crítico. Essa variável rastreia quanto espaço não utilizado está disponível imediatamente após o último chunk no Buffer. Se não houver espaço disponível, ou se o último chunk no Buffer não for um chunk interno, ou se o Buffer não contiver nenhum chunk, então `availableAppendBytes` será zero; três casos especiais diferentes podem ser verificados de uma só vez, apenas testando `availableAppendBytes`. O código na Figura 20.3 representa a menor quantidade possível de código para lidar com o caso comum em que há espaço disponível.

Nota: a atualização em `totalLength` poderia ter sido eliminada se o comprimento total do Buffer fosse recalculado a partir dos chunks individuais sempre que necessário. No entanto, essa abordagem seria custosa para um Buffer grande com muitos chunks, e a busca pelo comprimento total do Buffer é outra operação comum. Dessa forma, optamos por adicionar uma pequena quantidade de sobrecarga (*overhead*) extra ao `alloc` a fim de garantir que o comprimento do Buffer esteja sempre imediatamente disponível.

O novo código é cerca de duas vezes mais rápido que o código antigo: o tempo total para anexar uma string de 1 byte a um Buffer usando o armazenamento interno caiu de 8,8 ns para 4,75 ns. Muitas outras operações de Buffer também ficaram mais rápidas por causa das revisões. Por exemplo, o tempo para construir um novo Buffer, anexar um pequeno chunk no armazenamento interno e destruir o Buffer caiu de 24 ns para 12 ns.

---

**N.T. (Nota do Tradutor):**

* *Overhead*: Refere-se ao custo adicional de recursos (como tempo de processamento ou memória) necessário para realizar uma operação.
* *Pass-through*: Um método de repasse, ou seja, uma função que apenas recebe argumentos e os passa diretamente para outra função, sem agregar lógica relevante na camada em questão.

## 20.5 Conclusão

A lição geral mais importante deste capítulo é que um design limpo e um alto desempenho são compatíveis. A reescrita da classe Buffer melhorou seu desempenho em duas vezes, ao mesmo tempo em que simplificou seu design e reduziu o tamanho do código em 20%. Código complicado tende a ser lento porque realiza trabalho desnecessário ou redundante. Por outro lado, se você escrever um código limpo e simples, seu sistema provavelmente será rápido o suficiente para que você não precise se preocupar muito com o desempenho, para começo de conversa. Nos poucos casos em que você realmente precisa otimizar o desempenho, a chave é novamente a simplicidade: encontre os caminhos críticos que são mais importantes para o desempenho e os torne o mais simples possível.
