# Aula 12 – Single Responsibility Principle (SRP)

E aí, galera, beleza? Nós vamos falar um pouquinho sobre o single responsibility principle, o S lá do SOLID, que é também chamado de SRP, a sigla, então, do single responsibility principle, SRP. Então, provavelmente esse é um dos princípios menos entendidos, apesar de ser um dos mais famosos. Talvez porque o nome dele é um pouco mais linda, hein? Não é um pouco confuso, porque é o seguinte: quando você pensa em princípio da responsabilidade única, você pensa, por exemplo, que uma função só tem que ter uma única responsabilidade, tem que implementar apenas uma coisa, estender com coesão. E o SRP com coesão, mas não quer dizer que o seu módulo vai implementar apenas uma função, certo? Módulo pode implementar mais de uma função.

Essa ideia de implementar apenas uma função, ela é válida, só que ela é aplicada em nível de função mesmo. Então, cada função, ela tem que implementar apenas uma coisa. Em geral a gente refatora: quando uma função é muito grande, a gente pode refatorar e criar duas funções, cada uma implementando uma coisa, para a gente ter uma função implementando duas coisas diferentes, por exemplo. Mas o SRP não é exatamente isso, porque ele se aplica a um módulo, uma classe de dados e funções, eu estou com a mente.

## Uma razão para mudar, um ator

O SRP já foi definido da seguinte forma, né? Um módulo tem que ter uma razão, e apenas uma razão, para mudar. A gente muda o sistema por causa da necessidade de alguma pessoa, de alguns usuário ou stakeholders. Então, essa razão para mudar, a razão única para mudar, na verdade tem a ver com uma pessoa, usuário ou stakeholders do sistema. Então, SRP poderia ser reescrito da seguinte forma: o módulo deve ser responsável para um, e somente um, usuário ou stakeholders.

Ser responsável tem a ver com responder para. Então, o módulo, ele tem que responder para somente um grupo de usuários ou stakeholders. E, de maneira geral, que a gente fala usuário, [não] quer dizer uma pessoa só, mas um grupo de usuários que tem o mesmo interesse no sistema. Em vez de falar o usuário, stakeholders, a gente pode usar o termo ator, que eu acho que é mais preciso nesse caso. Então, escrevendo, né, o SRP da melhor forma possível, ficaria assim: um módulo deve ser responsável por um, e somente um, ator.

## O exemplo da folha de pagamento

Então, [a] melhor forma de entender esse tipo de princípio é um exemplo. Eu vou te mostrar o que é colocado lá no livro Clean Architecture, do Robert Martin. Dá uma olhada.

Então, imagina um sistema de folha de pagamento que tem essa seguinte classe, classe empregado, né, com três métodos: para calcular o pagamento, né, o salário do empregado; para relatar o número de horas do empregado, que o empregado trabalhou; e para salvar o empregado no [banco].

![[arquitetura-limpa-aula-12-srp-employee-tres-atores.png]]

Se ela viola o princípio da responsabilidade única, né, o SRP, porque esses 3 métodos são responsáveis a três diferentes, e tem diferentes ator sistema. O método de calcular o salário é especificado pelo departamento de contabilidade, que reporta ao CFO, chief financial officer. [O] de relatar, o reportHours, [é] especificado e usado pelo departamento de recursos humanos, que reporta ao COO, chief operating officer. E o método save, né, para salvar, [é] especificado pelos administradores do banco de dados, pelos clientes, que reportam ao CTO, chief technology officer. Eu... colocando esses 3 métodos num, num único arquivo de código-fonte, nessa classe, os desenvolvedores acoplaram esses atores uns aos outros.

Esse tipo de acoplamento pode causar o seguinte problema: que ações se estou do time do CFO, financeiro, afetem algo relacionado e do qual depende a equipe do COO, ou é equipe de recursos humanos. Por exemplo, vamos supor que o método calculatePay, é que o salário, porque essa função tem a função reportHours compartilham um algoritmo comum para calcular as horas comum de trabalho, que não sejam horas extra. E os desenvolvedores, que tem cuidado para não duplicar o código, coloquem esse algoritmo [n]uma função chamada regularHours.

![[arquitetura-limpa-aula-12-srp-regular-hours-compartilhado.png]]

