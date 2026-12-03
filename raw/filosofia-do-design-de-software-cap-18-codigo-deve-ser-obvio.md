# Capítulo 18 — O Código Deve Ser Óbvio

A obscuridade é uma das duas principais causas de complexidade descritas na Seção 2.3. A obscuridade ocorre quando informações importantes sobre um sistema não são óbvias para novos desenvolvedores. A solução para o problema da obscuridade é escrever o código de uma maneira que o torne óbvio; este capítulo discute alguns dos fatores que tornam o código mais ou menos óbvio.

Se o código é óbvio, isso significa que alguém pode lê-lo rapidamente, sem pensar muito, e suas primeiras suposições sobre o comportamento ou o significado do código estarão corretas. Se o código é óbvio, o leitor não precisa gastar muito tempo ou esforço para reunir todas as informações necessárias para trabalhar com ele. Se o código não for óbvio, o leitor terá que despender muito tempo e energia para entendê-lo. Isso não apenas reduz a sua eficiência, mas também aumenta a probabilidade de interpretações errôneas e bugs. Um código óbvio precisa de menos comentários do que um código não óbvio.

O conceito de "óbvio" está na mente do leitor: é mais fácil notar que o código de outra pessoa não é óbvio do que enxergar problemas no seu próprio código. Portanto, a melhor maneira de determinar a obviedade de um código é por meio de revisões de código. Se alguém que estiver lendo o seu código disser que ele não é óbvio, então ele não é óbvio, não importa o quão claro possa parecer para você. Ao tentar entender o que tornou o código não óbvio, você aprenderá a escrever códigos melhores no futuro.

## 18.1 Coisas que tornam o código mais óbvio

Duas das técnicas mais importantes para tornar o código óbvio já foram discutidas em capítulos anteriores. A primeira é a escolha de bons nomes (Capítulo 14). Nomes precisos e significativos esclarecem o comportamento do código e reduzem a necessidade de documentação. Se um nome for vago ou ambíguo, os leitores terão que ler todo o código para deduzir o significado da entidade nomeada; isso consome tempo e é propenso a erros. A segunda técnica é a consistência (Capítulo 17). Se coisas semelhantes forem sempre feitas de maneiras semelhantes, os leitores poderão reconhecer padrões que já viram antes e tirar conclusões (seguras) imediatamente, sem analisar o código em detalhes.

Aqui estão algumas outras técnicas de uso geral para tornar o código mais óbvio:

**Uso criterioso de espaços em branco.** A forma como o código é formatado pode impactar a facilidade de compreendê-lo. Considere a seguinte documentação de parâmetros, na qual os espaços em branco foram espremidos:

```java
/**
 * ...
 * @param numThreads O número de threads que este gerenciador deve
 * iniciar para gerenciar as conexões em andamento. O MessageManager
 * inicia pelo menos uma thread para cada conexão aberta, portanto, isso
 * deve ser no mínimo igual ao número de conexões que você espera
 * que estejam abertas ao mesmo tempo. Isso deve ser um múltiplo desse número se
 * você espera enviar muitas mensagens em um curto período de tempo.
 * @param handler Usado como um callback para lidar com o recebimento de
 * mensagens nas conexões abertas deste MessageManager. Consulte
 * {@code MessageHandler} e {@code handleMessage} para obter detalhes.
 */
```

É difícil ver onde a documentação de um parâmetro termina e a do próximo começa. Não é sequer óbvio quantos parâmetros existem, ou quais são os seus nomes. Se um pouco de espaço em branco for adicionado, a estrutura de repente se torna clara e a documentação fica mais fácil de analisar:

```java
/**
 * @param numThreads
 *      O número de threads que este gerenciador deve iniciar para
 *      gerenciar as conexões em andamento. O MessageManager inicia
 *      pelo menos uma thread para cada conexão aberta, portanto, isso
 *      deve ser no mínimo igual ao número de conexões que você
 *      espera que estejam abertas ao mesmo tempo. Isso deve ser um múltiplo desse
 *      número se você espera enviar muitas mensagens em um curto
 *      período de tempo.
 * @param handler
 *      Usado como um callback para lidar com o recebimento de mensagens nas
 *      conexões abertas deste MessageManager. Consulte
 *      {@code MessageHandler} e {@code handleMessage} para obter detalhes.
 */
```

