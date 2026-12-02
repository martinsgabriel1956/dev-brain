# Capítulo 13 — Comentários Devem Descrever Coisas que Não São Óbvias no Código

O motivo para escrever comentários é que as instruções em uma linguagem de programação não conseguem capturar todas as informações importantes que estavam na mente do desenvolvedor quando o código foi escrito. Os comentários registram essas informações para que os desenvolvedores que vierem depois possam entender e modificar o código facilmente. O princípio orientador para comentários é que os comentários devem descrever coisas que não são óbvias no código. Há muitas coisas que não são óbvias no código. Às vezes, são detalhes de baixo nível que não são óbvios. Por exemplo, quando um par de índices descreve um intervalo, não é óbvio se os elementos dados pelos índices estão dentro ou fora do intervalo. Às vezes, não fica claro por que um código é necessário ou por que foi implementado de uma maneira específica. Às vezes, existem regras que o desenvolvedor seguiu, como "sempre chame a antes de b". Você pode até conseguir adivinhar uma regra olhando para todo o código, mas isso é trabalhoso e suscetível a erros; um comentário pode tornar a regra explícita e clara.

Um dos motivos mais importantes para os comentários são as abstrações, que incluem muitas informações que não são óbvias no código. A ideia de uma abstração é fornecer uma maneira simples de pensar sobre algo, mas o código é tão detalhado que pode ser difícil enxergar a abstração apenas lendo o código. Os comentários podem fornecer uma visão mais simples e de mais alto nível ("após este método ser chamado, o tráfego de rede será limitado a `maxBandwidth` bytes por segundo"). Mesmo que essa informação possa ser deduzida lendo o código, não queremos forçar os usuários de um módulo a fazerem isso: ler o código consome tempo e os força a considerar muitas informações que não são necessárias para usar o módulo. Os desenvolvedores devem ser capazes de entender a abstração fornecida por um módulo sem ler nenhum código além de suas declarações visivelmente externas. A única maneira de fazer isso é complementando as declarações com comentários.

Este capítulo discute quais informações precisam ser descritas nos comentários e como escrever bons comentários. Como você verá, bons comentários geralmente explicam as coisas em um nível de detalhes diferente do código, que é mais detalhado em algumas situações e menos detalhado (mais abstrato) em outras.

## 13.1 Escolha convenções

O primeiro passo ao escrever comentários é decidir as convenções de documentação, como o que você irá comentar e o formato que usará para os comentários. Se você estiver programando em uma linguagem para a qual exista uma ferramenta de geração de documentação, como o Javadoc para Java, o Doxygen para C++ ou o godoc para Go!, siga as convenções dessas ferramentas. Nenhuma dessas convenções é perfeita, mas as ferramentas oferecem benefícios suficientes para compensar isso. Se você estiver programando em um ambiente onde não há convenções existentes a serem seguidas, tente adotar as convenções de alguma outra linguagem ou projeto que seja semelhante; isso tornará mais fácil para outros desenvolvedores entenderem e aderirem às suas convenções.

As convenções servem a dois propósitos. Primeiro, elas garantem consistência, o que torna os comentários mais fáceis de ler e entender. Segundo, elas ajudam a garantir que você realmente escreva comentários. Se você não tem uma ideia clara do que vai comentar e de como fará isso, é fácil acabar não escrevendo nenhum comentário.

A maioria dos comentários se enquadra em uma das seguintes categorias:

* **Interface:** um bloco de comentário que precede imediatamente a declaração de um módulo, como uma classe, estrutura de dados, função ou método. O comentário descreve a interface do módulo. Para uma classe, o comentário descreve a abstração geral fornecida por ela. Para um método ou função, o comentário descreve seu comportamento geral, seus argumentos e valor de retorno (se houver), quaisquer efeitos colaterais ou exceções que ele gere, e quaisquer outros requisitos que o chamador deva satisfazer antes de invocar o método.
* **Membro de estrutura de dados:** um comentário próximo à declaração de um campo em uma estrutura de dados, como uma variável de instância ou variável estática de uma classe.
* **Comentário de implementação:** um comentário dentro do código de um método ou função, que descreve como o código funciona internamente.
* **Comentário entre módulos:** um comentário descrevendo dependências que cruzam as fronteiras dos módulos.

Os comentários mais importantes são aqueles das duas primeiras categorias. Toda classe deve ter um comentário de interface, toda variável de classe deve ter um comentário e todo método deve ter um comentário de interface. Ocasionalmente, a declaração de uma variável ou método é tão óbvia que não há nada de útil para acrescentar em um comentário (*getters* e *setters* às vezes se enquadram nessa categoria), mas isso é raro; é mais fácil comentar tudo do que gastar energia se preocupando se um comentário é necessário. Comentários de implementação costumam ser desnecessários (veja a Seção 13.6 abaixo). Comentários entre módulos são os mais raros de todos e são problemáticos de escrever, mas quando são necessários, são bastante importantes; a Seção 13.7 os discute com mais detalhes.

## 13.2 Não repita o código

Infelizmente, muitos comentários não são particularmente úteis. O motivo mais comum é que os comentários repetem o código: todas as informações no comentário podem ser facilmente deduzidas a partir do código ao lado dele. Aqui está um exemplo de código que apareceu em um artigo de pesquisa recente:

```python
ptr_copy = get_copy(obj)              # Obter cópia do ponteiro
if is_unlocked(ptr_copy):             # O obj está livre?
    return obj                        # retornar o obj atual
if is_copy(ptr_copy):                 # Já é uma cópia?
    return obj                        # retornar obj
thread_id = get_thread_id(ptr_copy)
if thread_id == ctx.thread_id:        # Bloqueado pelo ctx atual
    return ptr_copy                   # Retornar cópia
```

Não há nenhuma informação útil em qualquer um desses comentários, exceto pelo comentário "Bloqueado pelo", que sugere algo sobre a *thread* que pode não ser óbvio a partir do código. Note que esses comentários estão mais ou menos no mesmo nível de detalhe que o código: há um comentário por linha de código, o qual descreve aquela linha. Comentários como esse raramente são úteis.

