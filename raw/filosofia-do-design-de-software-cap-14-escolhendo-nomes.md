# Capítulo 14 — Escolhendo Nomes

Selecionar nomes para variáveis, métodos e outras entidades é um dos aspectos mais subestimados do design de software. Bons nomes são uma forma de documentação: eles tornam o código mais fácil de entender. Eles reduzem a necessidade de outra documentação e facilitam a detecção de erros. Em contrapartida, escolhas ruins de nomes aumentam a complexidade do código e criam ambiguidades e mal-entendidos que podem resultar em bugs. A escolha de nomes é um exemplo do princípio de que a complexidade é incremental. Escolher um nome medíocre para uma determinada variável, em vez do melhor nome possível, provavelmente não terá muito impacto na complexidade geral de um sistema. Contudo, sistemas de software possuem milhares de variáveis; escolher bons nomes para todas elas terá um impacto significativo na complexidade e na facilidade de gerenciamento do código.

## 14.1 Exemplo: nomes ruins causam bugs

Às vezes, até mesmo uma única variável mal nomeada pode ter consequências graves. O bug mais difícil que já corrigi surgiu por causa de uma péssima escolha de nome. No final dos anos 1980 e início dos anos 1990, meus alunos de pós-graduação e eu criamos um sistema operacional distribuído chamado Sprite. Em determinado momento, notamos que os arquivos ocasionalmente perdiam dados: um dos blocos de dados de repente se enchia de zeros, mesmo que o arquivo não tivesse sido modificado por um usuário. O problema não acontecia com muita frequência, então foi excepcionalmente difícil de rastrear. Alguns dos alunos de pós-graduação tentaram encontrar o bug, mas não conseguiram progredir e acabaram desistindo. No entanto, considero qualquer bug não resolvido um insulto pessoal intolerável, então decidi ir atrás dele.

Levou seis meses, mas eu finalmente encontrei e corrigi o bug. O problema, na verdade, era bem simples (como a maioria dos bugs, depois que você os entende). O código do sistema de arquivos usava o nome de variável `block` para dois propósitos diferentes. Em algumas situações, `block` se referia a um número de bloco físico no disco; em outras situações, `block` se referia a um número de bloco lógico dentro de um arquivo. Infelizmente, em um ponto do código, havia uma variável `block` contendo um número de bloco lógico, mas ela foi usada acidentalmente em um contexto onde um número de bloco físico era necessário; como resultado, um bloco não relacionado no disco foi sobrescrito com zeros.

Enquanto rastreávamos o bug, várias pessoas, incluindo eu mesmo, lemos o código com defeito, mas nunca notamos o problema. Quando vimos a variável `block` usada como um número de bloco físico, assumimos por reflexo que ela realmente continha um número de bloco físico. Foi necessário um longo processo de instrumentação, que acabou mostrando que a corrupção tinha que estar acontecendo em uma instrução específica, antes que eu conseguisse superar o bloqueio mental criado pelo nome e verificar exatamente de onde vinha o seu valor. Se nomes de variáveis diferentes tivessem sido usados para os diferentes tipos de blocos, como `fileBlock` e `diskBlock`, é improvável que o erro tivesse acontecido; o programador saberia que `fileBlock` não poderia ser usado naquela situação. Melhor ainda seria definir tipos distintos para os dois tipos diferentes de blocos, para que não houvesse a menor possibilidade de serem trocados.

Infelizmente, a maioria dos desenvolvedores não passa muito tempo pensando em nomes. Eles tendem a usar o primeiro nome que lhes vem à cabeça, desde que seja razoavelmente próximo de corresponder à coisa que nomeia. Por exemplo, `block` é uma correspondência muito boa tanto para um bloco físico no disco quanto para um bloco lógico dentro de um arquivo; definitivamente não é um nome horrível. Ainda assim, resultou em um enorme gasto de tempo para rastrear um bug sutil. Portanto, você não deve se contentar com nomes que sejam apenas "razoavelmente próximos". Invista um pouco de tempo extra para escolher ótimos nomes, que sejam precisos, inequívocos e intuitivos. A atenção extra se pagará rapidamente e, com o tempo, você aprenderá a escolher bons nomes com rapidez.