Agora, suponha que o time do CFO decide que a maneira com que essas horas serão calculadas [tem] que ser alterada. Em contraste, o time do COO, recursos humanos, não quer essa alteração, porque eles utilizam essas horas para um propósito diferente. [O] desenvolvedor é chamado, então, [para] realizar essa alteração e vê a função regularHours sendo chamada pelo método calculatePay. Infelizmente, o desenvolvedor não percebe que essa função também é [chamada] pela função reportHours. O desenvolvedor faz a mudança e a testa com cuidado. O time do CFO valida [a] alteração e vê que a função nova funciona como deveria, e o sistema [é] colocado em produção. É claro que o time do COO não vai saber o que tá acontecendo com o pessoal do RH. Continua usando os relatórios gerados pelo reportHours, só que agora esse reportHours contém [dados] incorretos, porque a função regularHours foi alterada. Eventualmente o problema é descoberto, o COO fica p da vida, porque esse dado incorreto o custou um grande de milhões de verdade.

Tem que sempre ver esse tipo de coisa que acontece é porque a gente coloca código que responde a diferentes times no mesmo local. Quando o SRP diz que nós devemos separar código [de] que diferentes atores dependem.

Um outro sintoma também que a gente está ferindo [o] SRP é quando as mudanças que são realizadas por diferentes equipes nos mesmos locais de código geram merge. Lá daquele sistema, que é alterar o esquema da base de dados do empregado, que a equipe dele faz o checkout, vai alterar lá a classe empregado. [A] equipe de RH [vai] mudar alguma coisa lá no reportHours, e como eles alteram o mesmo código-fonte, é isso aí, gera conflito. Esse conflito ocorre porque a gente deixou o código junto que deveria ser separado, que respondem a diferentes atores.

## Soluções

Como que a gente resolve esse problema? Como que a gente faria um modelo orientado a objetos, no caso, lá daquela classe Employee, que segue o SRP? Dá uma olhada: se tem várias soluções para o problema. Cada uma dessas soluções move as funções [para] diferentes classes.

Seu primeiro solução poderia ser essa daqui, seria a mais óbvia: a ideia [é] separar os dados das funções. Três classes que ficam com as funções compartilham com o acesso aos dados do empregado, EmployeeData, uma estrutura de dados simples, sem métodos. Cada classe tem o código-fonte necessário para aquela função particular. As três classes não são permitidas ter conhecimento sobre as outras classes, e dessa forma nenhuma duplicação acidental.

![[arquitetura-limpa-aula-12-srp-classes-separadas-employee-data.png]]

É a parte ruim dessa solução é que os desenvolvedores agora têm três classes que eles têm que instanciar e gerenciar. Uma solução comum para esse dilema é usar o padrão de projeto fachada, que é mostrar a ideia. É a seguinte: o EmployeeFacade tem bem pouco código, parece que não sabe dele é instanciar e delegar as classes que contém as funções para realizar as funções.

Existe uma outra solução, que é o seguinte: você colocar as regras de negócio mais importante perto dos dados. Isso pode ser feito assim: colocando o calculatePay, por exemplo, que pode ser considerado são mais importantes, dentro da classe Employee, e a classe Employee também vai conter os dados do empregado, que usa a mesma classe como uma fachada para as funções menos importantes.

[Uma] objeção que a gente pode pensar que é que essas soluções [são classes] que vão ter somente uma função. Isso não é verdade, né? Essas funções aqui são as funções públicas, são a interface dessas classes. [O] número de funções necessárias para calcular salário, relatório ou salvar dados [é] provavelmente muito maior. Em cada caso, identifique cada uma daquelas classes. Tenho muitos métodos privados. Cada uma dessas classes que contém essa família de métodos é um escopo. Fora desse escopo, ninguém sabe que esses membros privados dessa família existem.

## Conclusão

Esse é o single responsibility principle. Espero que você tenha entendido melhor [esse] princípio SOLID, que é tão importante para os modelos, [em] particular no domínio, e também nas outras camadas da nossa aplicação. É bom saber também que o SRP, ele aparece [a] nível de componente e depois [a] nível arquitetural. [A gente] vai falar sobre isso também mais para frente. Te vejo no próximo vídeo.
