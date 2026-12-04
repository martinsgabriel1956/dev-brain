# Adicionando two-way binding

Cobrimos muita coisa e mudamos muitos nomes aqui. Mas e se quisermos de fato mudar o nome por conta própria? Então digamos que, no componente Person aqui, também temos de fato outro elemento, um elemento input normal, que é do tipo text, e é isso; ele deveria ser de autofechamento.

## onChange

Agora, sempre que digitarmos algo ali, queremos usar o que digitamos aqui como novo nome; agora, para isso, podemos ouvir um evento especial, onChange. onChange vai ser disparado sempre que o valor neste input mudar. E, aqui, quero então executar algum método que preciso passar para baixo a partir do meu arquivo App.js.

Temos aquele switchNameHandler e vou deixá-lo como está e, em vez disso, adicionar um novo handler; vou chamá-lo de nameChangedHandler. Espero receber um objeto de evento aqui; não usamos isso antes, mas, ali dentro, ainda quero mudar o state. Agora, claro, teoricamente você ia querer mudar o state, ou o nome, da pessoa para a qual digitamos isto. Isso é algo que vamos fazer mais tarde no curso, assim que aprendermos como renderizar corretamente uma lista de elementos dinâmicos. Então, por enquanto, vou sempre mudar o nome de Manu aqui. Então Max vai continuar Max e Stephanie deveria manter sua idade de 26, talvez até, mas Manu deveria mudar seu nome, não importa em qual instância deste componente Person eu digite; de novo, isso é algo que vamos corrigir mais tarde.

## event.target.value

Então aqui vou receber um evento e, como você talvez saiba de eventos JavaScript, este evento provavelmente tem um target. O target não dá um bom valor de nome, porém, mas o target deveria ser o input em que digitamos, então ele de fato também deveria ter uma propriedade value, que é o valor que o usuário digitou, e, portanto, isso agora dá um bom valor atualizado para name. Então event.target.value é o que quero atribuir como novo nome para Manu, de novo, por enquanto, não importa em qual input de qual componente eu digitei.

nameChangedHandler é meu handler; agora preciso passar isto para um componente, para conseguir acessá-lo de lá. E, como só posso mudar Manu, vou passá-lo só para a pessoa Manu, embora pudéssemos passá-lo para qualquer outra, claro. Aqui, vou simplesmente chamar isto de changed e passar this.nameChangedHandler, seguindo a mesma lógica de um evento de clique.

Dentro do Person, agora posso acessar esta propriedade changed e simplesmente chamar props.changed aqui, ou não chamá-la, não adicione parênteses, mas simplesmente passar a referência a ela, e tenha em mente que isto se refere ao método que declaramos no App.js, this.nameChangedHandler. O objeto de evento vai de fato ser passado para ele automaticamente pelo React, como num JavaScript normal, em que você sempre, por padrão, tem acesso ao objeto de evento.

Com isso, vamos salvar isto e vamos ver o que acontece. Temos inputs abaixo de todos os componentes, mas, para a maioria deles, nada acontece se eu digitar neles; para Manu, porém, você vê que, a cada tecla, o nome atualiza: Manuel, o que quer que eu queira digitar ali. Isso é porque fizemos o bind do onChange a este props.changed, que guarda uma referência ao nameChangedHandler, e então usamos o objeto de evento padrão para extrair o target, que é o elemento input, e então o value do target, que é o que digitamos.

Isto nos mostra, na verdade, duas coisas: como podemos atualizar algo dinamicamente, chamar um evento dinamicamente e usar as coisas que aprendemos antes, como passar para baixo referências de eventos, ou referências de métodos, eu deveria dizer, mas também nos mostra como podemos lidar com inputs.

## value: o outro sentido

Agora, também seria legal se víssemos o valor atual do nome no input logo de início. Então basicamente queremos configurar two-way binding: quando o mudamos, queremos propagar essa mudança para que possamos atualizar o state, mas também queremos ver o state atual logo de início. Para fazer isso, posso definir value igual a props.name; este é o nome, afinal. E agora temos nosso próprio two-way binding configurado: ouvimos mudanças, chamamos o método changed, que no fim se refere ao nameChangedHandler, que atualiza o state, e passamos o state para baixo, para o Person, com name e age, e exibimos o name como o value do input. Isso agora nos permite mostrar esse valor logo de início.

## O aviso

E aqui eu na verdade recebo um aviso; este aviso teoricamente faz sentido, porque, se você fornece uma prop value sem um handler onChange aqui, você na verdade encontra problemas, porque está fazendo o bind do value a uma propriedade sem se permitir reagir a mudanças; por isso, você travaria seu input. Eu poderia mostrar isso se removesse o onChange. Agora você vê que ainda vemos os valores, mas, se eu digitar ali, nada acontece; não consigo digitar porque não estamos tratando as mudanças, então sempre sobrescrevemos o que quer que tentemos digitar com a prop name existente.

Se eu reintroduzir o onChange, porém, o erro continua aqui, o que é simplesmente um alarme falso, como você pode ver claramente; não consigo digitar porque sou incapaz de tratar minhas mudanças, atualizar meu state, atualizar minhas props e, por isso, refletir minhas mudanças no input aqui também. Então temos um two-way binding funcionando e somos capazes de mudar esse nome dinamicamente agora. De novo, tenha em mente que só para Manu, porque não configuramos a lógica para os outros inputs; por isso, não conseguimos digitar ali, porque não conseguimos atualizar esses nomes ali. E é provavelmente por isso que ele está reclamando aqui, desses outros inputs. Por enquanto, podemos ignorar isso, porém; vamos melhorar isso assim que tivermos uma forma melhor de renderizar dinamicamente uma lista de elementos.
