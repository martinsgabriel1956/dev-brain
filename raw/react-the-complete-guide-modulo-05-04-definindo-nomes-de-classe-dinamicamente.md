# Definindo nomes de classe dinamicamente

Na última aula, você aprendeu a definir estilos dinamicamente. No fim, você aprendeu que simplesmente usa JavaScript para manipular o que quer que você então vincule àquela propriedade style. Agora, className, claro, também pode ser definido dinamicamente, como aqui para o App, mas também podemos introduzir uma nova classe para ter algo com que brincar.

## As classes red e bold

Então poderíamos, por exemplo, dizer que queremos mudar algo no nosso código aqui. Digamos que este parágrafo aqui, "This is really working", dependendo de a nossa lista de pessoas ter três elementos, como tem no começo, ou menos. Então talvez queiramos colorir o texto de vermelho, então vou adicionar uma nova classe, que vou chamar de red, uma classe CSS normal, definida como color red, e isso, claro, vai afetar a cor do texto. E talvez até queiramos deixá-lo em negrito, então vou nomear uma classe, vou criar uma classe chamada bold, o nome é com você, se estivermos com um elemento restante; então font-weight bold.

Tenho duas novas classes CSS; elas estão disponíveis globalmente, mas no momento não estou usando nenhuma. Agora quero definir o nome de classe deste parágrafo dinamicamente, dependendo do comprimento dos elementos no meu array de pessoas aqui: abaixo de 2, ou 2 ou menos elementos, eu deveria dizer, deixar vermelho; 1 ou menos, vermelho e negrito.

## Um array de strings unido com join

Então, para fazer isso, eu, claro, também preciso ajustar as classes, ou o nome de classe que defino para este parágrafo, dinamicamente. Então o que vou fazer é criar uma nova variável aqui, que vou chamar de classes, e o nome é totalmente com você, onde no fim vou criar um array de strings. Esta é uma forma de fazer isso. Aqui vou adicionar red e bold, e estes são só os nomes de classe que defini aqui, red e bold sem o ponto, só o nome da classe.

Vou então chamar join aqui e uni-los com um espaço vazio. Isto vai transformar este array de strings em uma string, que no fim é só "red bold"; é isto que vamos ter no fim. Esta é uma lista de classes CSS válida que podemos atribuir a className. E, claro, eu poderia ter criado isto manualmente, mas logo vou editar este array dinamicamente, e é por isso que quero ter uma solução genérica.

Agora posso ir a este parágrafo e adicionar className, e, claro, não tenho que vincular isto a uma string, como faço aqui. Também posso vincular isto dinamicamente, com chaves simples, à variável classes que tenho, que, lembre-se, é só uma string unida com um espaço vazio. Se eu agora salvar isto, e garanta que você também salvou o arquivo App.css, agora vamos voltar à aplicação e ele está vermelho e em negrito, logo desde o começo, sem tocarmos em nenhuma pessoa. Isso soa um pouco estranho, mas você sabe o que quero dizer. Então está vermelho desde o começo, porque sempre atribuímos estas classes.

## Adicionando as classes conforme a condição

Agora podemos adicionar alguma natureza dinâmica a isso. Só queremos fazer isso se for menos de uma pessoa; caso contrário, deveria ser vermelho, se for menos que 2, ou menor ou igual, na verdade, e se tivermos as três pessoas, nenhuma destas classes deveria estar anexada.

Então deixe-me na verdade fazer outra coisa: vou remover a instrução join aqui e definir classes como um array vazio, e então vou simplesmente adicionar uma instrução if aqui. E se this.state.persons.length for menor ou igual a 2, então só duas ou menos pessoas restantes, vou pegar classes, esta variável, e, na verdade, let é só a versão ES6 de var, mas podemos usar const aqui, porque nunca estou atribuindo um novo valor. Então, se isto for menor que dois, vou chamar push, o método push normal do JavaScript, para empurrar a classe red para este array. Então, neste momento, classes vai ser red, assim.

Também vou adicionar outra verificação if, onde vou dizer: se state.persons.length for menor ou igual a um. E, por favor, note: esta não é uma condição else if, é só outra instrução if, ou verificação if, vindo depois da primeira, porque quero rodar as duas. Então, se for até menor ou igual a um, então vou recorrer a classes de novo e empurrar outra classe, a classe bold. Então, neste momento, classes é red e também é bold.

Agora, se tivermos só dois elementos no array persons, só vamos ter red e vamos pular isto, porque esta condição aqui vai ser false. Agora temos um array de classes que pode parecer com isto, ou com isto, ou ser um array vazio, se tivermos os três elementos.

Então quero atribuí-lo aqui, e classes assim não vai funcionar mais, porque agora é um array; precisamos passar uma string aqui, porém. Bem, posso simplesmente chamar join com um espaço vazio no meio, então um caractere de espaço em branco, em classes aqui, quando o atribuo. Eu poderia, claro, também fazer isto antes e guardar numa nova variável. Com isso, agora estou atribuindo uma string, que é simplesmente meu array unido: ou nada, ou só red, ou red e bold com um espaço em branco no meio.

E agora, com isso, deixe-me salvar isto e voltar. Se agora recarregar, é um texto preto por padrão. Agora vamos alternar as pessoas e vamos remover uma: agora está vermelho, mas não em negrito. Se eu remover outra, agora também está em negrito, e agora, se eu remover uma terceira, fica assim, obviamente.

## Tudo é só JavaScript

Isto mostra como você também pode editar e atribuir classes dinamicamente, e não consigo enfatizar isto o bastante: tudo é só JavaScript. Então você trabalha com seu array de classes aqui como faz com um array normal, porque ele é um array normal em JavaScript normal, e tudo que você faz no fim aqui é que você tem que garantir que de fato atribui uma string, como fazemos aqui com o método join.

E, claro, você poderia ter qualquer lógica de que precise para construir um array de classes, ou obter uma string com classes CSS por outros meios, sem unir um array, o que quer que você tenha. Talvez pegar alguma entrada do usuário, que é uma string por padrão: você pode atribuir qualquer coisa que seja uma string válida a className, e ela vai então ser tratada como uma lista de classes CSS, que com sorte correspondem às classes que você configurou no seu arquivo CSS. Então, com isso, você aprendeu a atribuir estilos dinamicamente, editá-los, e atribuir e editar classes dinamicamente.
