# Scripts e eventos inline: javascript:, void, a lista de eventos da MDN e o onclick

Olá, voltamos com o curso JavaScript Ninja. Eu sou o Fernando Daciuk, que nós já fizemos a revisão do desafio da semana 24, e agora [a] gente vai conversar um pouquinho sobre isso que é script inline. A gente já viu. A gente já viu que a gente consegue utilizar dentro da nossa página e scripts, com script do JavaScript. Só que a gente consegue fazer umas outras maracutaias também.

## javascript: no href

Imagine que você tem um link, e você tem um href dele. Ao invés de você direcionar o href, o link, para a URL, você coloca um código JavaScript nele, que faz alguma coisa. Então imagina só, vamos ver aqui funcionando, para você entender melhor.

Então eu tenho aqui um index.html. Vou fazer aqui só pra... só pra você ter uma ideia, vou criar um link. Está no lugar dele. Eu poderia colocar qualquer um engano, só que eu consigo utilizar scripts inline dentro de tags onde eu tenho uma ação. Então, por exemplo, no elemento a, a gente tem a ação do href, que é quando você clica no link ele faz alguma coisa, certo? Se eu fizer isso aqui: utilizar javascript de dois pontos, tudo depois daqui é um código JavaScript válido, que eu posso fazer alguma coisa.

Então, só para você entender o que acontece, vou chamar aqui: quando eu clicar no link, então o href dele, ele vai me... e ele vai executar um código JavaScript, que é uma função chamada boom. Eu vou criar aí nessa função aqui para você ver: function boom, vai dar um alert boom. Então, quando eu clicar nesse link aqui, ele vai mostrar para mim o conteúdo dessa função. Isso aqui funciona.

Voltei para executar aqui no nosso servidor, aqui o meu link. Bom, inspecionar aqui, você vai ver que eu tenho o meu a, de href javascript boom, e a minha função aqui embaixo, no alert. Está sempre em cadenciar. O que acontece? Ele executa esse código JavaScript.

Então essa é uma forma de utilizar script inline que você não deve utilizar. Lembrando: não é para você utilizar isso aqui nos seus códigos, não é para você utilizar [em] todos [os] projetos. Não é para você utilizar isso aqui. Isso é pra você saber que é possível fazer isso, que o HTML permite fazer isso, mas não significa que você vai utilizar. Não significa que você vai utilizar isso, não faz sentido nenhum você utilizar isso, não tem porque você utilizar isso.

## void

A gente sabe quando a gente precisa... novamente, você vê por aí um código, um código mais ou menos assim. Quando tem... quando tem aí, você vê um código assim. O que significa isso? O que significa isso, void zero, a de javascript? Bom, o JavaScript tem uma palavra reservada, a void, que na verdade ele significa nada. Você retorna um void zero, ele não vai entregar nada. Void 1, ele vai retornar nada. Você, void de qualquer coisa, não vai retornar nada.

Você que significa: eu colocar alguma falhar no teste. Testar aqui o valor dela. Ela é undefined: o void, ele significa nada. Basicamente isso, não é para retornar. Para que que [é] o void?

O void, em linguagens de programação que têm, e que são fortemente tipadas, ou seja, tudo dependem de um tipo, você especifica um tipo para cada linguagem. Você precisa especificar, um exemplo, você precisa especificar um retorno para uma função. Então vamos dar um exemplo. Imagine se o JavaScript fosse tipado: você faria uma função que retorna uma função string. Está aí o que acontece obrigatoriamente em funções tipadas. Você possui certo tipo de função, então você, novamente, coloca lá a string e vê que você tem que retornar qualquer coisa que seja dentro de uma string.

Está claro que essa aqui não funciona no programa Description ativado. Em JavaScript, que você utiliza o mesmo, só que independe do que você vai retornar... do que você vai retornar. Se eu fizer isso aqui, eu deu um retorno: "fui". Ele disse que ele vai retornar o valor daquela minha função. Mas se eu queria a minha função assim, quiser retornar o número, não tem problema nenhum, eu consigo retornar esse número, porque ele utilizava. Aqui ele vai retornar um número normalmente.

A diferença é que em linguagens que têm... que linguagens tipadas, elas têm, quando você não vai retornar nada, você passa um void para [a] função. Então você diz void. Notem aqui: você faz um código, ou seja, torná-la do tipo void 1,2 ano igual a isso aqui. Em linguagens tipadas, significa que você... essa função não deve retornar nada. Se a função tiver que se tornou mais definida, aí é que no início vai ter esse fim. Se tiver que retornar um número, ele vai estar aqui, ou depende da sintaxe da linguagem, que tem, que é fortemente tipada.