Aqui estão mais exemplos de comentários que repetem o código:

```java
// Adicionar uma barra de rolagem horizontal
hScrollBar = new JScrollBar(JScrollBar.HORIZONTAL);
add(hScrollBar, BorderLayout.SOUTH);

// Adicionar uma barra de rolagem vertical
vScrollBar = new JScrollBar(JScrollBar.VERTICAL);
add(vScrollBar, BorderLayout.EAST);
```

```java
// Inicializar os valores relacionados à posição do cursor (caret)
caretX = 0;
caretY = 0;
caretMemX = null;
```

Nenhum desses comentários agrega qualquer valor. Para os dois primeiros, o código já é claro o suficiente para não precisar realmente de comentários; no terceiro caso, um comentário até poderia ser útil, mas o comentário atual não fornece detalhes suficientes para ajudar.

Depois de escrever um comentário, faça a si mesmo a seguinte pergunta: alguém que nunca viu o código conseguiria escrever o comentário apenas olhando para o código ao lado dele? Se a resposta for sim, como nos exemplos acima, então o comentário não torna o código nem um pouco mais fácil de entender. Comentários assim são o motivo pelo qual algumas pessoas acham que comentários não servem para nada.

Outro erro comum é usar no comentário as mesmas palavras que aparecem no nome da entidade sendo documentada:

```java
/*
 * Obter um nome de recurso normalizado a partir de REQ.
 */
private static String[] getNormalizedResourceNames(
    HTTPRequest req) ...

/*
 * Fazer o downcast de PARAMETER para TYPE.
 */
private static Object downCastParameter(String parameter,
    String type) ...

/*
 * O preenchimento horizontal de cada linha no texto.
 */
private static final int textHorizontalPadding = 4;
```

> 🚩 **Sinal de Alerta: O Comentário Repete o Código** 🚩
>
> Se a informação em um comentário já é óbvia a partir do código ao lado dele, então o comentário não é útil. Um exemplo disso é quando o comentário usa as mesmas palavras que formam o nome daquilo que está descrevendo.

Esses comentários simplesmente pegam as palavras do nome do método ou da variável, talvez adicionem algumas palavras dos nomes e tipos dos argumentos, e as transformam em uma frase. Por exemplo, a única coisa no segundo comentário que não está no código é a palavra "para"! Mais uma vez, esses comentários poderiam ser escritos apenas olhando para as declarações, sem nenhum entendimento dos métodos ou variáveis; como resultado, eles não têm valor algum.

Ao mesmo tempo, há informações importantes que estão faltando nos comentários: por exemplo, o que é um "nome de recurso normalizado" e quais são os elementos do *array* retornado por `getNormalizedResourceNames`? O que "downcast" significa? Quais são as unidades do *padding* (preenchimento), e o *padding* fica de um lado de cada linha ou de ambos? Descrever essas coisas nos comentários seria muito útil.

Um primeiro passo para escrever bons comentários é **usar palavras no comentário diferentes daquelas presentes no nome da entidade sendo descrita.** Escolha palavras para o comentário que forneçam informações adicionais sobre o significado da entidade, em vez de apenas repetir o seu nome. Por exemplo, aqui está um comentário melhor para `textHorizontalPadding`:

```java
/*
 * A quantidade de espaço em branco para deixar nos lados
 * esquerdo e direito de cada linha de texto, em pixels.
 */
private static final int textHorizontalPadding = 4;
```

Este comentário fornece informações adicionais que não são óbvias a partir da própria declaração, como as unidades (pixels) e o fato de que o *padding* se aplica a ambos os lados de cada linha. Em vez de usar o termo "padding", o comentário explica o que é o *padding*, caso o leitor ainda não esteja familiarizado com o termo.

## 13.3 Comentários de baixo nível adicionam precisão

Agora que você sabe o que não fazer, vamos discutir quais informações você *deve* colocar nos comentários. **Os comentários aprimoram o código fornecendo informações em um nível de detalhe diferente.** Alguns comentários fornecem informações em um nível mais baixo e mais detalhado do que o próprio código; esses comentários adicionam *precisão* ao esclarecer o significado exato do código. Outros comentários fornecem informações em um nível mais alto e mais abstrato do que o código; esses comentários oferecem *intuição*, como a lógica por trás do código, ou uma maneira mais simples e abstrata de pensar sobre ele. Comentários que estão no mesmo nível do código provavelmente acabarão sendo apenas uma repetição dele. Esta seção discute a abordagem de baixo nível com mais detalhes, e a próxima seção discute a abordagem de alto nível.

A precisão é mais útil ao comentar declarações de variáveis, como variáveis de instância de uma classe, argumentos de métodos e valores de retorno. O nome e o tipo em uma declaração de variável normalmente não são muito precisos. Os comentários podem preencher os detalhes que faltam, como:

* Quais são as unidades de medida dessa variável?
* As condições de limite (*boundary conditions*) são inclusivas ou exclusivas?
* Se um valor nulo for permitido, o que isso implica?
* Se uma variável se refere a um recurso que deve ser eventualmente liberado ou fechado, quem é o responsável por liberá-lo ou fechá-lo?
* Existem certas propriedades que são sempre verdadeiras para a variável (*invariantes*), como "esta lista sempre contém pelo menos uma entrada"?

Algumas dessas informações poderiam, teoricamente, ser descobertas examinando todo o código onde a variável é usada. No entanto, isso consome tempo e é propenso a erros; o comentário da declaração deve ser claro e completo o suficiente para tornar isso desnecessário. A propósito, quando digo que o comentário de uma declaração deve descrever coisas que não são óbvias pelo código, "o código" se refere ao código que está ao lado do comentário (a declaração), e não a "todo o código da aplicação".

O problema mais comum com comentários de variáveis é que eles são muito vagos. Aqui estão dois exemplos de comentários que não são precisos o suficiente:

```c
// Offset atual no resp Buffer
uint32_t offset;
```

