# Aula 8 – Dublês de Teste

Nós vamos falar um pouquinho sobre dublês de teste. Martin Fowler escreveu um artigo que se chama Mocks Aren't Stubs, ele fala sobre diferentes dublês de teste. Os dublês de teste são implementações falsas, fake, que a gente utiliza para fazer teste de unidade.

Existem diferentes tipos de dublê de teste. Foi introduzido pelo Gerard Meszaros, instalar no livro xUnit Test Patterns, escrivão calhamaço gigantesco, uma espécie de catálogo de padrões de teste de unidade, e vale a pena dar uma olhada nesse livro para consultas. Difícil você lê significa barrado, que é muito grande, mas é um bom livro para consulta.

## O exemplo do armazém

Que eu, Martin Fowler, é, começa com exemplo de teste mais comum, certo? Então, teste aqui escrito em Java, mas sei que é aplicado para qualquer outro tipo de framework ou tecnologia. Eu te ligo basicamente: essa aplicação seria uma aplicação onde você tem um armazém, esse Warehouse aqui, e você quer fazer pedidos, certo? Você quer vender coisas que estão armazenadas neste armazém. Ele adiciona então a garrafa de whisky na Zen e 25 garrafas desse tipo de whisky no armazém. Aí ele verifica então que a ordem é completa, que existe, né, a quantia suficiente de garrafas para serem vendidas.

## O mesmo teste com mocks

Depois de descrever o teste, então o Martin Fowler passa a descrever como que seria o mesmo teste usando [mocks], certo? Então ele queria que essa classe que chama `OrderInteractionTester`. Então é um teste da interação, certo, da ordem, na classe de ordem de venda, com a classe de armazém. Só que agora, o que acontece? Ele vai mockar o armazém, certo? Porque o que acontece: às vezes esse armazém depende de banco de dados, depende de configurações complexas que você não quer se preocupar, certo? Aqui, a gente tá mais preocupado com o teste da classe ordem, certo?

Então ele vai mockar o armazém, certo? Aqui ele faz todas as as partes de um teste quando se mocka, né? Quando se faz um mock. Então a parte é uma configuração de dados, certo? Então ele cria a classe ordem com 50 garrafas de Talisker, que depois ele [cria] o mock do armazém. E aqui então ele faz o setup, a configuração das expectativas no mock. Então aqui são as expectativas de como a minha classe ordem vai interagir com a classe armazém, certo?

Então o armazém do mock espera que o método `hasInventory` seja chamado uma vez com esses parâmetros, com Talisker whisky aqui e a quantidade de 50. Vai passar esses dois parâmetros aqui pro `hasInventory`. E aqui a gente vai mockar então o retorno, certo? Então marretão retorno, retorno vai ser true, certo? Então a gente tá testando a situação em que há itens suficientes no armazém, certo, um toque, né? Então ele vai esperar que seja chamado `hasInventory` em uma vez, e o método `remove`, né, para que seja removido do armazém aquela quantidade que vai ser vendido. Então ele vai chamar também `remove` com o Talisker e 50 garrafas, depois da chamada então do `hasInventory`, tá?

Então aqui, o que que a gente faz? A gente configura como que é a interação entre a classe ordem [e] a classe Warehouse, do armazém. Depois a gente faz então a parte do exercício, certo, que é o método mesmo que a gente está testando, que contém comportamento que a gente tá testando. E, em vez de passar o armazém, se eu passo um mock do armazém. Então chama o método `fill` passando o mock do armazém. E depois então tem a parte de verificação, que, quando a gente tá usando o mock, no caso aqui, do jeito que é feito em Java, com suplemento de Mockito Java, você tem que fazer a verificação do mock, certo? Então ele vai fazer a verificação para ver se as expectativas são realizadas, e depois ele faz [a] assertiva meu caso de teste. Então esse teste aqui é para a situação em que há quantidade suficiente no estoque.

Depois tem outro teste, que é para ver se a interação é correta quando não tem suficiente no estoque, certo? Então aqui ele tá fazendo o mesmo teste lá, fazendo a ordem com 51 garrafas, não é isso? Porque só tem 50 lá. Então aqui a mesma expectativa, né, do `hasInventory`, e aqui não importa os argumentos que você passados, e a gente tá mockando o retorno para falso, certo? Então não tem estoque nesse caso. E aí faz a mesma coisa, né? Chama o `fill` com o mock [do] Warehouse e verifica se a ordem não é realizada, certo? Ordem de venda não é realizado, o `assertFalse`. Exemplo de mock.

