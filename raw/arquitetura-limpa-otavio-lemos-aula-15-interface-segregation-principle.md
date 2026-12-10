# Aula 15 – Interface Segregation Principle (ISP)

E aí, galera, beleza? Hoje nós vamos falar um pouquinho sobre o princípio da segregação da interface, interface segregation principle, é o Windows 7.

## Uma classe OPS para três usuários

Para entender, dá uma olhada nesse diagrama. Você imagina que a gente tem aqui [uma] interface aqui chamada [OPS], e essa interface, ou pode ser uma classe, dá para entender como sendo uma classe, tem as operações op1, op2 e op3. E essas classes User1, User2, User3 são classes que usam as operações da classe OPS que a gente tem aqui.

![[arquitetura-limpa-aula-15-isp-ops-unica.png]]

E que imagina que [o] User1 dependa somente da operação [1], e o User2 dependa somente da operação 2, e o User3 dependa [da] operação três. Apesar de depender somente da operação [1], repara que ele tem uma dependência também do op2 e do op3, porque ele tá dependendo da classe. Se houver alguma alteração no op2, em uma linguagem estaticamente tipada e compilada como o Java, o que acontece? Alguma alteração no op2, eu vou ter que recompilar o User1, recompilar o OPS, obviamente, para fazer o redeploy. Isso acontece também [com o] User2 e o User3. Por exemplo, se eu altero o op sem alterar o User2, eu vou ter que fazer a recompilação e o redeploy.

Isso acontece porque, no caso, há uma violação do princípio da segregação de interface, porque e o User1 tá dependendo de coisas que ele não usa. Como o User1 usa somente a operação, ele não precisaria depender do OPS inteiro, certo?

## Segregando as interfaces

Então, a gente... o que que a gente faz para resolver isso? Daí, dá uma olhada nesse diagrama. Então, que a gente faz? A gente faz a segregação das interfaces. A gente cria interfaces, por exemplo, [U1Ops], que só tem as operações que [o] User1 depende; criar a interface U2Ops, que só tem as operações que [o User2] depende; e [a] interface U3Ops, que só tem as operações que o User3 depende.

![[arquitetura-limpa-aula-15-isp-interfaces-segregadas.png]]

Se a gente faz a segregação das interfaces, ou seja, a gente faz com que dependem somente de interface que tem operações que elas usam, elas não ficam dependendo de operações que elas não usam. A gente pode fazer isso. Inclusive, né, ter uma [classe] que tem as três operações, certo, que implementa essas três operações. Não tem problema nenhum nisso, estar na mesma classe, mas é importante o que a gente fazer a segregação das interfaces: interfaces que são utilizadas pelas classes somente com as operações que a classe precisa. As interfaces, elas não ficam inchadas, né? Não fica enfiando um monte de operação que [os que] dependem dessas interfaces não utilizam. Segrega realmente as interfaces com as operações necessárias somente para aquela classe que depende dessa interface. [Esse é o] princípio da segregação da interface.

## Na prática: quando segregar

Claro, pessoal. Então, o que que você tem que fazer, de maneira geral, né? Tem esse princípio na cabeça, fazer interface enxutas, certo, de [maneira] geral. Tá? Isso não é uma regra que você sempre vai utilizar. Você pode também, obviamente, relaxar um pouco essa regra. Por exemplo, quando você tem um repositório que tem, sei lá, três ou quatro operações, mas é só Souza 37, não tem tanto problema nesse caso, e você não vai precisar ficar criando tantas interface segregadas. Mas, de maneira geral, é bom a gente ter esse princípio na cabeça, ligado para ver se as interfaces que as nossas classes dependem não estão muito inchadas com operações que elas não precisam.

E assim, se você quer realmente seguir esse princípio estritamente, geral, é bom que, por exemplo, para você, os casos de uso dependem de interfaces com operações das quais você realmente utiliza. Você quer ser bem estrito, não é para ter operações de uma interface que seu caso [de uso] depende, por exemplo, que você não usa. E aí, nesse caso, a gente vai criar interface pequenininhos para cada caso de uso. Por exemplo, a isso é quando você realmente quer deixar o seu sistema totalmente aderente [ao] princípio da segregação de interface.

De maneira mais prática, em geral, eu não tenho feito isso, tá, pessoal? Por exemplo, quando eu tenho um repositório com três, quatro operações, e os casos de uso [usam o] repositório, mesmo que eles não utilizam todas as operações daquele repositório, de maneira geral eu não fico criando interfaces para cada caso de uso. Quando que eu acho que você tem que fazer isso? Quando [o sistema está] crescendo muito, e aí sim você tem interface muito inchadas, com operações das quais os casos [de uso] não utilizam. E aí vale a pena, sim, você segregar as interfaces realmente, deixa elas para cada caso de uso. Do sistema médio, não acho que tem tanta necessidade assim de você utilizar esse princípio de forma estrita, mas é uma opinião minha. [Se] você quer seguir o princípio da segregação de interface, é sempre bom isso: você cria interfaces, certo, para as classes que você vai precisar de operações, somente com operações que aquela classe precisa.

## ISP e arquitetura

Uma [coisa que] pode ficar errado aqui, olhando esse exemplo, é que esse princípio só [é] interessante para linguagens compiladas estaticamente tipada. Isso não é verdade, porque esse princípio se aplica mais ao... quando a gente pensa em sistemas, por exemplo, dependendo de frameworks, que podem depender, por exemplo, de banco de dados. Dá uma olhada nesse exemplo, para ficar mais claro para você entender que o princípio da segregação vale também para linguagens dinâmicas como Python.

Que, dá uma olhada: a gente dá um passo para trás e olha para as motivações [e] raízes desse princípio, do ISP, pode ver que existe interesse, uma necessidade mais profunda que tá aparecendo aqui, que é o seguinte: que, em geral, é ruim você depender de módulo que contém mais do que você precisa. Isso é altamente verdadeiro para dependência de código-fonte, como a gente mostrou, porque vão forçar recompilações desnecessárias e [redeploys]. Mas isso também é verdade em um nível muito mais alto, pensando, por exemplo, da arquitetura.

![[arquitetura-limpa-aula-15-isp-sistema-framework-banco.png]]

Então, considerando esse sistema S, o arquiteto que tá desenvolvendo [o] sistema, imagino que ele quer incluir um F no sistema, e o S, então, vai depender do F. E imagine que o F depende de um banco de dados D. Então, o S depende do quê? Depende do D. Agora, imagina [que o D] contém funcionalidades que [o F] não utiliza, e assim que o S não precisa. Mudanças nessas features no D podem forçar o redeployment do S, e também o redeployment [do F]. Pior ainda: uma falha em uma dessas features dentro do D pode causar falhas no F e, por conseguinte, falhas no S.

## Conclusão

Então, espero que tenha ficado claro o ISP, interface segregation principle. A ideia: você tem interface enxuta. E a ideia principal, né, pessoal, é que você não dependa de coisas que têm uma bagagem que você não precisa. Quando você depende de coisas que têm uma bagagem que você não precisa, você pode ter problemas que você não estava esperando. Então, por isso, é bom deixar no background, né, esse princípio da segregação da interface, e, de maneira geral, nunca você depender de interface [com] operações que você não utiliza nas suas classes. É isso. Até o próximo vídeo.
