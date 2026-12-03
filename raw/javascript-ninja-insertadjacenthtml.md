# insertAdjacentHTML

Olá, voltamos com um curso JavaScript Ninja, eu sou o Fernando Daciuk, que é bom. Depois de falar um pouco sobre o innerHTML, e você perceber que você consegue, de uma forma mais prática e muito mais fácil, adicionar HTML dinâmico dentro da tua página, da tua aplicação HTML com JavaScript, agora vai aprender sobre um novo elemento, que chama... um novo método, que se chama insertAdjacentHTML, que, insertAdjacentHTML, ele vai basicamente fazer o que o innerHTML faz. Só que você vai poder escolher uma posição onde vai se inserir daquele novo HTML.

## Posição e texto

Então, basicamente, para a posição. Esse método, tanto como o innerHTML, que é uma propriedade, um getter e setter, né? O innerHTML e o método insertAdjacentHTML, eles são métodos de propriedades do HTMLElement. Está, então, para qualquer HTML. Você vai ter a propriedade innerHTML e o insertAdjacentHTML.

O primeiro parâmetro que você precisa passar para esse método é a posição onde você quer inserir o teu HTML. E o segundo parâmetro é o próprio texto, o próprio HTML, é informado. Isto é, ok.

Bom, as posições possíveis que você pode inserir, de forma: beforebegin, afterbegin, beforeend, afterend. Como eu sei onde ele vai adicionar o meu HTML em cada posição? Bom exemplo, basicamente isso aqui.

Beforebegin: ele vai iniciar antes do início da tag. Por isso before begin, antes do início. Ele vai adicionar o HTML que você colocar ali no segundo parâmetro, que é o texto. Então imagine uma tag p, que tenha um texto foo dentro, e fecha, e o fechamento da p. Quando, se você utilizar a posição beforebegin, ele vai colocar o teu HTML antes da abertura da p, antes do início da tag p.

Se você colocar afterbegin, ele vai colocar o logo depois da abertura da tag p, ou seja, no início da tag p, na entrada dele. A mesma coisa que você usar o insertBefore, lembra? Lá, quem tinha isso era o que me foi, e ele adicionava um texto. Você precisava passar antes de quem você iria adicionar. É basicamente o que faz o afterbegin. Então ele vai adicionar logo depois da abertura da tag.

O beforeend: ele vai adicionar no final da tag, antes do fechamento dela. E [o afterend] ele vai adicionar no final da tag, logo após o fechamento dela. A gente vai ver alguns exemplos agora disso funcionando.

## Exemplos no formulário

Com o mesmo HTML que a gente tinha, na mesma HTML que é aí que a gente tem lá, que a gente já tinha, [a] gente vai escrever um novo JavaScript aqui, chamando a IIFE e adicionando `'use strict'`. Vou criar minha variável livre aqui. Peguei a div. E agora eu vou fazer o quê? `.insertAdjacentHTML`. E vou passar aqui, por exemplo... então o que eu posso passar: os parâmetros que eu quero colocar. Então eu tinha que medir. Vou colocar um texto aqui na minha mente.

Obrigado. Para pegar o formulário que já está criado, pegou form aqui. Ao invés disso, foi dado esse form, e eu vou fazer um beforebegin, e aqui eu vou passar um título: meu formulário. E fechei aqui o... Quem estão fazendo isso, quando executar esse código, ele vai roubar. Eu mudei a forma? Não mudei. Que beleza.

Agora, atualizando, você vê que ele inseriu. Olha só: meu formulário. Então, meu form antes da tag do formulário, certo? Se eu colocar o afterbegin, ele vai adicionar dentro da tag do formulário, logo no início dela ali, que meu form, um aqui dentro. Se eu colocar beforeend, ele vai colocar no final do formulário. No final da tag do formulário, encontrei o formulário aqui, no final do formulário ele adicionou. E se eu colocar um afterend? Então ele vai adicionar logo depois. Adicionou aqui, logo depois do formulário.

É assim que funciona o insertAdjacentHTML. InsertAdjacentHTML, ele tem exatamente os mesmos problemas do innerHTML, os mesmos problemas do innerHTML. Então, lembrando sempre as medidas, as medidas de segurança que você tomaria para utilizar o innerHTML, como também o insertAdjacentHTML.

A vantagem de se utilizar o insertAdjacentHTML é que você consegue setar um lugar específico onde você vai adicionar hotel, hotel ou HTML no formato, disse ele irritado.

## Elemento não é string: outerHTML

Não adianta você... você tentar colocar outra coisa, que também não funciona. Por exemplo, se você tentar, no lugar de string, você colocar o próprio elemento, que vai acontecer? Ele vai converter aquilo para... para string. Ele vai dar um toString no elemento, que vai virar esse aqui de elemento, `HTMLFormElement`. Então ele vai dar um toString no elemento e vai ver como ele tinha esse aqui. Não adianta você colocar o próprio elemento do DOM, não vai funcionar, não vai fazer sentido. Então você precisa colocar... precisa ser uma string, stringzinha mesmo, que está com o HTML dentro da string, para ver funcionar esse código de forma correta. Beleza?

Então o que você... o que você pode fazer, por exemplo: digamos que você queira utilizar, então, se esse cara que você quer pegar o elemento que quer colocar, ele é inserido como uma string. Quando você pegar uma string daquele elemento pra poder colocar no teu código, até que tem uma forma de você fazer isso. Uma forma prática de você fazer algo onde você visualizar as propriedades de um certo elemento é você fazer, utilizar o `console.dir`. Que o que ele faz? Quando você usa o console, o `.log` no elemento, por exemplo, o elemento form aqui, que acontece? O console controlado remotamente, ele vai trazer pra você o próprio elemento aqui, certo? O próprio elemento, própria tag HTML do elemento, pra você poder verificar as propriedades do elemento.

Você pode utilizar o `console.dir`, que isso vai fazer com que ele vai trazer o HTML como um objeto mesmo. E aí você pode verificar quais são as propriedades, quais são os métodos que estão disponíveis para utilizar a máquina, objeto de uma ideia que ele tem aqui: o outerHTML. Então aqui tenho innerHTML, que é o texto dentro, e ele tem um outer, com uma propriedade chamada outerHTML. Deixar aqui: outerHTML, que é a representação string desse elemento.

Então o que você pode fazer, se você quiser fazer isso mesmo, colocar o elemento aqui: ao invés de utilizar o próprio elemento form, você pode utilizar um `.outerHTML`. Fazendo isso, que vai acontecer? Você vai conseguir colocar o HTML ali dentro e fazer com que aquilo vai funcionar da forma correta, do jeito que você precisa, ok?

Então você consegue também adicionar uma tag HTML utilizando insert[Adjacent]HTML, ou utilizando o próprio innerHTML, utilizando essa propriedade outerHTML, dessa propriedade, então, a representação string do... daquele objeto HTML, ok? Com isso você consegue fazer, então, de uma forma fácil e de uma forma prática, essa inserção de elementos aqui. Te dar bastante flexibilidade para trabalhar, para trabalhar, para fazer várias coisas legais que você vai conseguir fazer utilizando o innerHTML e o insertAdjacentHTML, ok?

Bom, era isso que eu queria mostrar para vocês. Estão se lixando pra... Nós vamos continuar, vamos ver alguns objetos novos que ainda não conhece, está? Próximo vídeo nós vamos continuar.