```java
// Contém todas as larguras de linha dentro do documento e
// o número de aparições.
private TreeMap<Integer, Integer> lineWidths;
```

No primeiro exemplo, não fica claro o que "atual" significa. No segundo exemplo, não fica claro que as chaves no `TreeMap` são as larguras das linhas e que os valores são as contagens de ocorrência. Além disso, as larguras são medidas em pixels ou em caracteres? Os comentários revisados abaixo fornecem detalhes adicionais:

```c
// Posição neste buffer do primeiro objeto que ainda não
// foi retornado para o cliente.
uint32_t offset;
```

```java
// Guarda estatísticas sobre os comprimentos das linhas no formato <comprimento, contagem>
// onde 'comprimento' é o número de caracteres em uma linha (incluindo
// a quebra de linha), e 'contagem' é o número de linhas com
// exatamente essa quantidade de caracteres. Se não houver linhas com
// um comprimento específico, então não haverá entrada para esse comprimento.
private TreeMap<Integer, Integer> numLinesWithLength;
```

A segunda declaração usa um nome mais longo que transmite mais informações. Ela também muda de "largura" para "comprimento", pois é mais provável que esse termo faça as pessoas pensarem que as unidades são caracteres em vez de pixels. Observe que o segundo comentário documenta não apenas os detalhes de cada entrada, mas também o que significa se uma entrada estiver ausente.

Ao documentar uma variável, pense em *substantivos*, não em *verbos*. Em outras palavras, concentre-se no que a variável representa, não em como ela é manipulada. Considere o seguinte comentário:

```java
/* VARIÁVEL SEGUIDORA: variável indicadora que permite que as threads Receiver e
 * PeriodicTasks se comuniquem para saber se um heartbeat foi
 * recebido dentro da janela de tempo limite de eleição do seguidor.
 * Alternada para TRUE quando um heartbeat válido é recebido.
 * Alternada para FALSE quando a janela de tempo limite de eleição é resetada. */
private boolean receivedValidHeartbeat;
```

Esta documentação descreve como a variável é modificada por várias partes do código dentro da classe. O comentário será mais curto e mais útil se descrever o que a variável representa, em vez de apenas espelhar a estrutura do código:

```java
/* True significa que um heartbeat foi recebido desde a última vez
 * que o temporizador de eleição foi resetado. Usado para comunicação entre as
 * threads Receiver e PeriodicTasks. */
private boolean receivedValidHeartbeat;
```

Dada essa documentação, é fácil deduzir que a variável deve ser definida como verdadeira (*true*) quando um *heartbeat* for recebido e falsa (*false*) quando o temporizador de eleição for resetado.

---

**Notas do Tradutor (N.T.):**

* ***Offset*:** Termo amplamente utilizado na área de programação no Brasil para indicar o "deslocamento" ou a posição relativa de um dado dentro de uma estrutura (como um *buffer* ou *array*). Foi mantido no original em inglês devido à forte adoção do termo técnico.
* ***Heartbeat*:** Literalmente "batimento cardíaco". Em sistemas distribuídos, refere-se a um "sinal de vida", um pulso ou mensagem periódica enviada entre máquinas ou *threads* para indicar funcionamento normal. O jargão em inglês é padrão no mercado de TI brasileiro.

## 13.4 Comentários de alto nível aprimoram a intuição

A segunda maneira pela qual os comentários podem enriquecer o código é fornecendo intuição. Esses comentários são escritos em um nível mais alto do que o código. Eles omitem detalhes e ajudam o leitor a entender a intenção geral e a estrutura do código. Essa abordagem é comumente usada para comentários dentro de métodos e para comentários de interface. Por exemplo, considere o seguinte código:

```cpp
// Se houver um readRpc em LOADING usando a mesma sessão
// que o PKHash apontado por assignPos, e o último PKHash
// nesse readRPC for menor que o PKHash atual sendo
// atribuído, então colocamos o PKHash atribuído nesse readRPC.
int readActiveRpcId = RPC_ID_NOT_ASSIGNED;
for (int i = 0; i < NUM_READ_RPC; i++) {
    if (session == readRpc[i].session
        && readRpc[i].status == LOADING
        && readRpc[i].maxPos < assignPos
        && readRpc[i].numHashes < MAX_PKHASHES_PERRPC) {
        readActiveRpcId = i;
        break;
    }
}
```

O comentário é muito de baixo nível e detalhado. Por um lado, ele repete parcialmente o código: "se houver um readRPC em LOADING" simplesmente duplica o teste `readRpc[i].status == LOADING`. Por outro lado, o comentário não explica o propósito geral desse código, nem como ele se encaixa no método que o contém. Como resultado, o comentário não ajuda o leitor a entender o código.

Aqui está um comentário melhor:

```cpp
// Tenta anexar o hash da chave atual a um RPC
// existente para o servidor desejado que ainda não foi enviado.
```

Esse comentário não contém detalhes; em vez disso, ele descreve a função geral do código em um nível mais alto. Com essa informação de alto nível, um leitor pode explicar quase tudo o que acontece no código: o *loop* deve estar iterando sobre todas as chamadas de procedimento remoto (RPCs) existentes; o teste `session` provavelmente é usado para verificar se um RPC específico é destinado ao servidor correto; o teste `LOADING` sugere que os RPCs podem ter múltiplos estados, e em alguns estados não é seguro adicionar mais hashes; o teste `MAX_PKHASHES_PERRPC` sugere que há um limite de quantos hashes podem ser enviados em um único RPC. A única coisa não explicada pelo comentário é o teste `maxPos`. Além disso, o novo comentário fornece uma base para os leitores julgarem o código: ele faz tudo o que é necessário para adicionar o hash da chave a um RPC existente? O comentário original não descrevia a intenção geral do código, então é difícil para um leitor decidir se o código está se comportando corretamente.

Comentários de alto nível são mais difíceis de escrever do que comentários de baixo nível porque você precisa pensar sobre o código de uma maneira diferente. Pergunte a si mesmo: O que este código está tentando fazer? Qual é a coisa mais simples que você pode dizer que explique tudo no código? Qual é a coisa mais importante sobre este código?

