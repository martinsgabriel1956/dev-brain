# Capítulo 21 — Decida o que importa

Um dos elementos mais importantes de um bom design de software é separar o que importa do que não importa. Estruture os sistemas de software em torno das coisas que importam. Para as coisas que não importam tanto, tente minimizar seu impacto no resto do sistema. Coisas que importam devem ser enfatizadas e tornadas mais óbvias; coisas que não importam devem ser ocultadas o máximo possível.

Muitas das ideias nos capítulos anteriores têm em sua essência a noção de separar o que importa do que não importa. Por exemplo, é isso que fazemos ao projetar abstrações. A interface de um módulo reflete o que importa para os usuários daquele módulo; coisas que não importam para os usuários do módulo devem ser ocultadas na implementação, onde ficam menos óbvias. Ao escolher o nome de uma variável, o objetivo é escolher algumas palavras que transmitam o máximo de informação possível sobre a variável e usá-las no nome; esses são os aspectos da variável que mais importam. Se o desempenho realmente importa para um módulo, então o design do módulo deve ser estruturado em torno do alcance das metas de desempenho; no exemplo da Seção 20.4, isso significou encontrar um design em que o caminho crítico de desempenho tivesse o menor número possível de chamadas de método e verificações de casos especiais, mantendo-se, ainda assim, limpo, simples e óbvio.

## 21.1 Como decidir o que realmente importa?

Às vezes, os aspectos importantes são impostos como restrições externas ao sistema, como o desempenho discutido na Seção 20.4. Na maioria das vezes, porém, cabe ao próprio desenvolvedor determinar o que importa. Mesmo quando existem restrições externas, cabe a ele descobrir o que é mais relevante para atendê-las.

Para decidir o que importa, busque pontos de alavancagem — situações em que a solução de um problema permite resolver vários outros, ou onde compreender uma única informação facilita o entendimento de muitas outras coisas. Por exemplo, na discussão sobre como armazenar texto na Seção 6.2, uma interface de uso geral para inserir e excluir intervalos de caracteres pôde ser usada para resolver diversos problemas, enquanto métodos específicos como o `backspace` resolviam apenas um único caso. A interface de uso geral proporcionou mais alavancagem. No nível da interface da classe de texto, não fazia diferença se ela estava sendo chamada em resposta à tecla backspace; tudo o que importava era que determinado trecho de texto precisava ser excluído. Uma invariante é outro exemplo de ponto de alavancagem: assim que você conhece a invariante de uma variável ou estrutura, passa a ser capaz de prever como ela se comportará em diversas situações diferentes.

É mais fácil determinar o que é mais importante quando se tem múltiplas opções de escolha. Por exemplo, ao escolher o nome de uma variável, faça uma lista mental de palavras relacionadas a ela e, em seguida, selecione as poucas palavras que transmitam a maior quantidade de informação. Use essas palavras para compor o nome da variável. Esse é um exemplo do princípio de "projetar duas vezes" (design it twice).

Às vezes, pode não ser evidente quais aspectos são os mais importantes; isso costuma ser especialmente desafiador para desenvolvedores iniciantes, que ainda têm pouca experiência. Nessas situações, recomendo criar uma hipótese: "Acredito que o mais importante seja isso". Em seguida, assuma essa hipótese como premissa, construa o sistema com base nela e observe o resultado. Se a sua hipótese estiver correta, reflita sobre os motivos que a tornaram certa e quais pistas estavam presentes que você poderá aproveitar no futuro. Se a hipótese estiver errada, não tem problema: analise por que ela se provou equivocada e se havia indícios que poderiam ter sido usados para evitar aquela escolha. De qualquer forma, você aprenderá com a experiência e, aos poucos, passará a tomar decisões cada vez melhores.

## 21.2 Minimize o que importa

Tente fazer com que o mínimo de coisas importe: isso resultará em sistemas mais simples. Por exemplo, tente minimizar a quantidade de parâmetros que precisam ser definidos para construir um objeto, ou forneça valores padrão (default) que reflitam os casos de uso mais comuns. Para as coisas que realmente importam, tente minimizar a quantidade de lugares onde elas importam. Informações ocultadas dentro de um módulo não importam para o código fora desse módulo. Se uma exceção pode ser tratada inteiramente em um nível mais baixo do sistema, então ela não importa para o restante dele. Se um parâmetro de configuração pode ser calculado automaticamente com base no comportamento do sistema (em vez de expô-lo para que um administrador o escolha manualmente), ele deixará de importar para os administradores.