## 14.2 Crie uma imagem

Ao escolher um nome, o objetivo é criar uma imagem na mente do leitor sobre a natureza daquilo que está sendo nomeado. Um bom nome transmite muita informação sobre o que a entidade subjacente é e, com a mesma importância, o que ela não é. Ao considerar um nome específico, pergunte a si mesmo: "Se alguém vir este nome isoladamente, sem ver sua declaração, sua documentação ou qualquer código que o utilize, com que precisão essa pessoa conseguirá adivinhar a que o nome se refere? Existe algum outro nome que traga uma imagem mais clara?" Obviamente, há um limite para a quantidade de informação que você pode colocar em um único nome; os nomes se tornam pouco práticos se contiverem mais do que duas ou três palavras. Assim, o desafio é encontrar apenas algumas palavras que capturem os aspectos mais importantes da entidade.

Os nomes são uma forma de abstração: eles fornecem uma maneira simplificada de pensar sobre uma entidade subjacente mais complexa. Assim como outras formas de abstração, os melhores nomes são aqueles que concentram a atenção no que há de mais importante na entidade subjacente, omitindo os detalhes menos importantes.

## 14.3 Nomes devem ser precisos

Bons nomes têm duas propriedades: precisão e consistência. Vamos começar com a precisão. O problema mais comum com nomes é que eles são genéricos ou vagos demais; como resultado, fica difícil para os leitores saberem a que o nome se refere; o leitor pode presumir que o nome se refere a algo diferente da realidade, como no bug do `block` acima. Considere a seguinte declaração de método:

```cpp
/**
 * Retorna o número total de indexlets que este objeto está gerenciando.
 */
int IndexletManager::getCount() {...}
```

O termo "count" (contagem) é genérico demais: contagem de quê? Se alguém vir uma chamada deste método, dificilmente saberá o que ele faz, a menos que leia sua documentação. Um nome mais preciso, como `numActiveIndexlets`, seria melhor: muitos leitores provavelmente conseguirão adivinhar o que o método retorna sem precisar olhar para a sua documentação.

> 🚩 **Sinal de Alerta: Nome Vago** 🚩
>
> Se o nome de uma variável ou método for amplo o suficiente para se referir a várias coisas diferentes, então ele não transmite muita informação ao desenvolvedor e a entidade subjacente tem mais probabilidade de ser usada incorretamente.

Aqui estão alguns outros exemplos de nomes que não são precisos o suficiente, retirados de vários projetos de estudantes:

* Um projeto de construção de um editor de texto com interface gráfica (GUI) usou os nomes `x` e `y` para se referir à posição de um caractere no arquivo. Esses nomes são genéricos demais. Eles poderiam significar muitas coisas; por exemplo, poderiam também representar as coordenadas (em pixels) de um caractere na tela. É improvável que alguém vendo o nome `x` isoladamente pense que ele se refere à posição de um caractere dentro de uma linha de texto. O código ficaria mais claro se usasse nomes como `charIndex` e `lineIndex`, que refletem as abstrações específicas que o código implementa.
* Outro projeto de editor continha o seguinte código:

```java
// Estado de intermitência: true quando o cursor estiver visível.
private boolean blinkStatus = true;
```

O nome `blinkStatus` não transmite informação suficiente. A palavra "status" é muito vaga para um valor booleano: ela não dá nenhuma pista sobre o que um valor verdadeiro ou falso significa. A palavra "blink" (piscar) também é vaga, já que não indica o que está piscando. A alternativa a seguir é melhor:

```java
// Controla a intermitência do cursor: true significa que o cursor está visível,
// false significa que o cursor não é exibido.
private boolean cursorVisible = true;
```

O nome `cursorVisible` transmite mais informações; por exemplo, permite que os leitores adivinhem o que um valor verdadeiro significa (como regra geral, nomes de variáveis booleanas devem ser sempre predicados). A palavra "blink" não está mais no nome, de modo que os leitores terão que consultar a documentação se quiserem saber por que o cursor nem sempre está visível; essa informação é menos importante.

* Um projeto que implementava um protocolo de consenso continha o seguinte código:

