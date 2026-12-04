# Passando referências de métodos entre componentes

Então, digamos que queremos chamar o switchNameHandler, que, eu percebi, também muda a idade, então talvez o nome não tenha sido escolhido perfeitamente. Digamos que queremos chamá-lo não ao clicar neste botão aqui, ou não só ao clicar neste botão, mas também, digamos, ao clicar em qualquer parágrafo aqui, o parágrafo que, você pode dizer, contém nome e idade dentro de um componente Person.

## Um método como prop

Agora, para isso, no componente Person, poderíamos adicionar onClick, mas e agora? Não podemos chamar aquele método handler, ele está num arquivo diferente, numa classe diferente. Bem, na verdade podemos passar uma referência a esse handler como uma propriedade para o nosso componente, e isso não é nenhum hack sofisticado, isso é na verdade um padrão muito comum.

Primeiro, vou reestruturar isto em várias linhas, para todos estes componentes, para que tenhamos mais facilidade em ver quais propriedades estamos passando, e então digamos que nem quero passar isto para os outros componentes, mas só para este uso dele; então aqui vou adicionar uma nova propriedade, que vou chamar de click, e o nome é totalmente com você. Aqui, vou passar uma referência a este switchNameHandler. Então, basicamente o que também fiz aqui, this.switchNameHandler no clique do botão; aqui estou passando-o como referência para esta propriedade click.

E agora podemos usar esta propriedade click no Person.js. Ali, agora posso simplesmente chamar props.click, porque click é o nome da propriedade que defini aqui, e isso vai executar esta função, que passo como referência. Então, se salvarmos todos os arquivos, App.js e Person.js, deveríamos ver que, na nossa aplicação, ainda podemos, claro, clicar neste botão para mudar o nome de Maximilian e a idade de Stephanie. Mas, se eu recarregar de novo, também podemos clicar neste parágrafo com Manu aqui; você também vai ver que mudou o nome e os anos.

Isto é algo importante de entender, um padrão importante: você pode passar métodos também como props, para que possa chamar um método que talvez mude o state em outro componente, que não tem acesso direto ao state e que não deveria ter acesso direto ao state. É um padrão comum e é importante saber: você pode passar para baixo click handlers que te permitem mudar dados no componente pai, no componente App neste caso, para o componente Person.

## Passando um argumento com bind

Talvez também queiramos passar um valor para nossa função; talvez aqui o switchNameHandler devesse receber o novo nome, para que aqui, onde coloquei Maximilian fixo no código como o novo nome, eu de fato defina name igual a newName. Agora, como passamos esses dados? Há duas formas de fazer isso. A primeira é que você chama bind; aqui você pode simplesmente fazer bind de this. Isso controla a que this dentro da função vai se referir, e, fazendo o bind a this aqui, fora da função, estamos fazendo o bind à classe; pode parecer estranho, mas é uma forma típica de lidar com essa questão em JavaScript; não precisaríamos fazer isso, porém.

Mas podemos usar esta sintaxe porque também quero passar o segundo argumento para o bind. Isto agora é uma lista de argumentos, na verdade, que vai ser passada para nossa função, e aqui isto deveria ser o novo nome; então aqui isto poderia ser Maximilian e, para realmente ver uma diferença, vamos copiar esse código de bind e vamos também fazer o bind aqui embaixo, quando passamos a função como referência para a prop click, e vamos mudar isto para Max com um ponto de exclamação aqui, para que possamos ver uma diferença dependendo de onde clicamos.

Se agora salvarmos isto, com o bind adicionado e isto recebido como argumento no switchNameHandler, vamos ver o que acontece se eu clicar em Switch Name: ainda mudando para Maximilian aqui, o que faz sentido, porque foi a isto que eu fiz o bind, mas que funcione confirma que funciona recebendo um argumento, e, se eu clicar no parágrafo I'm Manu, você vai ver que mudou para Max com um ponto de exclamação.

## A alternativa com arrow function

Então esta é uma forma de passar um argumento, mas não é a única forma, porém. Vou deixar um dos dois trechos de código aqui com bind, para te mostrar como isso funciona; também vou te mostrar uma sintaxe alternativa, porém. Então vou deixar o bind aqui, onde o passamos como props, mas poderíamos usar esta nova sintaxe que estou te mostrando agora também lá embaixo.

Esta nova sintaxe parece diferente: aqui, no onClick, eu na verdade executo uma arrow function, que não recebe argumentos, porém; teoricamente, ela receberia um objeto de evento, aliás, mas não vou usar isso aqui; e então simplesmente, como corpo da função, retorna esta chamada de função. Agora, aqui há algumas coisas que você tem que entender. Antes de tudo, ao usar uma arrow function, isso adiciona implicitamente uma palavra-chave return na frente do código que vem logo depois da seta, se tudo estiver escrito numa linha. A alternativa é envolver isto em chaves e escrever um corpo de função normal.

Então isto é retornado, e o que eu retorno é uma chamada de função; é por isso que adicionei os parênteses. Agora, numa aula anterior, eu disse que você não deveria chamar isto, e isso era verdade, mas aqui isto não está sendo executado imediatamente. Em vez disso, o que passamos aqui é uma função anônima, que vai ser executada num clique e que então retorna o resultado desta função sendo executada, o que, claro, simplesmente leva a esta função ser executada.

Isto é útil porque agora aqui podemos facilmente passar nossos dados, Maximilian, com dois pontos de exclamação, talvez. Se eu agora salvar isto e clicar em Switch Name, vemos Maximilian com dois pontos de exclamação.

## Cuidado com a performance

Agora, esta é uma sintaxe muito conveniente, mas pode ser ineficiente: o React pode re-renderizar certas coisas no seu app com frequência demais, então eu não necessariamente recomendo usar isto se você não precisar; use a sintaxe de bind em vez disso, se puder. Ainda assim, vou deixá-la aqui; você pode usá-la e, dependendo do tamanho da sua aplicação, você também talvez não sinta um impacto de performance tão grande, mas esteja ciente de que isto pode ser ineficiente.