Engenheiros tendem a ser muito orientados a detalhes. Nós amamos detalhes e somos bons em gerenciar muitos deles; isso é essencial para ser um bom engenheiro. Porém, grandes designers de software também conseguem dar um passo para trás dos detalhes e pensar sobre um sistema em um nível mais alto. Isso significa decidir quais aspectos do sistema são mais importantes e ser capaz de ignorar os detalhes de baixo nível, pensando no sistema apenas em termos de suas características mais fundamentais. Essa é a essência da abstração (encontrar uma maneira simples de pensar sobre uma entidade complexa), e é também o que você deve fazer ao escrever comentários de alto nível. Um bom comentário de alto nível expressa uma ou algumas ideias simples que fornecem uma estrutura conceitual, como "anexar a um RPC existente". Dada essa estrutura, fica fácil ver como instruções específicas do código se relacionam com o objetivo geral.

Aqui está outro exemplo de código que possui um bom comentário de alto nível:

```cpp
if (numProcessedPKHashes < readRpc[i].numHashes) {
    // Alguns dos hashes de chave não puderam ser consultados nesta
    // requisição (seja porque não estão armazenados
    // no servidor, o servidor travou, ou não
    // havia espaço suficiente na mensagem de resposta).
    // Marca os hashes não processados para que sejam
    // reatribuídos a novos RPCs.
    for (size_t p = removePos; p < insertPos; p++) {
        if (activeRpcId[p] == i) {
            if (numProcessedPKHashes > 0) {
                numProcessedPKHashes--;
            } else {
                if (p < assignPos)
                    assignPos = p;
                activeRpcId[p] = RPC_ID_NOT_ASSIGNED;
            }
        }
    }
}
```

Esse comentário faz duas coisas. A segunda frase fornece uma descrição abstrata do que o código faz. A primeira frase é diferente: ela explica (em termos de alto nível) *por que* o código é executado. Comentários do formato "como chegamos até aqui" são muito úteis para ajudar as pessoas a entenderem o código. Por exemplo, ao documentar um método, pode ser muito útil descrever as condições sob as quais o método tem maior probabilidade de ser invocado (especialmente se o método for invocado apenas em situações incomuns).

## 13.5 Documentação de interface

Um dos papéis mais importantes dos comentários é definir abstrações.

Lembre-se do Capítulo 4 que uma abstração é uma visão simplificada de uma entidade, que preserva as informações essenciais, mas omite os detalhes que podem ser ignorados com segurança. O código não é adequado para descrever abstrações; ele é de muito baixo nível e inclui detalhes de implementação que não deveriam ser visíveis na abstração. A única maneira de descrever uma abstração é por meio de comentários. **Se você deseja um código que apresente boas abstrações, você deve documentar essas abstrações com comentários.**

O primeiro passo para documentar abstrações é separar os *comentários de interface* dos *comentários de implementação*. Os comentários de interface fornecem as informações que alguém precisa saber para usar uma classe ou método; eles definem a abstração. Os comentários de implementação descrevem como uma classe ou método funciona internamente a fim de implementar a abstração. É importante separar esses dois tipos de comentários, para que os usuários de uma interface não fiquem expostos aos detalhes de implementação. Além disso, é melhor que essas duas formas sejam diferentes. **Se os comentários de interface também tiverem que descrever a implementação, então a classe ou método é superficial (*shallow*).** Isso significa que o ato de escrever comentários pode fornecer pistas sobre a qualidade de um design; o Capítulo 15 retomará essa ideia.

O comentário de interface para uma classe fornece uma descrição de alto nível da abstração fornecida pela classe, como o exemplo a seguir:

```java
/**
 * Esta classe implementa uma interface simples do lado do servidor para o protocolo
 * HTTP: ao utilizar esta classe, uma aplicação pode receber requisições HTTP,
 * processá-las e retornar as respostas. Cada instância desta
 * classe corresponde a um socket específico usado para receber
 * as requisições. A implementação atual é de thread única (single-threaded) e
 * processa uma requisição por vez.
 */
public class Http {...}
```

Esse comentário descreve os recursos gerais da classe, sem nenhum detalhe de implementação ou mesmo as especificidades de métodos em particular. Ele também descreve o que cada instância da classe representa. Por fim, os comentários descrevem as limitações da classe (ela não suporta acesso simultâneo a partir de múltiplas *threads*), o que pode ser importante para os desenvolvedores que estiverem considerando se devem ou não utilizá-la.

O comentário de interface para um método inclui tanto informações de alto nível para a abstração quanto detalhes de baixo nível para obter precisão:

* O comentário geralmente começa com uma ou duas frases descrevendo o comportamento do método conforme percebido por quem o chama (*callers*); essa é a abstração de alto nível.
* O comentário deve descrever cada argumento e o valor de retorno (se houver). Esses comentários devem ser muito precisos e devem descrever quaisquer restrições sobre os valores dos argumentos, bem como as dependências entre eles.
* Se o método tiver quaisquer efeitos colaterais (*side effects*), eles devem ser documentados no comentário da interface. Um efeito colateral é qualquer consequência do método que afeta o comportamento futuro do sistema, mas que não faz parte do resultado. Por exemplo, se o método adicionar um valor a uma estrutura de dados interna, que poderá ser recuperado por futuras chamadas de método, isso é um efeito colateral; escrever no sistema de arquivos também é um efeito colateral.
* O comentário de interface de um método deve descrever quaisquer exceções que possam emanar desse método.
* Se houver quaisquer pré-condições que precisem ser atendidas antes que um método seja invocado, elas deverão ser descritas (talvez algum outro método precise ser invocado primeiro; para um método de busca binária, a lista a ser pesquisada deve estar ordenada). É uma boa ideia minimizar as pré-condições, mas as que restarem devem ser documentadas.

Aqui está o comentário de interface para um método que copia dados para fora de um objeto `Buffer`:

