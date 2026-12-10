# Aula 14 – Liskov Substitution Principle (LSP)

E aí, galera, beleza? Hoje eu vou falar um pouquinho do princípio L lá do SOLID, Liskov substitution principle. Definiu esse princípio de substituição em 1988, que curiosamente divertido definiu o open closed principle. Vamos dar uma olhada aqui como definiu esse princípio de substituição. Dá uma olhada.

![[arquitetura-limpa-aula-14-lsp-definicao-liskov-1988.png]]

Então, o princípio funciona mais ou menos assim. [O] que [se quer] aqui é algo como a seguinte propriedade de substituição. Imagina, então, que esse S aqui é o tipo candidato a ser subtipo de T. Quando que o S vai ser subtipo de T? Se para cada objeto o1 [do] tipo S, que é o subtipo, existe um objeto o2 do tipo T, tal que para todos os programas P definidos em termos de T, que é o supertipo, o comportamento de P não é modificado quando o1 é substituído por o2. Então, assim, quando isso acontece, o S é um subtipo de T. Ou seja, a gente tem que poder substituir qualquer objeto do tipo T por objeto do tipo S. Se isso for verdade, o S é um subtipo de T. Se isso não for verdade, o S não é subtipo de T, ou seja, a gente está [ferindo] o princípio da substituição de Liskov principle.

É meio difícil de entender somente olhando para definição. Para a gente entender bem, em se política de alguns exemplos aqui. Falar em termos de programação orientada a objetos mesmo, termos de objetos, e depois a gente vai falar em termos de arquitetura, certo, [que é] mais importante para gente aqui nesse curso. Os exemplos que alguns... Os mesmos exemplos utilizados pelo Robert Martin no livro Clean Architecture.

## Herança: licenças e o quadrado

Os dois primeiros exemplos que a gente vai ver se referem ao uso do princípio da substituição de Liskov aplicados para a herança, que é o que em geral se utiliza na literatura. Então, na literatura, em geral, se fala sobre o princípio da substituição de Liskov quando se fala sobre herança.

E o bom, tô no caso aqui, esse é um modelo não falasse classe. Segue o princípio da substituição de Liskov. Eu vou imaginar que que esse Billing é uma aplicação que vai fazer a cobrança, e esse lá, esse aqui é uma licença, e o calcFee é o cálculo da taxa, certo, que apaga por essa licença. E existem dois tipos de licença: pessoal e a licença business, ou de empresa.

![[arquitetura-limpa-aula-14-lsp-billing-license.png]]

Isso aqui eu imagino que o Uncle Bob colocou porque é parte de uma aplicação do Clean Coders. Trouxe entrar lá, o Clean Coders é um site do Bob [que] vende algumas videoaulas, e nessas videoaulas você pode comprar uma licença pessoal, na qual tem acesso a uma pessoa só, e tem acesso para empresa, certo? E obviamente que [os] acessos têm preços diferentes, certo? Então, o que acontece aqui? Por que que isso segue o princípio da substituição de Liskov? Porque pro Billing tanto faz se você tá usando PersonalLicense ou BusinessLicense, porque os dois contêm um método calcFee, e ele só vai chamar esse calcFee. É um pouco importa para ele qual algoritmo que está sendo utilizado. Então, nesse caso, o modelo tá seguindo o princípio da substituição de Liskov, ou seja, esses dois tipos aqui são substituíveis pelo tipo pai aqui, pelo tipo da interface License.

Agora, esse outro exemplo aqui, ele fere o princípio da substituição de Liskov. É o exemplo que é mais utilizado para exemplo o LSP, o Liskov substitution principle. Que acontece: você tem uma classe usuário, e essa classe usuário utiliza um retângulo, a uma classe Rectangle. E aqui quem modelou, né, colocou a classe Square, quadrado, como herdando de retângulo.

![[arquitetura-limpa-aula-14-lsp-quadrado-retangulo.png]]

Que eu tenho que pensar nos matemáticos, menos... A gente pode dizer realmente que um quadrado é um retângulo, mas em termos de programação orientada a objetos isso aqui não vale, porque, porque a altura e o comprimento de um retângulo independentemente no tablet. Pode alterar altura, que a gente pode alterar o comprimento do retângulo sem problemas. Agora, no caso do quadrado, o quadrado tem que ter altura e comprimento sempre iguais, certo? Então a gente não pode substituir qualquer retângulo por um quadrado. Então o quadrado não é um subtipo apropriado [de] retângulo.

Retângulo, o que acontece? Você pode setar o W aqui, é o tamanho dos lados de baixo e de cima, e o setH, que é altura, é o tamanho dos lados esquerdo e direito. Então esses lados você pode mudar independentemente. Agora, no caso do quadrado, não: se você mudar o lado de baixo ou sua altura, você vai ter que mudar os outros lados, certo? Que ele tem que ter sempre o mesmo valor.

![[arquitetura-limpa-aula-14-lsp-assert-area.png]]

Então, se a gente pensar que nesse código que tá dentro da classe usuário, certo, aqui, bicho, pode colocar um retângulo ou quadrado, certo? Porque se colocar um quadrado, quando a gente mudar o H, ele vai tá mudando também o W, certo? E o assert aqui vai falhar. Ou seja, um retângulo não é substituído por um quadrado, e portanto esse modelo fere o princípio da substituição de Liskov.

