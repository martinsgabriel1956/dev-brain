# Restrições do JSX

Na última aula, demos uma olhada no que o JSX de fato é, e é muito importante entender isso. Agora, nesta aula, quero destacar algumas das restrições que enfrentamos.

## className em vez de class

Por exemplo, esta coisa de className aqui: o JSX claramente parece HTML, e deveria; ele deveria nos permitir escrever código meio HTML nos nossos arquivos JavaScript; ainda assim, como não é um arquivo JavaScript e como é JavaScript, algumas palavras não podem ser usadas. class, por exemplo, que usaríamos em HTML normal para atribuir uma classe CSS, não pode ser usada porque é uma palavra reservada em JavaScript; já a usamos aqui, aliás, para criar uma nova classe. É por isso que temos que usar className.

Todos esses elementos que você pode usar aqui, como div e h1, são na verdade gerenciados ou fornecidos pela biblioteca React; não estamos usando as tags HTML reais, o React as está convertendo por trás dos panos, e o React define os atributos, entre aspas, eu deveria dizer, que podemos definir em todos esses elementos, e não temos o atributo class como temos no elemento HTML comum, temos o atributo className aqui para adicionar uma classe CSS. Como você pode ver no nosso código final, isso é traduzido para class, porém; não é className aqui depois de ter sido renderizado.

## Um elemento raiz

Agora, outra restrição que enfrentamos é que, quando retornamos algo aqui, digamos que também queremos retornar outro título, na verdade não podemos fazer isso aqui; nossa expressão JSX tem que ter um elemento raiz. Agora, com o React 16, isso meio que foi afrouxado, e vamos ver neste curso que podemos de fato retornar elementos adjacentes no fim. É uma coisa típica, e uma melhor prática típica, envolver tudo num elemento raiz por componente, porém; isso também faz sentido, já que tipicamente você quer estilizar seus componentes e quer adicionar a classe CSS que é responsável pelo estilo ao elemento raiz, como fazemos aqui; então, tipicamente, você aninha tudo num único elemento raiz que você retorna.

E, se você está se perguntando sobre estes parênteses aqui, eles são simplesmente usados para que possamos escrever o HTML, e estou sempre dizendo HTML, mas tenha em mente que é JSX, é JavaScript, para que você possa retornar este código HTML bem estruturado em várias linhas sem receber erros; é por isso que usamos os parênteses.

Então, com isso, eu poderia adicionar um parágrafo aqui onde digo This is really working, e vamos fechá-lo também. Agora, com isso, vemos esse parágrafo aqui também, e demos uma olhada em algumas das restrições, ou coisas com que tomar cuidado ao usar JSX, porque, de novo, não é HTML, mas, na maioria dos casos, de fato funciona igualzinho.