```java
// Valor que representa que o servidor não votou (ainda) em
// ninguém para o atual mandato de eleição.
private static final String VOTED_FOR_SENTINEL_VALUE = "null";
```

O nome para este valor indica que ele é especial, mas não diz qual é o significado especial. Um nome mais específico, como `NOT_YET_VOTED`, seria melhor.

* Uma variável chamada `result` (resultado) foi usada em um método sem valor de retorno. Esse nome tem vários problemas. Primeiro, cria a falsa impressão de que será o valor de retorno do método. Segundo, não fornece essencialmente nenhuma informação sobre o que ela realmente armazena, exceto que se trata de algum valor calculado. O nome deveria fornecer informações sobre o que o resultado realmente é, como `mergedLine` ou `totalChars`. Em métodos que de fato possuem valores de retorno, usar o nome `result` é razoável. Este nome ainda é um pouco genérico, mas os leitores podem consultar a documentação do método para entender o seu significado, e é útil saber que o valor se tornará eventualmente o valor de retorno.
* O kernel do Linux contém duas estruturas que descrevem os sockets de rede: `struct socket` e `struct sock`. Um `struct sock` contém um `struct socket` como seu primeiro elemento; na prática, é efetivamente uma subclasse de `struct socket`. Esses nomes são tão parecidos que fica difícil lembrar qual é qual. Seria melhor escolher nomes fáceis de distinguir e que esclareçam a relação entre os dois tipos, como `struct sock_base` e `struct inet_sock`.

Como todas as regras, a regra sobre a escolha de nomes precisos tem algumas exceções. Por exemplo, não há problema em usar nomes genéricos como `i` e `j` para variáveis de iteração de laços, desde que os laços abranjam apenas algumas linhas de código. Se você consegue visualizar todo o escopo de uso de uma variável, então o significado dela provavelmente ficará óbvio pelo código, de forma que você não precisará de um nome longo. Por exemplo, considere o código a seguir:

```java
for (i = 0; i < numLines; i++) {
    ...
}
```

Fica claro a partir desse código que `i` está sendo usado para iterar sobre cada uma das linhas em alguma entidade. Se o laço ficar tão longo a ponto de você não conseguir vê-lo por inteiro de uma só vez, ou se o significado da variável de iteração for mais difícil de deduzir a partir do código, então será necessário usar um nome mais descritivo.

Também é possível que um nome seja específico demais, como nesta declaração de um método que apaga um intervalo de texto:

```java
void delete(Range selection) {...}
```

O nome do argumento `selection` (seleção) é específico demais, pois sugere que o texto sendo apagado é o texto atualmente selecionado na interface do usuário. No entanto, este método pode ser invocado em qualquer intervalo de texto, estando selecionado ou não. Sendo assim, o nome do argumento deveria ser mais genérico, como `range` (intervalo).

Se você achar difícil inventar um nome para uma determinada variável que seja preciso, intuitivo e não muito longo, isso é um sinal de alerta. Isso sugere que a variável talvez não tenha uma definição ou um propósito claro. Quando isso acontecer, considere refatorações alternativas. Por exemplo, talvez você esteja tentando usar uma única variável para representar várias coisas; se for o caso, separar a representação em múltiplas variáveis pode resultar em uma definição mais simples para cada uma delas. O processo de escolha de bons nomes pode melhorar o seu design ao identificar pontos fracos.

> 🚩 **Sinal de Alerta: Dificuldade em Escolher o Nome** 🚩
>
> Se for difícil encontrar um nome simples para uma variável ou método que crie uma imagem clara do objeto subjacente, essa é uma pista de que o objeto subjacente pode não ter um design limpo.

---

**Nota do Tradutor (N.T.):**

* Termos como "bug", "sockets", "kernel", "loops" e "GUI" foram mantidos, pois são jargões técnicos amplamente consolidados no meio de desenvolvimento de software no Brasil.
* Os nomes das variáveis e métodos originais em código (`numActiveIndexlets`, `blinkStatus`, `cursorVisible`, `result`, `mergedLine`, `totalChars`, `selection`, `range`) foram preservados para manter a consistência com as práticas de programação, mas suas traduções literais foram incluídas em parênteses ou no fluxo do texto explicativo para facilitar a compreensão do leitor brasileiro.