Acho que ficou claro, né? A ideia: você substituir objetos do tipo da classe pai para objetos do tipo da classe filha. Se não pode ocorrer em algum lugar, quer dizer que o tipo pai não é substituível [pelo] tipo filho. Então o tipo de baixo não é o subtipo apropriado para o tipo de cima.

## LSP e arquitetura: o agregador de táxis

Agora a gente vai ver esse princípio de uma maneira mais geral, aplicado à arquitetura. Que o que acontece: esse princípio foi evoluindo. No começo utilizava-se ele só para pensar na hierarquia de herança [de] um programa orientado a objetos. Aí ele foi evoluindo e hoje em dia ele se aplica também à arquitetura, em termos de qualquer tipo de interface. Pode ser interface do tipo de Java, né, com várias classes implementando a mesma interface; pode ser várias classes de Ruby que contêm métodos que compartilham a mesma [assinatura]; ou pode ser um conjunto de serviços que respondem à mesma interface REST. Em todas essas situações, o princípio LSP vale, porque existem usuários que dependem dessa [interface] bem definida e das implementações essa interface poderem ser substituídas.

E vamos dar uma olhada no exemplo no qual esse princípio é violado, [para] a gente ver como ele afeta a arquitetura dos sistemas. Dá uma olhada. Tu imagina que a gente tá trabalhando no agregador para vários serviços de envio de táxi. Então são várias empresas de táxi, [e a gente está] trabalhando numa aplicação web, agregador desses vários serviços de táxi. E aí os clientes que usam o nosso website para encontrar o táxi mais apropriado para eles não estão se importando que tipo de empresa tá mandando o táxi. Simplesmente entram lá e pedem um táxi. Uma vez que o cliente toma uma decisão, nosso sistema manda um táxi escolhido utilizando um serviço RESTful.

Agora, assuma que a [URI] desse serviço de envio, o REST, é parte da informação que está com o banco de dados do driver, do motorista. Quando o sistema escolhe o motorista apropriado para o cliente, ele vai pegar aquela URI da base de [dados], o registro do motorista, e aí que utiliza essa URI para chamar esse motorista. Então, imagina que, para a gente chamar o motorista Bob, a gente tem que colocar purplecab.com/driver/Bob. E aí o sistema vai, então, concatenar a informação do envio a essa URI e mandar um PUT dessa forma aqui. Vai ser purplecab.com/driver/Bob, vai colocar o pickupAddress, que o endereço que o cliente está, a hora que é para pegar o cliente e o destino, que é para onde [ele vai].

![[arquitetura-limpa-aula-14-lsp-uri-purplecab.png]]

O que significa que todos os serviços de envio de táxi, para todas as diferentes empresas, têm que se conformar à mesma interface REST. Eles têm que tratar o pickupAddress e destination de forma idêntica. Que o seguinte: pode entender como se fosse uma interface, certo, que contém esses parâmetros, que devem ser utilizados dessa forma.

Aí mano, que eu volto, coloca uma situação interessante: a imagina que a empresa de táxi Acme contratou alguns programadores que não leram a especificação dessa interface [com] cuidado. Em vez de colocar destination lá, aquele campo destino, eles abreviaram para dest. E [o] problema é que essa empresa é a maior empresa da área, e a gente não quer ficar sem eles como clientes. Aviamentos que no nosso código a gente teria que criar um caso especial, ou seja, quando for aqui, ele tem que construir a nossa URI de forma diferente. Mas se desse mês, a forma mais fácil de fazer isso seria colocar no código um if lá e, quando o dispatch começa com acme.com, ele vai construir [a] URL utilizando dest em vez de destination.

Mas é claro que nenhum arquiteto de software que se preze faria isso e deixaria esse tipo de código dentro do nosso sistema. Eu quero essa... aqui dentro do código cria uma oportunidade para todos os tipos de erros misteriosos e horríveis, sem mencionar problemas de segurança. Por exemplo, imagina que a empresa Acme se juntasse com a empresa e eles não tivessem website separados, mas se unificasse todos os sistemas das empresas. Ele já tem que colocar um outro existente, né, daqui, para saber se é no caso corpo também, é umas. O melhor seria usar uma espécie de tabela como essa aqui. Na verdade, veio um módulo para criar o comando de dispatch do táxi, que era dirigido por uma base de dados de configuração da chave aqui, é dessa forma.

Então, nosso arquiteto teria que adicionar um mecanismo complexo para lidar com o fato de que as interfaces dos serviços RESTful não são todas umas substituídas pelas outras. Então, reparo aqui: quando você viola o princípio da substituição de Liskov [a] nível [de] arquitetura, se cria todo tipo de problema.

## Conclusão

Quando a gente pensa [em] interface do tipo REST, como é esse exemplo aí que eu mostrei para vocês... Eu espero que tenha ficado mais claro o Liskov substitution principle, principalmente aplicado para arquitetura. Tem que saber de vale para guiar hierarquia de classes, vai virar um princípio muito mais generalizável, [que] se aplica a qualquer tipo de interface e também à arquitetura dos sistemas. Te vejo no próximo vídeo.