Linhas em branco também são úteis para separar blocos principais de código dentro de um método, como no exemplo a seguir:

```cpp
void* Buffer::allocAux(size_t numBytes)
{
    // Arredonda o tamanho para um múltiplo de 8 bytes, para garantir o alinhamento.
    uint32_t numBytes32 = (downCast<uint32_t>(numBytes) + 7) & ~0x7;
    assert(numBytes32 != 0);

    // Se houver memória suficiente em firstAvailable, use-a. Trabalhe de
    // cima para baixo, porque essa memória tem a garantia de estar alinhada
    // (a memória na parte inferior pode ter sido usada para pedaços de tamanho variável).
    if (availableLength >= numBytes32) {
        availableLength -= numBytes32;
        return firstAvailable + availableLength;
    }

    // Em seguida, veja se há espaço extra no final do último pedaço.
    if (extraAppendBytes >= numBytes32) {
        extraAppendBytes -= numBytes32;
        return lastChunk->data + lastChunk->length + extraAppendBytes;
    }

    // É necessário criar uma nova alocação de espaço; alocar espaço dentro dela.
    uint32_t allocatedLength;
    firstAvailable = getNewAllocation(numBytes32, &allocatedLength);
    availableLength = allocatedLength - numBytes32;
    return firstAvailable + availableLength;
}
```

Essa abordagem funciona particularmente bem se a primeira linha após cada linha em branco for um comentário descrevendo o próximo bloco de código: as linhas em branco tornam os comentários mais visíveis.

O espaço em branco dentro de uma instrução ajuda a esclarecer a estrutura da instrução. Compare as duas instruções a seguir, uma das quais tem espaço em branco e a outra não:

```cpp
for(int pass=1;pass>=0&&!empty;pass--) {
for (int pass = 1; pass >= 0 && !empty; pass--) {
```

**Comentários.** Às vezes não é possível evitar um código que não seja óbvio. Quando isso acontece, é importante usar comentários para compensar, fornecendo as informações que faltam. Para fazer isso bem, você deve se colocar no lugar do leitor e descobrir o que provavelmente o confundirá, e quais informações esclarecerão essa confusão. A próxima seção mostra alguns exemplos.

## 18.2 Coisas que tornam o código menos óbvio

Existem muitas coisas que podem tornar um código não óbvio; esta seção fornece alguns exemplos. Algumas delas, como a programação orientada a eventos, são úteis em certas situações, então você pode acabar utilizando-as de qualquer forma. Quando isso acontece, documentação extra pode ajudar a minimizar a confusão do leitor.

**Programação orientada a eventos.** Na programação orientada a eventos, um aplicativo responde a ocorrências externas, como a chegada de um pacote de rede ou o clique de um botão do mouse. Um módulo é responsável por relatar os eventos recebidos. Outras partes do aplicativo registram interesse em determinados eventos solicitando ao módulo de eventos que invoque uma função ou método específico quando esses eventos ocorrerem.

A programação orientada a eventos torna difícil acompanhar o fluxo de controle. As funções de tratamento de eventos (*event handlers*) nunca são invocadas diretamente; elas são invocadas indiretamente pelo módulo de eventos, tipicamente usando um ponteiro de função ou interface. Mesmo que você encontre o ponto de invocação no módulo de eventos, ainda não é possível dizer qual função específica será invocada: isso dependerá de quais tratadores foram registrados em tempo de execução (*runtime*). Por causa disso, é difícil raciocinar sobre códigos orientados a eventos ou convencer a si mesmo de que funcionam.

Para compensar essa obscuridade, use o comentário de interface de cada função de tratamento para indicar quando ela é invocada, como neste exemplo:

```cpp
/*
 * Este método é invocado na thread de despacho por um transporte se um
 * erro no nível do transporte impedir que uma RPC seja concluída.
 */
void
Transport::RpcNotifier::failed() {
    ...
}
```

> 🚩 **Sinal de Alerta: Código Não Óbvio** 🚩
> Se o significado e o comportamento do código não puderem ser compreendidos com uma leitura rápida, isso é um sinal de alerta. Frequentemente, isso significa que há informações importantes que não estão imediatamente claras para quem lê o código.