```cpp
/**
 * Copia um intervalo de bytes de um buffer para um local externo.
 *
 * \param offset
 *   Índice dentro do buffer do primeiro byte a ser copiado.
 * \param length
 *   Número de bytes a serem copiados.
 * \param dest
 *   Para onde copiar os bytes: deve ter espaço para pelo menos
 *   'length' bytes.
 *
 * \return
 *   O valor de retorno é o número real de bytes copiados,
 *   que pode ser menor do que 'length' se o intervalo solicitado de
 *   bytes se estender além do final do buffer. 0 é retornado
 *   se não houver sobreposição entre o intervalo solicitado e
 *   o buffer real.
 */
uint32_t
Buffer::copy(uint32_t offset, uint32_t length, void* dest)
...
```

A sintaxe deste comentário (ex.: `\return`) segue as convenções do Doxygen, um programa que extrai comentários do código C/C++ e os compila em páginas Web. O objetivo do comentário é fornecer todas as informações que um desenvolvedor precisa para invocar o método, incluindo a forma como os casos especiais são tratados (observe como esse método segue o conselho do Capítulo 10 e elimina de vez quaisquer erros associados à especificação do intervalo). O desenvolvedor não deve precisar ler o corpo do método a fim de invocá-lo, e o comentário da interface não fornece nenhuma informação sobre como o método é implementado, como, por exemplo, a forma como ele varre suas estruturas de dados internas para encontrar os dados desejados.

Para um exemplo mais extenso, vamos considerar uma classe chamada `IndexLookup`, que faz parte de um sistema de armazenamento distribuído. O sistema de armazenamento mantém uma coleção de tabelas, cada uma contendo muitos objetos. Além disso, cada tabela pode ter um ou mais índices; cada índice fornece acesso eficiente aos objetos na tabela com base em um campo particular do objeto. Por exemplo, um índice pode ser usado para buscar objetos com base em seu campo `name` (nome), e outro índice pode ser usado para buscar objetos com base em seu campo `age` (idade). Com esses índices, as aplicações podem extrair rapidamente todos os objetos com um nome específico ou todos aqueles com uma idade dentro de um determinado intervalo.

A classe `IndexLookup` fornece uma interface conveniente para realizar buscas indexadas. Aqui está um exemplo de como ela pode ser usada em uma aplicação:

```cpp
query = new IndexLookup(table, index, key1, key2);
while (true) {
    object = query.getNext();
    if (object == NULL) {
        break;
    }
    ... processar o objeto ...
}
```

A aplicação primeiro constrói um objeto do tipo `IndexLookup`, fornecendo os argumentos que selecionam uma tabela, um índice e um intervalo dentro do índice (por exemplo, se o índice for baseado em um campo de idade, `key1` e `key2` podem ser especificados como 21 e 65 para selecionar todos os objetos com idades entre esses valores). Em seguida, a aplicação chama o método `getNext` repetidamente. Cada invocação retorna um objeto que se enquadra dentro do intervalo desejado; assim que todos os objetos correspondentes tiverem sido retornados, `getNext` retornará `NULL`. Devido ao fato de o sistema de armazenamento ser distribuído, a implementação desta classe é um tanto complexa. Os objetos de uma tabela podem estar espalhados por vários servidores, e cada índice também pode estar distribuído por um conjunto diferente de servidores; o código da classe `IndexLookup` deve primeiro se comunicar com todos os servidores de índice relevantes para coletar informações sobre os objetos no intervalo, para depois se comunicar com os servidores que realmente armazenam os objetos a fim de recuperar os seus valores.

Agora, vamos considerar quais informações precisam ser incluídas no comentário de interface desta classe. Para cada informação fornecida abaixo, pergunte a si mesmo se um desenvolvedor precisa saber dessa informação para poder usar a classe (as minhas respostas para as perguntas estão no final do capítulo):

1. O formato das mensagens que a classe `IndexLookup` envia para os servidores que guardam os índices e os objetos.
2. A função de comparação usada para determinar se um determinado objeto cai no intervalo desejado (a comparação é feita usando inteiros, números de ponto flutuante ou *strings*?).
3. A estrutura de dados usada para armazenar os índices nos servidores.
4. Se o `IndexLookup` emite ou não múltiplas requisições a diferentes servidores simultaneamente.
5. O mecanismo para lidar com falhas (*crashes*) nos servidores.

Aqui está a versão original do comentário de interface para a classe `IndexLookup`; o trecho também inclui algumas linhas da definição da classe, que são referenciadas no comentário:

```cpp
/*
 * Esta classe implementa a estrutura do lado do cliente para buscas
 * de intervalo de índices. Ela gerencia um único RPC LookupIndexKeys e múltiplos
 * RPCs IndexedRead. O lado do cliente apenas inclui "IndexLookup.h" em
 * seu cabeçalho para usar a classe IndexLookup. Vários parâmetros podem ser configurados
 * na configuração abaixo:
 * - O número de RPCs indexedRead simultâneos
 * - O número máximo de PKHashes que um RPC indexedRead pode reter por vez
 * - O tamanho dos PKHashes ativos
 *
 * Para usar o IndexLookup, o cliente cria um objeto desta classe
 * fornecendo todas as informações necessárias. Após a construção do
 * IndexLookup, o cliente pode chamar a função getNext() para ir para o próximo
 * objeto disponível. Se getNext() retornar NULL, significa que chegamos ao
 * último objeto. O cliente pode usar getKey, getKeyLength, getValue,
 * e getValueLength para obter os dados do objeto atual.
 */
class IndexLookup {
    ...
private:
    /// Número máximo de RPCs indexedRead simultâneos
    static const uint8_t NUM_READ_RPC = 10;
    /// Número máximo de PKHashes que podem ser enviados em um
    /// RPC indexedRead
    static const uint32_t MAX_PKHASHES_PERRPC = 256;
    /// Número máximo de PKHashes que o activeHashes pode
    /// reter de uma vez.
    static const size_t MAX_NUM_PK = (1 << LG_BUFFER_SIZE);
}
```

