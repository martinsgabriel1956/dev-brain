# A Arquitetura Limpa

> Tradução de "The Clean Architecture", de Robert C. Martin (Uncle Bob), publicado em 13 de agosto de 2012 no blog Clean Coder.
> Fonte original: https://blog.cleancoder.com/uncle-bob/2012/08/13/the-clean-architecture.html

---

![Diagrama da Clean Architecture](attachments/the-clean-architecture-uncle-bob-diagrama.jpg)

Nos últimos anos, vimos toda uma gama de ideias sobre a arquitetura de sistemas. Entre elas:

- [Hexagonal Architecture](http://alistair.cockburn.us/Hexagonal+architecture) (também conhecida como Ports and Adapters), de Alistair Cockburn, adotada por Steve Freeman e Nat Pryce no maravilhoso livro deles, [Growing Object Oriented Software](http://www.amazon.com/Growing-Object-Oriented-Software-Guided-Tests/dp/0321503627)
- [Onion Architecture](http://jeffreypalermo.com/blog/the-onion-architecture-part-1/), de Jeffrey Palermo
- [Screaming Architecture](http://blog.cleancoders.com/2011-09-30-Screaming-Architecture), de um post meu do ano passado
- [DCI](http://www.amazon.com/Lean-Architecture-Agile-Software-Development/dp/0470684208/), de James Coplien e Trygve Reenskaug.
- [BCE](http://www.amazon.com/Object-Oriented-Software-Engineering-Approach/dp/0201544350), de Ivar Jacobson, do livro dele *Object Oriented Software Engineering: A Use-Case Driven Approach*

Embora essas arquiteturas variem um pouco nos detalhes, elas são muito parecidas. Todas têm o mesmo objetivo, que é a separação de responsabilidades (*separation of concerns*). Todas alcançam essa separação dividindo o software em camadas. Cada uma tem pelo menos uma camada para regras de negócio e outra para interfaces.

Cada uma dessas arquiteturas produz sistemas que são:

1. **Independentes de frameworks.** A arquitetura não depende da existência de alguma biblioteca de software cheia de funcionalidades. Isso permite usar esses frameworks como ferramentas, em vez de ter que espremer o seu sistema dentro das restrições limitadas deles.
2. **Testáveis.** As regras de negócio podem ser testadas sem a UI, o banco de dados, o servidor web ou qualquer outro elemento externo.
3. **Independentes da UI.** A UI pode mudar facilmente, sem mudar o resto do sistema. Uma UI web poderia ser substituída por uma UI de console, por exemplo, sem mudar as regras de negócio.
4. **Independentes do banco de dados.** Você pode trocar Oracle ou SQL Server por Mongo, BigTable, CouchDB ou outra coisa. Suas regras de negócio não estão amarradas ao banco de dados.
5. **Independentes de qualquer agente externo.** Na verdade, suas regras de negócio simplesmente não sabem nada sobre o mundo lá fora.

O diagrama no topo deste artigo é uma tentativa de integrar todas essas arquiteturas numa única ideia acionável.

## A Regra de Dependência

Os círculos concêntricos representam diferentes áreas do software. Em geral, quanto mais para dentro você vai, mais alto nível o software se torna. Os círculos externos são mecanismos. Os círculos internos são políticas.

A regra soberana que faz essa arquitetura funcionar é **a Regra de Dependência** (*The Dependency Rule*). Essa regra diz que *dependências de código-fonte só podem apontar para dentro*. Nada num círculo interno pode saber absolutamente nada sobre algo num círculo externo. Em particular, o nome de algo declarado num círculo externo não deve ser mencionado pelo código de um círculo interno. Isso inclui funções, classes, variáveis ou qualquer outra entidade de software nomeada.

Pelo mesmo motivo, formatos de dados usados num círculo externo não devem ser usados por um círculo interno, especialmente se esses formatos são gerados por um framework num círculo externo. Não queremos que nada num círculo externo impacte os círculos internos.

## Entidades

Entidades (*Entities*) encapsulam regras de negócio de toda a *empresa* (*Enterprise wide*). Uma entidade pode ser um objeto com métodos, ou pode ser um conjunto de estruturas de dados e funções. Não importa, desde que as entidades possam ser usadas por muitas aplicações diferentes na empresa.

Se você não tem uma empresa e está escrevendo uma única aplicação, então essas entidades são os objetos de negócio da aplicação. Elas encapsulam as regras mais gerais e de mais alto nível. São as que têm menos probabilidade de mudar quando algo externo muda. Por exemplo, você não esperaria que esses objetos fossem afetados por uma mudança na navegação de páginas, ou na segurança. Nenhuma mudança operacional em qualquer aplicação específica deve afetar a camada de entidades.

## Casos de Uso

O software nesta camada contém regras de negócio *específicas da aplicação*. Ele encapsula e implementa todos os casos de uso (*use cases*) do sistema. Esses casos de uso orquestram o fluxo de dados de e para as entidades, e dirigem essas entidades a usar suas regras de negócio de toda a *empresa* para atingir os objetivos do caso de uso.

Não esperamos que mudanças nesta camada afetem as entidades. Também não esperamos que esta camada seja afetada por mudanças em externalidades como o banco de dados, a UI ou qualquer um dos frameworks comuns. Esta camada está isolada dessas preocupações.

Esperamos, no entanto, que mudanças na operação da aplicação *afetem* os casos de uso e, portanto, o software nesta camada. Se os detalhes de um caso de uso mudarem, então algum código nesta camada certamente será afetado.

## Adaptadores de Interface

O software nesta camada é um conjunto de adaptadores que convertem dados do formato mais conveniente para os casos de uso e entidades para o formato mais conveniente para algum agente externo, como o banco de dados ou a web. É esta camada, por exemplo, que vai conter inteiramente a arquitetura MVC de uma GUI. Os Presenters, Views e Controllers pertencem todos a ela. Os models provavelmente são só estruturas de dados que são passadas dos controllers para os casos de uso, e depois de volta dos casos de uso para os presenters e views.

Da mesma forma, os dados são convertidos, nesta camada, da forma mais conveniente para entidades e casos de uso para a forma mais conveniente para qualquer framework de persistência que esteja sendo usado, ou seja, o banco de dados. Nenhum código para dentro deste círculo deve saber absolutamente nada sobre o banco de dados. Se o banco de dados for um banco SQL, então todo o SQL deve ficar restrito a esta camada, e em particular às partes desta camada que têm a ver com o banco de dados.

Também nesta camada fica qualquer outro adaptador necessário para converter dados de alguma forma externa, como um serviço externo, para a forma interna usada pelos casos de uso e entidades.

## Frameworks e Drivers.

A camada mais externa é geralmente composta de frameworks e ferramentas como o banco de dados, o framework web etc. Em geral, você não escreve muito código nesta camada, além de código de cola (*glue code*) que se comunica com o próximo círculo para dentro.

Esta camada é onde vão todos os detalhes. A web é um detalhe. O banco de dados é um detalhe. Mantemos essas coisas do lado de fora, onde podem causar pouco estrago.

## Só Quatro Círculos?

Não, os círculos são esquemáticos. Você pode descobrir que precisa de mais do que só esses quatro. Não existe regra que diga que você sempre precisa ter só esses quatro. No entanto, a Regra de Dependência sempre se aplica. Dependências de código-fonte sempre apontam para dentro. À medida que você vai para dentro, o nível de abstração aumenta. O círculo mais externo é detalhe concreto de baixo nível. À medida que você vai para dentro, o software fica mais abstrato e encapsula políticas de nível mais alto. O círculo mais interno é o mais geral.

## Cruzando fronteiras.

No canto inferior direito do diagrama há um exemplo de como cruzamos as fronteiras dos círculos. Ele mostra os Controllers e Presenters se comunicando com os Casos de Uso na camada seguinte. Repare no fluxo de controle. Ele começa no controller, passa pelo caso de uso e termina executando no presenter. Repare também nas dependências de código-fonte. Cada uma delas aponta para dentro, em direção aos casos de uso.

Normalmente resolvemos essa aparente contradição usando o [Princípio da Inversão de Dependência](http://en.wikipedia.org/wiki/Dependency_inversion_principle) (*Dependency Inversion Principle*). Numa linguagem como Java, por exemplo, organizaríamos interfaces e relações de herança de modo que as dependências de código-fonte se oponham ao fluxo de controle exatamente nos pontos certos ao longo da fronteira.

Por exemplo, considere que o caso de uso precisa chamar o presenter. No entanto, essa chamada não pode ser direta, porque isso violaria a Regra de Dependência: nenhum nome de um círculo externo pode ser mencionado por um círculo interno. Então fazemos o caso de uso chamar uma interface (mostrada aqui como *Use Case Output Port*) no círculo interno, e fazemos o presenter no círculo externo implementá-la.

A mesma técnica é usada para cruzar todas as fronteiras nas arquiteturas. Tiramos proveito do polimorfismo dinâmico para criar dependências de código-fonte que se opõem ao fluxo de controle, de modo a podermos obedecer à Regra de Dependência não importa em que direção o fluxo de controle esteja indo.

## Que dados cruzam as fronteiras.

Tipicamente, os dados que cruzam as fronteiras são estruturas de dados simples. Você pode usar structs básicos ou simples objetos de transferência de dados (*Data Transfer Objects*), se quiser. Ou os dados podem ser simplesmente argumentos em chamadas de função. Ou você pode empacotá-los num hashmap, ou construí-los num objeto. O importante é que estruturas de dados isoladas e simples sejam passadas através das fronteiras. Não queremos trapacear e passar Entidades ou linhas do banco de dados. Não queremos que as estruturas de dados tenham qualquer tipo de dependência que viole a Regra de Dependência.

Por exemplo, muitos frameworks de banco de dados retornam um formato de dados conveniente em resposta a uma consulta. Poderíamos chamar isso de *RowStructure*. Não queremos passar essa estrutura de linha para dentro através de uma fronteira. Isso violaria a Regra de Dependência, porque forçaria um círculo interno a saber algo sobre um círculo externo.

Então, quando passamos dados através de uma fronteira, é sempre na forma mais conveniente para o círculo interno.

## Conclusão

Seguir essas regras simples não é difícil, e vai te poupar muita dor de cabeça daqui para a frente. Separando o software em camadas e obedecendo à Regra de Dependência, você vai criar um sistema intrinsecamente testável, com todos os benefícios que isso implica. Quando qualquer uma das partes externas do sistema ficar obsoleta, como o banco de dados ou o framework web, você pode substituir esses elementos obsoletos com um mínimo de complicação.