## 14.4 Use nomes de forma consistente

A segunda propriedade importante de bons nomes é a consistência. Em qualquer programa, existem certas variáveis que são usadas repetidas vezes. Por exemplo, um sistema de arquivos manipula números de blocos repetidamente. Para cada um desses usos comuns, escolha um nome para usar com esse propósito e use o mesmo nome em todos os lugares. Por exemplo, um sistema de arquivos pode sempre usar `fileBlock` para armazenar o índice de um bloco dentro de um arquivo. A nomenclatura consistente reduz a carga cognitiva de maneira muito semelhante à reutilização de uma classe comum: uma vez que o leitor tenha visto o nome em um contexto, ele pode reutilizar seu conhecimento e fazer suposições instantaneamente ao ver o nome em um contexto diferente.

A consistência tem três requisitos: primeiro, sempre use o nome comum para o propósito determinado; segundo, nunca use o nome comum para nada além do propósito determinado; terceiro, certifique-se de que o propósito seja restrito o suficiente para que todas as variáveis com o nome tenham o mesmo comportamento. Este terceiro requisito foi violado no bug do sistema de arquivos no início do capítulo. O sistema de arquivos usou `block` para variáveis com dois comportamentos diferentes (blocos de arquivo e blocos de disco); isso levou a uma suposição falsa sobre o significado de uma variável, o que, por sua vez, resultou em um bug.

Às vezes, você precisará de várias variáveis que se referem ao mesmo tipo geral de coisa. Por exemplo, um método que copia dados de um arquivo precisará de dois números de bloco, um para a origem e outro para o destino. Quando isso acontecer, use o nome comum para cada variável, mas adicione um prefixo de distinção, como `srcFileBlock` e `dstFileBlock`.

Os loops são outra área onde a nomenclatura consistente pode ajudar. Se você usar nomes como `i` e `j` para variáveis de loop, sempre use `i` nos loops mais externos e `j` para loops aninhados. Isso permite que os leitores façam suposições instantâneas (e seguras) sobre o que está acontecendo no código quando veem um determinado nome.

## 14.5 Evite palavras extras

Cada palavra em um nome deve fornecer informações úteis; palavras que não ajudam a esclarecer o significado da variável apenas adicionam poluição visual (por exemplo, podem causar mais quebras de linha). Um erro comum é adicionar um substantivo genérico, como field (campo) ou object (objeto), a um nome, a exemplo de `fileObject`. Neste caso, a palavra `Object` provavelmente não fornece nenhuma informação útil (existem também arquivos que não são objetos?), portanto, ela deve ser omitida do nome.

Alguns estilos de codificação incluem informações de tipo nos nomes, como `filePtr` para uma variável que é um ponteiro para um objeto de arquivo. Um exemplo extremo disso é a Notação Húngara, que foi usada por muitos anos na Microsoft na programação em C. Na Notação Húngara, todo nome de variável possui um prefixo que indica seu tipo completo. Por exemplo, o nome `arru8NumberList` significa que a variável é um array de inteiros de 8 bits sem sinal. Embora eu já tenha incluído informações de tipo em nomes de variáveis no passado, eu não recomendo mais essa prática. Com as IDEs modernas, é fácil clicar no nome de uma variável e ir para a sua declaração (ou a IDE pode até mesmo exibir a informação do tipo automaticamente), logo, não há necessidade de incluir essa informação no próprio nome da variável.

Outro exemplo de palavras supérfluas é quando uma variável de instância de uma classe repete o nome da classe, como uma variável de instância `fileBlock` em uma classe chamada `File`. Deve ser óbvio pelo contexto que a variável faz parte da classe `File`, então incorporar o nome da classe no nome da variável não fornece nenhuma informação útil. Basta nomear a variável apenas como `block` (a menos que a classe contenha múltiplos blocos de tipos diferentes).

---

**Notas do Tradutor (N.T.):**

* **Notação Húngara:** Convenção de nomenclatura em programação onde o nome da variável ou função indica a sua intenção ou tipo (ex: `strNome` para uma string).
* **IDE (Integrated Development Environment):** Ambiente de Desenvolvimento Integrado, como o Visual Studio, Eclipse ou IntelliJ, amplamente chamado pela sigla em inglês no Brasil.