Antes de continuar a leitura, veja se você consegue identificar os problemas deste comentário. Aqui estão os problemas que encontrei:

* A maior parte do primeiro parágrafo diz respeito à implementação, e não à interface. Como um exemplo, os usuários não precisam saber os nomes das chamadas de procedimento remoto (RPCs) específicas utilizadas para se comunicar com os servidores. Os parâmetros de configuração referidos na segunda metade do primeiro parágrafo são todos variáveis privadas que são relevantes apenas para o mantenedor da classe, não para os seus usuários. Toda essa informação de implementação deve ser omitida do comentário.
* O comentário também inclui várias coisas que são óbvias. Por exemplo, não há necessidade de dizer aos usuários para incluírem `IndexLookup.h`: qualquer pessoa que escreva código C++ será capaz de adivinhar que isso é necessário. Além disso, o texto "fornecendo todas as informações necessárias" não diz nada, de forma que pode ser omitido.

Um comentário mais curto para esta classe é suficiente (e preferível):

```cpp
/*
 * Esta classe é usada por aplicações clientes para fazer consultas de intervalo (range queries)
 * usando índices. Cada instância representa uma única consulta de intervalo.
 *
 * Para iniciar uma consulta de intervalo, o cliente cria uma instância desta
 * classe. O cliente pode então chamar getNext() para recuperar os objetos
 * dentro do intervalo desejado. Para cada objeto retornado pelo getNext(), o
 * chamador (caller) pode invocar getKey(), getKeyLength(), getValue(), e
 * getValueLength() para obter informações sobre aquele objeto.
 */
```

O último parágrafo deste comentário não é estritamente necessário, visto que em grande parte ele duplica informações contidas nos comentários dos métodos individuais. No entanto, pode ser útil ter exemplos na documentação da classe que ilustrem como seus métodos trabalham em conjunto, particularmente no caso de classes profundas (*deep classes*) cujos padrões de uso não sejam óbvios. Repare que o novo comentário não menciona que o `getNext` retorna valores `NULL`. Esse comentário não tem a intenção de documentar cada detalhe de todos os métodos; ele apenas fornece informações de alto nível para ajudar os leitores a entenderem como os métodos funcionam juntos e quando cada um deles poderia ser invocado. Para detalhes, os leitores podem consultar os comentários de interface dos métodos individualmente. Este comentário também não menciona quedas (*crashes*) no servidor; isso ocorre porque as quedas de servidor são invisíveis para os usuários desta classe (o sistema se recupera automaticamente delas).

> 🚩 **Alerta Vermelho: A Documentação de Implementação Contamina a Interface** 🚩
>
> Esse alerta vermelho ocorre quando a documentação de uma interface, como a de um método, descreve detalhes de implementação que não são necessários para utilizar aquilo que está sendo documentado.

Agora considere o código a seguir, que mostra a primeira versão da documentação do método `isReady` em `IndexLookup`:

```cpp
/**
 * Checa se o próximo objeto é RESULT_READY. Esta função é
 * implementada num módulo DCFT, cada execução de isReady() tenta
 * fazer um pequeno progresso, e getNext() invoca isReady() num
 * loop while, até que isReady() retorne true (verdadeiro).
 *
 * isReady() é implementado por meio de uma abordagem baseada em regras. Nós verificamos
 * diferentes regras seguindo uma ordem específica e realizamos
 * certas ações se alguma regra for satisfeita.
 *
 * \return
 * True (Verdadeiro) significa que o próximo Objeto está disponível. Caso contrário, retorna
 * false (falso).
 */
bool IndexLookup::isReady() { ... }
```

Mais uma vez, a maior parte dessa documentação, como a menção a DCFT e todo o segundo parágrafo, diz respeito à implementação, de modo que não pertence a este lugar; esse é um dos erros mais comuns em comentários de interface. Parte da documentação de implementação é útil, mas ela deveria ir para dentro do método, onde estará claramente separada da documentação de interface. Além disso, a primeira frase da documentação é enigmática (o que significa `RESULT_READY`?) e estão faltando algumas informações importantes. Por fim, não é necessário descrever a implementação do `getNext` aqui. Aqui está uma versão melhor do comentário:

```cpp
/*
 * Indica se uma leitura indexada progrediu o suficiente para o
 * getNext retornar imediatamente sem bloquear (blocking). Além disso, este
 * método faz a maior parte do trabalho real para leituras indexadas, por isso ele deve
 * ser invocado (direta ou indiretamente chamando getNext) a
 * fim de que a leitura indexada consiga progredir.
 *
 * \return
 * True (Verdadeiro) significa que a próxima invocação de getNext não será bloqueada
 * (há ao menos um objeto disponível para retorno, ou o fim da
 * busca foi alcançado); false (falso) significa que getNext poderá ser bloqueado.
 */
```

Esta versão do comentário fornece informações mais precisas sobre o que "pronto" (*ready*) significa e entrega a informação importante de que este método deve ser eventualmente invocado se quisermos que a recuperação indexada possa progredir.

---

**Nota do Tradutor (N.T.):** Traduzi os termos *caller* como "chamador" e mantive o jargão técnico *RPC* (*Remote Procedure Call*) no original, pois são amplamente difundidos nas equipes de desenvolvimento do Brasil.

## 13.6 Comentários de implementação: o que e por que, não como

Comentários de implementação são os comentários que aparecem dentro dos métodos para ajudar os leitores a entender como eles funcionam internamente. A maioria dos métodos é tão curta e simples que não precisa de nenhum comentário de implementação: dado o código e os comentários de interface, é fácil descobrir como um método funciona.

**O objetivo principal dos comentários de implementação é ajudar os leitores a entender *o que* o código está fazendo** (não como ele faz). Uma vez que os leitores sabem o que o código está tentando fazer, geralmente é fácil entender como ele funciona. Para métodos curtos, o código faz apenas uma coisa, que já está descrita em seu comentário de interface, então não são necessários comentários de implementação. Métodos mais longos têm vários blocos de código que fazem coisas diferentes como parte da tarefa geral do método. Adicione um comentário antes de cada um dos blocos principais para fornecer uma descrição de alto nível (mais abstrata) do que aquele bloco faz. Aqui está um exemplo:

```text
// Fase 1: Varre as RPCs ativas para ver se alguma foi concluída.
```

Comentários como esses ajudam os leitores a navegar pelo código para encontrar as partes que importam para eles. Para laços de repetição (*loops*), é útil ter um comentário antes do laço que descreva o que acontece em cada iteração:

```text
// Cada iteração do laço a seguir extrai uma requisição da
// mensagem de requisição, incrementa o objeto correspondente e
// anexa uma resposta à mensagem de resposta.
```

Note como este comentário descreve o laço em um nível mais abstrato e intuitivo; ele não entra em detalhes sobre como uma requisição é extraída da mensagem de requisição ou como o objeto é incrementado. Comentários em laços só são necessários para laços mais longos ou mais complexos, onde pode não ser óbvio o que o laço está fazendo; muitos laços são curtos e simples o suficiente para que seu comportamento já seja óbvio.

Além de descrever *o que* o código está fazendo, os comentários de implementação também são úteis para explicar o *porquê*. Se houver aspectos complexos no código que não ficarão óbvios apenas lendo-o, você deve documentá-los. Por exemplo, se a correção de um *bug* exigir a adição de um código cujo propósito não seja totalmente óbvio, adicione um comentário descrevendo por que o código é necessário. Para correções de *bugs* em que haja um relatório de *bug* bem escrito descrevendo o problema, o comentário pode fazer referência à *issue* no banco de dados de rastreamento de *bugs*, em vez de repetir todos os seus detalhes ("Corrige RAM-436, relacionado a falhas no *driver* de dispositivo no Linux 2.4.x"). Os desenvolvedores podem procurar no banco de dados de *bugs* por mais detalhes (este é um exemplo de como evitar duplicação em comentários, o que será discutido no Capítulo 16).

Para métodos mais longos, pode ser útil escrever comentários para algumas das variáveis locais mais importantes. No entanto, a maioria das variáveis locais não precisa de documentação se tiverem bons nomes. Se todos os usos de uma variável estiverem visíveis a poucas linhas de distância uns dos outros, geralmente é fácil entender o propósito da variável sem um comentário. Neste caso, não há problema em deixar os leitores lerem o código para descobrir o significado da variável. Contudo, se a variável for usada ao longo de um grande trecho de código, então você deve considerar adicionar um comentário para descrevê-la. Ao documentar variáveis, concentre-se no *que* a variável representa, não em como ela é manipulada no código.

---

**Notas do Tradutor (N.T.):**

* ***RPCs*:** Sigla para *Remote Procedure Call* (Chamada de Procedimento Remoto), um protocolo comum em engenharia de software mantido no original pois é o jargão padrão no Brasil.
* ***Issue*:** Traduzido diretamente como "issue" e adaptado no texto devido ao uso consagrado deste termo em inglês por equipes de desenvolvimento no Brasil para se referir a tarefas ou chamados em sistemas como Jira ou GitHub.

## 13.7 Decisões de design intermodulares

Em um mundo perfeito, toda decisão de design importante seria encapsulada dentro de uma única classe. Infelizmente, sistemas reais inevitavelmente acabam com decisões de design que afetam múltiplas classes. Por exemplo, o design de um protocolo de rede afetará tanto o remetente quanto o destinatário, e estes podem ser implementados em lugares diferentes. Decisões intermodulares costumam ser complexas e sutis, e são responsáveis por muitos *bugs*, portanto, uma boa documentação para elas é crucial.

O maior desafio com a documentação intermodular é encontrar um lugar para colocá-la onde seja descoberta naturalmente pelos desenvolvedores. Às vezes, existe um local central óbvio para colocar esse tipo de documentação. Por exemplo, o sistema de armazenamento RAMCloud define um valor `Status`, que é retornado por cada requisição para indicar sucesso ou falha. Adicionar um `Status` para uma nova condição de erro requer a modificação de muitos arquivos diferentes (um arquivo mapeia os valores de `Status` para exceções, outro fornece uma mensagem legível por humanos para cada `Status`, e assim por diante). Felizmente, há um lugar óbvio onde os desenvolvedores terão que ir ao adicionar um novo valor de status: a declaração do `enum` `Status`. Nós nos aproveitamos disso adicionando comentários nesse `enum` para identificar todos os outros lugares que também devem ser modificados:

```cpp
typedef enum Status {
    STATUS_OK               = 0,
    STATUS_UNKNOWN_TABLET   = 1,
    STATUS_WRONG_VERSION    = 2,
    ...
    STATUS_INDEX_DOESNT_EXIST = 29,
    STATUS_INVALID_PARAMETER  = 30,
    STATUS_MAX_VALUE          = 30,

    // Nota: se você adicionar um novo valor de status, você deve fazer as
    // seguintes atualizações adicionais:
    // (1) Modifique STATUS_MAX_VALUE para ter um valor igual ao
    //     maior valor de status definido, e certifique-se de que sua definição
    //     seja a última da lista. STATUS_MAX_VALUE é usado
    //     principalmente para testes.
    // (2) Adicione novas entradas nas tabelas "messages" e "symbols" em
    //     Status.cc.
    // (3) Adicione uma nova classe de exceção em ClientException.h
    // (4) Adicione um novo "case" em ClientException::throwException para mapear
    //     o valor do status para uma subclasse de ClientException
    //     específica do status.
    // (5) Nos bindings de Java, adicione uma classe estática para a exceção
    //     em ClientException.java
    // (6) Adicione um case para o status da exceção para lançar a
    //     exceção em ClientException.java
    // (7) Adicione a exceção ao enum Status em Status.java, certificando-se
    //     de que o status esteja na posição correta correspondente ao
    //     seu código de status.
}
```

Novos valores de status serão adicionados ao final da lista existente, de modo que os comentários também são colocados no final, onde é mais provável que sejam vistos.