**Contêineres genéricos.** Muitas linguagens fornecem classes genéricas para agrupar dois ou mais itens em um único objeto, como `Pair` em Java ou `std::pair` em C++. Essas classes são tentadoras porque facilitam a passagem de vários objetos em uma única variável. Um dos usos mais comuns é retornar múltiplos valores de um método, como neste exemplo em Java:

```java
return new Pair<Integer, Boolean>(currentTerm, false);
```

Infelizmente, contêineres genéricos resultam em códigos não óbvios porque os elementos agrupados possuem nomes genéricos que obscurecem seu significado. No exemplo acima, o chamador deve referenciar os dois valores retornados com `result.getKey()` e `result.getValue()`, o que não dá nenhuma pista sobre o real significado dos valores.

Portanto, é melhor não usar contêineres genéricos. Se você precisar de um contêiner, defina uma nova classe ou estrutura que seja especializada para aquele uso específico. Dessa forma, você poderá usar nomes significativos para os elementos e fornecer documentação adicional na declaração, o que não é possível com o contêiner genérico.

Este exemplo ilustra uma regra geral: o software deve ser projetado para facilidade de leitura, não para facilidade de escrita. Contêineres genéricos são convenientes para a pessoa que escreve o código, mas criam confusão para todos os leitores subsequentes. É melhor que a pessoa que escreve o código gaste alguns minutos extras para definir uma estrutura de contêiner específica, para que o código resultante seja mais óbvio.

**Tipos diferentes para declaração e alocação.** Considere o seguinte exemplo em Java:

```java
private List<Message> incomingMessageList;
...
incomingMessageList = new ArrayList<Message>();
```

A variável é declarada como um `List`, mas o valor real é um `ArrayList`. Este código é válido, já que `List` é uma superclasse de `ArrayList`, mas pode induzir ao erro um leitor que veja a declaração, mas não a alocação real. O tipo real pode impactar como a variável é usada (`ArrayList`s possuem propriedades de desempenho e de segurança de threads diferentes de outras subclasses de `List`), portanto, é melhor alinhar a declaração com a alocação.

**Código que viola as expectativas do leitor.** Considere o código a seguir, que é o programa principal (`main`) de uma aplicação Java:

```java
public static void main(String[] args) {
    ...
    new RaftClient(myAddress, serverAddresses);
}
```

A maioria das aplicações é encerrada quando seus programas principais retornam, então os leitores provavelmente presumirão que isso acontecerá aqui. No entanto, não é o caso. O construtor de `RaftClient` cria threads adicionais, que continuam a operar mesmo que a thread principal da aplicação seja concluída. Esse comportamento deve ser documentado no comentário de interface do construtor de `RaftClient`, mas o comportamento é não óbvio o suficiente para que valha a pena colocar um breve comentário também no final do `main`. O comentário deve indicar que a aplicação continuará sendo executada em outras threads. O código é mais óbvio se ele estiver em conformidade com as convenções que os leitores esperam; caso não esteja, é importante documentar o comportamento para que os leitores não fiquem confusos.

## 18.3 Conclusão

Outra maneira de pensar sobre obviedade é em termos de informação. Se um código não é óbvio, isso geralmente significa que há informações importantes sobre ele que o leitor não possui: no exemplo do `RaftClient`, o leitor pode não saber que o construtor do `RaftClient` criou novas threads; no exemplo do `Pair`, o leitor pode não saber que `result.getKey()` retorna o número do termo atual.

Para tornar o código óbvio, você deve garantir que os leitores sempre tenham as informações necessárias para compreendê-lo. Você pode fazer isso de três maneiras. A melhor delas é reduzir a quantidade de informações necessárias, utilizando técnicas de design como abstração e a eliminação de casos especiais. Em segundo lugar, você pode aproveitar as informações que os leitores já adquiriram em outros contextos (por exemplo, seguindo convenções e correspondendo às expectativas) para que eles não precisem aprender novas informações para lidar com o seu código. Em terceiro, você pode apresentar essas informações importantes diretamente no código, utilizando técnicas como a escolha de bons nomes e comentários estratégicos.

---

**Notas do Tradutor (N.T.):**

* No contexto de sistemas distribuídos e do algoritmo Raft citado no texto, a palavra *"term"* refere-se ao ciclo de eleição e liderança, sendo frequentemente traduzida no Brasil como "mandato" ou mantida como "termo" em ambientes acadêmicos e técnicos.