## 14.6 Uma opinião diferente: Guia de estilo do Go

Nem todo mundo compartilha das minhas opiniões sobre nomenclatura. Alguns dos desenvolvedores da linguagem Go argumentam que os nomes devem ser muito curtos, frequentemente tendo apenas um único caractere. Em uma apresentação sobre a escolha de nomes para Go, Andrew Gerrand afirma que "nomes longos obscurecem o que o código faz."<sup>1</sup> Ele apresenta este exemplo de código, que usa nomes de variáveis de uma única letra:

```go
func RuneCount(b []byte) int {
    i, n := 0, 0
    for i < len(b) {
        if b[i] < RuneSelf {
            i++
        } else {
            _, size := DecodeRune(b[i:])
            i += size
        }
        n++
    }
    return n
}
```

e argumenta que ele é mais legível do que a versão a seguir, que usa nomes mais longos:

```go
func RuneCount(buffer []byte) int {
    index, count := 0, 0
    for index < len(buffer) {
        if buffer[index] < RuneSelf {
            index++
        } else {
            _, size := DecodeRune(buffer[index:])
            index += size
        }
        count++
    }
    return count
}
```

Pessoalmente, não acho a segunda versão mais difícil de ler do que a primeira. Na verdade, o nome `count` dá uma pista um pouco melhor sobre o comportamento da variável do que `n`. Com a primeira versão, acabei lendo o código inteiro tentando descobrir o que `n` significa, ao passo que não senti essa necessidade com a segunda versão. Porém, se `n` for usado de forma consistente em todo o sistema para se referir a contagens (e nada mais), o nome curto provavelmente ficará claro para os outros desenvolvedores.

A cultura do Go incentiva o uso do mesmo nome curto para várias coisas diferentes: `ch` para caractere ou canal (channel), `d` para dados, diferença ou distância, e assim por diante. Para mim, nomes ambíguos como esses têm grande probabilidade de resultar em confusão e erros, assim como no exemplo do `block`.

No geral, eu argumentaria que a legibilidade deve ser determinada pelos leitores, e não pelos escritores. Se você escreve um código com nomes de variáveis curtos e as pessoas que o leem acham fácil de entender, então tudo bem. Se você começar a receber reclamações de que seu código é enigmático, deve considerar o uso de nomes mais longos (uma pesquisa na Web por "go language short names" identificará várias dessas reclamações). Da mesma forma, se eu começar a receber reclamações de que nomes de variáveis longos tornam meu código mais difícil de ler, então considerarei o uso de nomes mais curtos.

Gerrand faz um comentário com o qual concordo: "Quanto maior a distância entre a declaração de um nome e seus usos, mais longo o nome deve ser." A discussão anterior sobre o uso de variáveis de laço (loop) chamadas `i` e `j` é um exemplo dessa regra.

---

**Nota do Tradutor (N.T.):** No ecossistema Go, "Rune" refere-se a um ponto de código Unicode (representando um caractere), e "channel" é um recurso nativo de concorrência da linguagem. Na tradução acima, os termos em inglês inseridos entre parênteses têm a finalidade de situar o leitor que interage com o código-fonte original.

## 14.7 Conclusão

Nomes bem escolhidos ajudam a tornar o código mais óbvio; quando alguém se depara com a variável pela primeira vez, seu primeiro palpite sobre o comportamento dela, feito sem pensar muito, estará correto. Escolher bons nomes é um exemplo da mentalidade de investimento discutida no Capítulo 3: se você dedicar um pouco de tempo extra logo de cara para selecionar bons nomes, será mais fácil trabalhar no código no futuro. Além disso, você terá menos probabilidade de introduzir falhas ou bugs. Desenvolver a habilidade de nomeação também é um investimento. Quando você decide parar de se contentar com nomes medíocres pela primeira vez, pode achar frustrante e demorado pensar em boas opções. No entanto, conforme ganha mais experiência, você perceberá que isso se torna mais fácil; eventualmente, chegará ao ponto em que não levará quase nenhum tempo extra para escolher bons nomes, de modo que você obterá os benefícios praticamente de graça.
