# Encontrando erros lógicos com o Chrome DevTools e source maps

Na última aula, demos uma olhada em mensagens de erro, certamente importantes, mas muitas vezes você tem erros lógicos, que são ainda mais difíceis de identificar. Você não recebe a mensagem de erro, mas de algum jeito não está funcionando.

## O erro lógico

Digamos que, no `nameChangedHandler`, quando encontramos o índice de uma pessoa que queremos atualizar, digamos que comparamos `userId` com `id`, e isso é incorreto, uma pessoa não tem propriedade `userId`. Isso não vai lançar um erro, porém, porque `userId` é `undefined`, mas você pode comparar `undefined` com algo; você provavelmente só não vai encontrar uma pessoa correspondente.

Então, se eu salvar este código (aliás, claro que corrigi o erro da última aula), então, se eu salvar este código e voltarmos à aplicação, se agora começarmos a digitar, não recebemos um erro, mas posso digitar o quanto quiser, não vai atualizar. Eu nem vejo meu valor atualizado aqui, porque quebrei o two-way binding, porque não estou atualizando corretamente o nome desta pessoa.

## A aba Sources e os source maps

Agora, o que podemos fazer num caso desses? Podemos percorrer nosso código passo a passo, e para isso eu recomendo usar o Chrome DevTools. Ali você pode ir à aba Sources. Na aba Sources, você vai encontrar a estrutura do seu código mostrada sob `localhost`, ali você vai encontrar uma pasta `src`, e você de fato encontra seu código aqui.

Agora, isso é possível graças aos source maps, que são gerados. Basicamente, você poderia dizer, arquivos de tradução que permitem ao DevTools do navegador entrar no seu código como você o escreveu e permitem que você debugue esse código, mesmo que o código que é enviado ao navegador seja outro, um otimizado e empacotado. Isso é bem legal, porque você pode debugar o código que escreveu, mesmo que não seja o código rodando no navegador.

## Breakpoint e step into

Então, ali dentro, sabemos que algo não está funcionando quando digito aqui e, como escrevemos o código, sabemos que o `nameChangedHandler` é disparado quando digitamos. Então vamos colocar um breakpoint clicando num número de linha aqui e vamos começar a digitar de novo.

Digitei um caractere e isso agora está pausando. Você vai ver que ele está adicionando este "i", porque esse é o comportamento padrão do elemento HTML e ainda não executamos todo o código que sobrescreveria isso de novo. E agora podemos usar as ferramentas normais do depurador do Chrome aqui para percorrer nosso código. E aqui podemos entrar (*step into*) na próxima chamada de função, para entrar nesta função `findIndex` e entender o que está acontecendo ali.

Então agora, lá dentro, podemos dar uma olhada nos dados que temos disponíveis ali, como o objeto `p`. Agora vemos que este é o do Max, este é o objeto que ele está olhando no momento com o `findIndex`, e temos um id de `asfa1`. Também vemos que esta expressão aqui é `undefined`, porém, e comparamos isso com um id de `asfa1`.

Então, embora isto devesse corresponder a esta pessoa que tem este ID, como acessamos `userId` podemos ver que é `undefined`, e podemos ver claramente que `userId` não é um ID válido, porque, se passarmos o mouse sobre a pessoa de novo, vemos que ali só há o objeto `id`, nenhum objeto `userId`. Com essa informação, podemos agora sair desse processo, voltar ao nosso código e corrigir nosso erro lógico.

## Conclusão

Então, usar o Chrome DevTools com source maps, que são gerados para você automaticamente, é um recurso poderoso para detectar erros lógicos. Você pode percorrer seu código como o escreveu, mesmo que esse não seja o código rodando no navegador. Então essa é uma ferramenta legal da qual você deve estar ciente para encontrar e corrigir erros: usar o DevTools com a aba Sources, onde você pode acessar seu código original graças aos source maps.