## Os cinco tipos de dublê do Meszaros

Mas o Meszaros, então, existe outros tipos de dublê, ele chamou de [test] double, que tem a ver realmente com os [dublês] dos filmes lá, que fazem as vezes os atores reais. De teste, eles fazem as vezes as unidades. Agora, existem vários tipos de [dublê de] teste conforme o tipo de verificação que é feita e o tipo de implementação que é utilizada nesse dublê.

Vamos ver os tipos de dublê definidos pelo Meszaros e descritos lá no artigo do Martin Fowler. Meszaros define cinco tipos de dublês de teste. Primeiro deles é o dummy. Objetos que [são] os objetos que são passados como parâmetro, mas nunca realmente utilizados. Geralmente eles são utilizados somente para preencher lista de parâmetros.

Quais são os objetos que tem? Os fake tem alguma implementação, mas geralmente eles cortam alguns caminhos da implementação, o que faz com que eles não sejam adequados para produção. Um exemplo é uma base de dados em memória. Lá na período, stubs provêm respostas enlatadas às chamadas feitas durante o teste. Geralmente não respondem nada fora do que aquilo programado no teste.

Quais são os stubs? Os spies são espiões, são stubs que também gravam alguma informação baseado [em como são] chamados. Por exemplo, de spy seria um serviço de e-mail que grava quantas mensagens foram mandadas, que na verdade não foram mandadas realmente, mas ele grava o número de tipo. Exemplo, foi chamado o método que envia mensagem. Isso não é questão que a gente mostrou lá.

Dê exemplo de objetos pré-programados com expectativas, que forma a especificação das chamadas [que] eles esperam receber, são esses mocks. Eu senti olhar, preços do dublê de teste único que verifica comportamento mesmo são os mocks. O resto dos tipos de [dublê] são simples e verificam mais estados, e não comportamento.

## Exemplo de stub e spy

Dá mais um exemplo aqui de também, no caso, né, de dublê de teste. No caso, ele vai fazer o restante, que é um serviço. Aí tem um método, então, de enviar mensagem, que não vai enviar mensagem de verdade. Você, que seria interface, né? E aqui é o stub que implementa interface. Então, o stub envia mensagem nenhuma, mas ele adiciona as mensagens que são enviadas por meio do método `send` a uma lista de mensagens. Daí ele grava as mensagens que são enviadas via o método. E no teste se a gente pode fazer isso, né?

Então, digamos que, quando a ordem não é preenchida, ela envie um e-mail para o cliente. Aí ele cria aqui a ordem do serviço de e-mail, seta esse serviço de e-mail aqui, como é que vai ser utilizado na ordem. Faz a chamada ao `fill` para tentar fazer a venda, que não vai ser feito a venda, que vai ser enviado o e-mail. Então ele verifica aqui se tem uma mensagem que foi enviada para o exterior, os tempos foi chamado, então comenta do centro, que foi a mensagem que foi enviada para o stub. Então, repara: aqui só tem verificação de estado. Será que ele tá vendo se o número de mensagens enviadas [é igual a] 1 dentro do stub, esse cara?

Se a gente fosse fazer um mock, né, esse teste eu ficaria diferente, porque a gente também teria que configurar o método `send` uma vez. E também aqui tem umas expectativas que já estavam do Warehouse, é que eu tô mockando tanto Warehouse quanto o meu serviço, né? Repara aqui: existem esse tipo de comportamento, não só expectativas que verificam estado, também verifica comportamento. Certamente orientação que eu fiz, que verifica com ele começaram. Então vai chamar esse daí de espião de teste, né? Os test spies. Ou então... É isso.

Espero que tenha ficado claro os diferentes tipos de dublê de teste que a gente tem. Eu acho que é bom a gente ter [em] cabeça essas, esses conceitos e a diferenciação entre o tipo de dublê [e] outro, que daí fica fácil da gente explicar o que a gente tá fazendo. E também, quando a gente vai testar, a gente vai saber se a gente precisa de um óbito, mock, stub ou de um spy. Galera, fiquem com Deus e até o próximo vídeo.