Com uma vez que tem tipagem dinâmica, e ele não precisa ser tipado, ele é fracamente tipado. Você não precisa especificar o tipo de retorno de uma função, ou o tipo de uma variável. Então você consegue retornar qualquer tipo de um valor. Mas a palavra-chave, é ela. Ela existe em JavaScript. Ela simplesmente funciona. Ela não retorna nada.

Então esse código aqui significa que, quando você clicar no link, ele não vai fazer nada. Você pode atualizar aqui, ou clicar no link, que não vai fazer nada, porque eu estou com javascript que o void zero. Como não retorna nada de JavaScript não é tipado, não preciso do void. Eu posso colocar 22 fotos, que ele vai tentar, não vai fazer nada. Também posso clicar aqui quantas vezes quiser, que ele não vai fazer nada.

Então, só para você entender porque é que serve JavaScript, o que você vai ver muito por aí. O void não é uma função. Ele pode aparecer, e assim também funciona igual. As pessoas normalmente colocam um parênteses dessa forma, mas o void não é uma função. O parênteses é só para delimitar o conteúdo ali, que não faz sentido nenhum. Precisa ou não precisa ser diferente.

Mas isso aqui normalmente serve para quando as pessoas querem que o código, [ao] clique no a, não faça nada, ou quando elas vão manipular o link de alguma outra forma. Mas a gente já viu que em JavaScript a gente consegue utilizá-la quando a gente cria um evento no a. A gente consegue utilizar o preventDefault, e a gente faz o quê? A gente previne. Isso é um padrão, que são padrão do link, e redirecionar para esse link que estiver no lugar certo. Quando a gente usa o preventDefault, a gente previne que o link direcione para essa linha ele que está a marcar.

Então a gente não precisa utilizar isso aqui, só para você saber que isso aqui existe. Isso aqui funciona, que você vai ver em alguns códigos por aí. Provavelmente algum código que você vai mexer, de outras pessoas, códigos antigos, você provavelmente pode encontrar isso. Interessante você saber como isso funciona.

## Outros tipos de eventos na MDN

Agora falou um pouquinho mais sobre o site aprender até agora sobre o evento. Mas a gente vai falar um pouco mais sobre outros tipos de eventos, tá? A gente tem outros tipos de eventos em JavaScript. A gente consegue utilizar outros tipos de eventos, e esses eventos a gente tem nesse link aqui, que eu vou deixar na descrição do vídeo, para que você possa acessar só ele. [Na] URL, você vai ver que tem vários. Essa réplica que eu já deixei aberto está no nome dele. Então, developer.mozilla.org.

Esse site aqui é o Mozilla Developer Network. Você tem praticamente a documentação completa de JavaScript, está aqui, você... que você precisa. Então, qualquer dúvida que você tiver, qualquer coisa que você quiser pesquisar, você pode vim direto nesse site do dele. É evidente que você vai conseguir tirar suas dúvidas.

Está aqui na página de eventos, que é aquela para... aquele link que eu mostrei, que vai estar lá na descrição desse vídeo, e tenho os eventos padrão de jogos, que definiram os eventos porque são padronizados, que só você pode ver que são vários eventos. Se eu fosse ficar aqui falando para vocês todos os eventos, tem umas mil horas de curso. Mas eu já mostrei pra vocês o evento.

Mas a gente tem outros eventos, como abort. O abort, para o evento, tipo de evento e a especificação que ele entrou. Então aqui tem uma tabela que mostra o tipo de evento, [a] especificação que ele entrou. Então o abort, dentro do Level 3, então ele já existia há muito tempo. Significa que vai... o carregamento de um recurso que foi abortado. Quando aquele que ele é disparado, quando você vai ter disparado afterprint, quando se fosse um documento que tem, que iniciou uma impressão, ou apareceu o período... o período de impressão foi fechado. Afterprint: sempre depois, depois do print. É um tipo de evento mesmo, e ele apareceu com HTML5. Então, em navegadores que suporta HTML5, você consegue utilizar esse evento aqui.

Então tem vários eventos aqui. Às vezes você acessa ele mexemos, pra saber quando uma animação foi completada; pra saber se uma sétima animação CSS está sendo repetida; pra saber onde mais tarde, pra saber se uma animação CSS foi iniciado. Tem vários eventos aqui, e a gente vai conhecer alguns deles, a gente vai testar alguns deles, e vamos entender como funcionam alguns deles, os mais importantes assim pra gente, principalmente eventos de formulário e tal, e alguns outros eventos. A gente vai ver que são importantes. Mas o evento clique aqui é um evento do mouse.

Então a gente vai ver que a gente vai conhecer alguns eventos, e se você quiser saber mais sobre eventos, você pode visitar essa página, que tem milhões de eventos que você pode testar, você pode brincar aí. Você vai ver que é bastante interessante. Isso aqui é só pra você passar o conhecimento, para você entender que existem vários outros tipos de evento em JavaScript além do click.

