# Tratando eventos com métodos

Na última aula, configuramos o state e eu te disse que ele seria especial, mas ainda não vemos isso de verdade. Tudo o que fazemos agora é gerenciar nossos dados ali e então acessá-los no nosso código JSX, no arquivo App.js.

## onClick com C maiúsculo

Vamos agora tratar um clique neste botão; fazemos isso adicionando onClick. Agora, isto é importante: em JavaScript normal, e em HTML normal, para ser preciso, seria onclick com c minúsculo. Agora, no JSX, e isso é realmente importante, é onClick com C maiúsculo. Ainda assim, então atribuímos como valor o código que você quer executar ao clicar, e ali podemos usar chaves para executar algum código dinâmico.

## O método handler

Agora, tipicamente, você quer executar uma função da sua classe, um assim chamado método, ali, e há uma convenção de dar a isso um nome como o seguinte: switchNameHandler, talvez. Agora, a primeira parte, switchName, é totalmente com você, mas você tipicamente usa handler aqui para indicar que este é um método que você não está chamando ativamente, mas que está atribuindo como event handler. Não é obrigatório seguir esse padrão, porém, então você pode nomear isto como quiser; claro, é uma boa prática nomeá-lo assim, porém.

Então switchNameHandler agora deveria ser uma função. Agora, se você só dissesse igual, agora seria só a mesma sintaxe da propriedade state, mas, se atribuirmos uma função como valor aqui, ela se torna um método, basicamente. Ainda é uma propriedade, você poderia dizer, mas uma propriedade que guarda uma função que pode ser executada. Aqui, também vou usar uma arrow function do ES6; tenha em mente que isso é só uma função normal no fim. E ali, agora quero editar meu state; bem, antes de fazermos isso, vamos ver se conseguimos chamar isto com sucesso. Vou dizer console.log('Was clicked!'), para que possamos ver algo no console assim que isto for clicado.

## Sem parênteses

E vou para meu listener de clique e, entre as chaves, agora posso rodar este switchNameHandler, e não adicione parênteses, não faça isso. Isso o executaria imediatamente, assim que o React renderizasse isto no DOM, porque você executa esta função com os parênteses. Só queremos passar uma referência, e fazemos isso usando this e então nos referindo àquela propriedade que guarda uma função.

Importante: se você não usar a sintaxe this aqui, basicamente onde você atribui uma função a uma propriedade, você poderia dizer, você vai encontrar erros se tentar usar this, como logo vamos fazer, neste switchNameHandler, porque this então não vai se referir à classe em tempo de execução, simplesmente por causa de como o this funciona no JavaScript ES5. Usando esta sintaxe do ES6, contornamos esse problema, o que vai se tornar importante mais tarde. Por enquanto, importante: não adicione parênteses aqui, só passe uma referência a esta função.

Com isso, vamos salvar este arquivo e vamos agora abrir o console nas ferramentas de desenvolvedor e clicar em Switch Name, e você deveria ver Was clicked! nas suas ferramentas de desenvolvedor aqui. Agora, isso é legal; agora vamos também mudar o state, vamos fazer isso na próxima aula.
