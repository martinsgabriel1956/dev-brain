# Usando error boundaries

Até agora, você aprendeu muito sobre como lidar com erros e descobrir qual é o estado da sua aplicação. Agora, às vezes você tem código que pode falhar em tempo de execução, e você sabe disso, mas não pode garantir que ele sempre funcione. Nesse caso, você provavelmente quer mostrar uma tela bonita, ou pelo menos uma mensagem de erro personalizada, ao usuário.

## Simulando um erro

Deixe-me te mostrar um exemplo construído. Digamos que, quando renderizamos uma classe `Person`, na verdade temos uma chance de receber um erro. Então vou criar um número aleatório com `Math.random` e, se `random` for maior que `.7`, então temos 30 por cento de chance, então vou de fato lançar um novo erro, "Something went wrong". E isto não deve estar no `return`, mas no corpo da função.

Agora, com isso, devemos às vezes receber este erro. Vamos testar: vamos salvar este componente e vamos alternar as pessoas, e falhou imediatamente. Então vimos este erro, porque temos três componentes, temos 30 por cento de chance em cada componente, não é tão improvável. Às vezes deve dar certo, porém, como neste caso, mas, de novo, às vezes também vai falhar, como aqui: "Something went wrong".

Agora, claro, aqui isto é construído, mas numa aplicação real você pode de fato ter algum código que roda alguma operação, que busca algum servidor web, o que pode definitivamente falhar, e você não pode garantir que não falhe. Seria bom, então, pelo menos capturar esse erro e lidar com ele graciosamente.

## Criando o componente ErrorBoundary

Para isso, vou criar um novo componente, e este é um recurso novo, que foi adicionado com o React 16. Vou nomeá-lo `ErrorBoundary`, porque você pode criar os chamados componentes de *error boundary* ali. Vou nomeá-lo `ErrorBoundary` ali também, mas o nome fica a seu critério. O conceito se chama *error boundary*, mas você pode nomear este componente como quiser.

Aqui, vou criar uma classe `ErrorBoundary` e vou estender `Component`. Então preciso importar tanto `React` quanto, com um import nomeado entre chaves, `Component` de `react`, assim. Então estamos criando este componente assim como criamos o componente `App.js`.

Ali dentro, quero renderizar algo e vou retornar algo: vou simplesmente retornar uma tag `h1` onde digo "Something went wrong", assim. Mas só quero retornar isto se tivermos recebido um erro, então vou adicionar state, uma das razões pelas quais temos de usar uma classe aqui, e definir meu state como `hasError: false`. Também vou guardar `errorMessage` aqui, que é uma string vazia.

## componentDidCatch

Agora podemos adicionar uma nova propriedade, ou um novo método, devo dizer: `componentDidCatch`. Este é um método que recebe o erro potencial e alguma informação adicional, passados automaticamente para ele pelo React, e `componentDidCatch` será executado sempre que um componente que envolvemos com o error boundary lançar um erro. Vou te mostrar como usá-lo em um segundo; primeiro, vamos completar a lógica aqui.

Ali dentro, quero definir o state, porque agora recebemos um erro. Vou definir `hasError` como `true` e vou definir `errorMessage` igual ao erro, que deve ser essa mensagem.

## O render com dois resultados

Agora, no método `render`, na verdade temos dois resultados possíveis: ou nosso state tem um erro, e nesse caso quero retornar "Something went wrong", ou, para ser preciso, posso até renderizar a mensagem de erro, então `this.state.errorMessage`, ou, no caso `else`, retorno `this.props.children`.

Isso é importante: ao acessar props num componente de classe, você precisa adicionar `this` na frente, assim como fez com o state. Então agora `this.props.children` é o que quer que envolvamos dentro do `ErrorBoundary`. Este deve ser nosso caso padrão, mas, se recebermos um erro lançado por algo que envolvemos dentro do `ErrorBoundary`, este método aqui vai disparar, `hasError` será definido como `true` e, portanto, podemos retornar isto.

Agora deixe-me simplesmente exportar como default, deixe-me exportar este componente `ErrorBoundary`, e vamos agora começar a usá-lo.

## Envolvendo Person e movendo a key

Vou usá-lo no arquivo `App.js` e envolver minha `Person` com ele. Então vou importar `ErrorBoundary` de `./ErrorBoundary`, aquela pasta, e ali dentro o arquivo `ErrorBoundary.js`, sem a extensão do arquivo, como sempre, e vamos agora envolver nossa `Person` com ele.

Então aqui na lista, onde retornei `Person`, ali na verdade quero envolvê-la com `ErrorBoundary`, assim mesmo. Também depois da tag de fechamento de `Person`, `ErrorBoundary`. Agora, `ErrorBoundary` é um chamado *higher-order component*, é um componente que simplesmente envolve um componente com o objetivo de lidar com quaisquer erros que esse componente possa lançar; no caso do `ErrorBoundary`, esse é o trabalho dele.

Agora, com essa `Person` envolvida com `ErrorBoundary`, também temos de mover a `key` aqui para o `ErrorBoundary`, porque este agora é o elemento externo que mapeamos, e a `key` sempre tem de estar no elemento externo num método `map`, porque esse é o elemento que de fato replicamos.

## Desenvolvimento × produção

Agora, com isso, vamos salvar, garantir que todos os arquivos estejam salvos e voltar à aplicação. Agora, se você alternar as pessoas até receber um erro, você ainda vai ver aquele erro no meio aqui, infelizmente. Agora, isso só acontece durante o modo de desenvolvimento. Depois que você fizer o build disto para produção e enviá-lo a um servidor real, ele não vai sobrescrever sua página assim. Em vez disso, o que você vai ver então é o que quer que você renderize dentro do seu error boundary, como a mensagem de erro ou qualquer outra mensagem padrão que você tenha.

## Quando usar

Isso não significa que você deva entulhar toda a sua aplicação com error boundaries. Só os use quando fizer sentido. Então, basicamente, só os use se você tiver algum código que sabe que pode falhar; não envolva nenhum outro código, porque, se código normal falha, você, como desenvolvedor, provavelmente cometeu um erro durante o desenvolvimento. Só use error boundaries para casos em que você sabe que pode falhar e não pode controlar isso.

Então isso pode ser uma ferramenta legal para produção, para mostrar uma mensagem de erro personalizada e não ter a aplicação inteira falhando, porque a aplicação React vai então, na verdade, continuar funcionando bem, e só o componente problemático será substituído pela sua mensagem de erro personalizada.

Então o error boundary é uma ferramenta legal de conhecer, não uma ferramenta para usar em qualquer lugar da sua aplicação e, portanto, a partir do próximo módulo, quando mergulharmos de volta neste pequeno projeto de exemplo, também vou removê-lo de novo, para não envolver isto. Também vou remover minha fonte de erro personalizada aqui, que simula este erro. Isto é só para este módulo.