## Eventos inline: onclick

Uma outra coisa que você precisa saber, mas que também você não deveria usar, é que você consegue utilizar eventos inline. Que são eventos inline? Eventos inline é um evento que você coloca diretamente no elemento. Então, por exemplo, nós temos o evento lá. A gente vê até agora o evento click, que você vai utilizar esse evento click como um onclick no elemento HTML. Como é que isso funciona?

Bom, eu tenho aqui o meu link, meu da reta final. Eu vou utilizar, ao invés de utilizar um href aqui, eu vou dizer, eu vou colocar aqui JavaScript. Digamos que eu vá utilizar só no meu nome. HTML, eu vou colocar isso que eu... Isso não é uma boa prática, como eu já falei pra vocês. Uma boa prática é você criar um arquivo externo, usar o script com o src e aplicar aqui o teu arquivo externo. No teu arquivo externo, você escreveu o código JavaScript, para que você consiga fazer a separação de responsabilidades.

Mas no início da internet, nos primórdios, a gente tinha esse esquema de utilizar JavaScript inline, e até hoje isso aqui ainda funciona. Não é uma boa prática, mas em alguns momentos pode ser que você precise disso. É interessante você saber, que você vai ver essas diferenças por aí.

Como é que eu utilizo um evento inline? Bom, eu quero colocar um evento click no meu nome. Eu posso utilizar aqui: coloco onclick aqui. Eu vou utilizar o onclick, que você coloca sempre na frente. Você vê que aqui você tem vários outros eventos. A gente vai utilizar o onclick porque até agora não te ouviu falar sobre o clique. A gente vai passar aquela mesma função. Ou seja, quando eu clicar no a, ele vai executar a função boom.

Eu não preciso passar javascript, porque o que vier aqui dentro desse evento onclick já é JavaScript. Href, como não é isso queríamos, por padrão aqui ele esperaria uma URL, uma passagem, e vice competidores pelo nome. Então não há nada aqui. Já são padrão, ou não vai fazer nada, e vai executar o boom. Se você for atualizar minha página aqui, tem que ele executou boom e não fiz nada.

Se eu colocar a mão ela aqui Marrakech, por exemplo, deveria mostrar que não é possível clicar aqui. Olha só, ele mostrou. Ele fez o clique e depois ele direcionou. Depois ele fez a ação do href. Então, conclui que ele vai fazer um clique informal do botão, a ação do href depois. Se você colocar o javascript em dois pontos aqui, e ali, script, javascript dois pontos, o que vai acontecer? Ele vai simplesmente ignorar a ação padrão do link. Ele simplesmente ignora e não direciona para o href.

É o mesmo que você criar lá o evento, criar um... como .querySelector, e pegá-la e fazer a .addEventListener, passava aqui que o Google, por exemplo. É a mesma coisa que você ia fazer isso aqui. Tirei o onclick aqui. Coloquei no href como algo como RS aqui, para você visualizar. E agora eu estou pegando lá. Estou adicionando um evento clique nele, faça uma foto, que no final depois vai ver o que significa isso, falso.

Estou querendo aqui na função... a função pode receber um evento aqui, porque ele está... é a função de callback do evento. Ele disse: eu posso fazer com que o evento fique de fora. Ou seja, ele vai parar a ação padrão, e depois vai fazer o alert. Clique aqui. Ele executou o boom e não interessando. Se vou tirar o preventDefault e executar novamente, eu clico, ele faz o boom e direciona. Basicamente a mesma ação.

A diferença é que [é] boa prática você separar o JavaScript, porque você não faz o código ficar dependente de JavaScript. Aqui ele pode ter a ação normal... que ele pode ter ação normal e direcionar para onde for, e ter escrito no próprio JavaScript como uma seção específica de... se você colocar o preventDefault. Então você sabe que você tem controle total do teu código JavaScript, porque aqui um escrito. Então você tem que ter um código. O controle do escrevo no teu código JavaScript de... beleza?

Só que, da mesma forma como os lá, você não deve utilizar eventos inline. Ler o código é uma má prática. Como já falei, você não deve utilizar, mas é importante você saber que eles existem.

Hoje já falam um pouco mais sobre eventos, ainda hoje, para você conhecer mais algumas coisas em time, e conhecer também alguns outros eventos do JavaScript. Vamos ver como eles funcionam, e de que forma ele pode trabalhar com eles, para que você possa brincar com aquela lista toda de eventos que tem na MDN. Pode testar a semana inteira, essa semana, para poder aprender e entender como é que funciona nos eventos de... beleza? No próximo vídeo. Nos dê um abraço.