## 21.3 Como enfatizar o que realmente importa

Depois de identificar o que realmente importa, você deve enfatizar esses pontos no design. Uma forma de enfatizar é por meio do destaque: as coisas importantes devem aparecer em locais onde tenham maior probabilidade de serem vistas, como na documentação de interfaces, em nomes ou nos parâmetros de métodos muito utilizados. Outra maneira de enfatizar é por meio da repetição: ideias-chave aparecem repetidamente. Uma terceira forma de enfatizar é por meio da centralidade. As coisas mais importantes devem estar no núcleo do sistema, onde determinam a estrutura de tudo ao seu redor. Um exemplo é a interface para device drivers (drivers de dispositivos) em sistemas operacionais; essa é uma ideia central porque centenas ou milhares de drivers dependerão dela.

É claro que o inverso também é verdadeiro: se uma ideia tem maior probabilidade de ser vista, se aparece repetidamente ou se afeta a estrutura do sistema de maneira significativa, então essa ideia importa.

Da mesma forma, o que não importa deve ser minimizado. Esses elementos devem ser ocultados o máximo possível, não devem ser encontrados com frequência e não devem afetar a estrutura do sistema.

## 21.4 Erros

Ao decidir o que realmente importa, existem dois tipos de erros que você pode cometer. O primeiro erro é tratar coisas demais como importantes. Quando isso acontece, elementos sem importância poluem o design, adicionando complexidade e aumentando a carga cognitiva. Um exemplo disso são métodos com argumentos irrelevantes para a maioria de quem os chama. Outro exemplo é a interface de E/S (I/O) do Java discutida na página 26: ela forçou os desenvolvedores a estarem cientes da distinção entre E/S com e sem buffer, embora essa distinção quase nunca seja importante (os desenvolvedores quase sempre querem buffering e não querem perder tempo solicitando isso explicitamente). Classes rasas (*shallow classes*) são frequentemente o resultado de se tratar coisas demais como importantes.

O segundo tipo de erro é não reconhecer que algo é importante. Esse erro leva a situações em que informações importantes ficam ocultas, ou funcionalidades essenciais não estão disponíveis, fazendo com que os desenvolvedores precisem recriá-las continuamente. Esse tipo de erro prejudica a produtividade do desenvolvedor e gera incógnitas desconhecidas (*unknown unknowns*).

---

**Notas do Tradutor (N.T.):**

* *Carga cognitiva (cognitive load):* Termo amplamente consagrado no design de software e psicologia cognitiva que se refere à quantidade de esforço mental exigido para compreender e processar informações.
* *Classes rasas (shallow classes):* Conceito central do livro onde uma classe tem uma interface proporcionalmente grande para pouca funcionalidade/complexidade oculta (o oposto de *deep classes* ou "classes profundas").
* *Incógnitas desconhecidas (unknown unknowns):* Expressão técnica/filosófica que descreve riscos ou problemas que o desenvolvedor sequer tem consciência de que existem ou de que precisa procurar saber sobre eles.

## 21.5 Pensando de forma mais ampla

A ideia de focar no que é mais importante se aplica a outras áreas além do design de software. Ela também é fundamental na redação técnica: a melhor maneira de tornar um documento fácil de ler é identificar alguns conceitos-chave logo no início e estruturar o restante do texto em torno deles. Ao discutir os detalhes de um sistema, relacioná-los de volta a esses conceitos gerais ajuda bastante.

Focar no que realmente importa também é uma excelente filosofia de vida: identifique as poucas coisas que têm mais valor para você e tente dedicar o máximo possível da sua energia a elas. Não desperdice todo o seu tempo com coisas que você não considera importantes ou gratificantes.

A expressão “bom gosto” descreve a capacidade de discernir o que é importante daquilo que não é. Ter bom gosto é uma parte essencial para se tornar um bom designer de software.