Infelizmente, em muitos casos, não há um local central óbvio para colocar a documentação intermodular. Um exemplo do sistema de armazenamento RAMCloud era o código para lidar com servidores zumbis, que são servidores que o sistema acredita terem travado, mas que, na verdade, ainda estão em execução. A neutralização de servidores zumbis exigia código em vários módulos diferentes, e todos esses trechos de código dependem uns dos outros. Nenhum desses trechos de código é um local central óbvio para inserir a documentação. Uma possibilidade é duplicar partes da documentação em cada local que dependa dela. No entanto, isso é desajeitado, e é difícil manter tal documentação atualizada conforme o sistema evolui. Alternativamente, a documentação pode ser localizada em um dos lugares onde é necessária, mas, neste caso, é improvável que os desenvolvedores vejam a documentação ou saibam onde procurá-la.

Recentemente, tenho experimentado uma abordagem em que questões intermodulares são documentadas em um arquivo central chamado `designNotes`. O arquivo é dividido em seções claramente rotuladas, uma para cada tópico principal. Por exemplo, aqui está um trecho do arquivo:

> ...
>
> **Zombies**
>
> Um zumbi é um servidor que é considerado morto pelo resto do *cluster*; quaisquer dados armazenados no servidor foram recuperados e serão gerenciados por outros servidores. No entanto, se um zumbi não estiver realmente morto (ex., ele foi apenas desconectado dos outros servidores por um tempo), duas formas de inconsistência podem surgir:
>
> * Um servidor zumbi não deve atender a requisições de leitura uma vez que os servidores substitutos assumiram o controle; caso contrário, ele pode retornar dados obsoletos que não refletem as gravações aceitas pelos servidores substitutos.
> * O servidor zumbi não deve aceitar requisições de gravação uma vez que os servidores substitutos começaram a reproduzir seu *log* durante a recuperação; se o fizer, essas gravações podem ser perdidas (os novos valores podem não ser armazenados nos servidores substitutos e, portanto, não serão retornados por leituras).
>
> O RAMCloud usa duas técnicas para neutralizar zumbis. Primeiro,
>
> ...

Então, em qualquer trecho de código que se relacione a uma dessas questões, há um breve comentário referenciando o arquivo `designNotes`:

```cpp
    // Veja "Zombies" no designNotes.
```

Com essa abordagem, há apenas uma única cópia da documentação e é relativamente fácil para os desenvolvedores encontrá-la quando precisarem. Contudo, isso tem a desvantagem de que a documentação não fica próxima a nenhum dos trechos de código que dependem dela, de modo que pode ser difícil mantê-la atualizada conforme o sistema evolui.

---

**Nota do Tradutor (N.T.):** O termo *bindings* foi mantido no original em inglês, pois é amplamente utilizado por desenvolvedores brasileiros para descrever bibliotecas ou códigos que permitem que uma linguagem de programação consuma recursos construídos em outra. O termo *Cross-module* foi traduzido como "intermodular", adequando-se ao jargão acadêmico e técnico utilizado em desenvolvimento de software no Brasil.

## 13.8 Conclusão

O objetivo dos comentários é garantir que a estrutura e o comportamento do sistema sejam óbvios para os leitores, de modo que eles possam encontrar rapidamente as informações de que precisam e fazer modificações no sistema com a segurança de que elas funcionarão. Parte dessas informações pode ser representada no código de uma forma que já fique óbvia para quem lê, mas há uma quantidade significativa de detalhes que não pode ser deduzida facilmente apenas a partir do código. Os comentários servem para preencher essa lacuna.

Ao seguir a regra de que os comentários devem descrever coisas que não são óbvias a partir do código, o conceito de "óbvio" deve ser considerado sob a perspectiva de alguém que está lendo o seu código pela primeira vez (e não a sua). Ao escrever comentários, tente se colocar na mente do leitor e pergunte a si mesmo quais são as principais coisas que ele precisará saber. Se o seu código estiver passando por uma revisão e um revisor lhe disser que algo não está óbvio, não discuta com ele; se um leitor acha que não está óbvio, então não está óbvio. Em vez de discutir, tente entender o que ele achou confuso e veja se você consegue esclarecer a questão, seja elaborando comentários melhores ou aprimorando o próprio código.

---

**Nota do Tradutor (N.T.):** O termo "revisão" (*review*) no contexto deste texto refere-se à prática técnica de *Code Review* (Revisão de Código), um processo padrão na engenharia de software brasileira onde outros desenvolvedores avaliam o código escrito antes que ele seja integrado ao projeto principal.

## 13.9 Respostas às perguntas da Seção 13.5

Um desenvolvedor precisa saber de cada uma das seguintes informações para usar a classe `IndexLookup`?

1. O formato das mensagens que a classe `IndexLookup` envia para os servidores que armazenam índices e objetos. **Não:** este é um detalhe de implementação que deve ficar oculto dentro da classe.
2. A função de comparação usada para determinar se um objeto específico se enquadra no intervalo desejado (a comparação é feita usando números inteiros, números de ponto flutuante ou *strings*?). **Sim:** os usuários da classe precisam saber dessa informação.
3. A estrutura de dados usada para armazenar índices nos servidores. **Não:** essa informação deve ser encapsulada nos servidores; nem mesmo a implementação da `IndexLookup` deveria precisar saber disso.
4. Se a `IndexLookup` emite ou não múltiplas requisições para servidores diferentes de forma concorrente. **Possivelmente:** se a `IndexLookup` utilizar técnicas especiais para melhorar o desempenho, então a documentação deverá fornecer alguma informação de alto nível sobre isso, já que os usuários podem se importar com a performance.
5. O mecanismo para lidar com falhas nos servidores. **Não:** o RAMCloud se recupera automaticamente de falhas nos servidores, de modo que essas falhas não são visíveis para o software em nível de aplicação; portanto, não há necessidade de mencionar falhas na documentação de interface da `IndexLookup`. Se as falhas refletissem nas aplicações, então a documentação da interface precisaria descrever como elas se manifestam (mas não os detalhes de como a recuperação de falhas funciona).
