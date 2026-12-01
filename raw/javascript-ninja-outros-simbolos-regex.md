# Conhecendo outros símbolos usados na regex

Voltamos com o curso JavaScript Ninja. Eu sou o Fernando Daciuk, e após a revisão do desafio da semana 18, nós vamos continuar o assunto sobre expressões regulares, pois ainda temos algumas coisas para ver de bom gosto de expressões regulares.

Ele é um assunto bem grande, bem vasto, está para fazer um curso inteiro só de expressões regulares. É o que a gente vai ver aqui. Ainda que essa é a última parte de expressões regulares, vai ser ainda alguns caracteres importantes pra gente entender como funcionam as expressões regulares. Mas provavelmente não... Nós não vamos ver tudo, mas vamos ver e boa parte deles. Basicamente aquilo que você vai precisar no teu dia a dia de expressões regulares. Se você se interessar mais por esses expressões regulares, você pode continuar estudando por conta própria com essa base que você está tendo aqui. Você já vai, já vai conseguir fazer bastante coisa que fez com expressões regulares.

## Início de string: o circunflexo

Beleza, boa. Então, o próximo passo é termos um caractere de início de string. Qualquer caractere de início de string é o circunflexo, o acento circunflexo.

Só que na aula anterior a gente viu com acento circunflexo, ele serve pra fazer negação dentro de uma lista. Lembro que eu comentei que o circunflexo, ele precisa estar dentro de uma lista para fazer a negação. Por quê? Porque fora de uma lista ele vai funcionar como um caractere de início de string. Vamos ver como funciona isso.

Bom, eu tinha aqui naquela regex que a gente viu no meio artístico, né. Quem estava fazendo, por exemplo... Eu vou só abrir uma nova aba. Vou duplicar aqui só pra gente poder ter uma visualização melhor.

Então, basicamente, o que acontece: eu vou fazer, não pegar um formato global, que eu vou fazer ele fazer um match aqui. Então, por exemplo, com alguma tag. 4 Galvão, por exemplo. Eu tenho alguma outra que eu posso usar o g para verificar. Ele é só fez o match como está.

Então o que acontece? O início de string, ele vai dizer o seguinte: se eu, por exemplo, colocar a tag p aqui, certo, ele vai capturar a tag de p no meio da string. Mas se eu quiser verificar se p tá no início da string, como é que eu posso fazer isso? Ele quer que eu estou começando a minha regex com abertura de tag p. Como eu faço, então, pra saber se o p, ele realmente está no início da minha... Eu vou utilizar o circunflexo, tá. Logo... Lógico que no início dessa string ele vai verificar se o p está no início dessa string. Eu tenho um p no início dessa? Não, não tenho. Mas eu tenho alguma tag começando aqui com abertura de tag, ou com o sinal de menor? Sim, eu tenho. Ou seja, a string que começa com esse valor.

Então, se eu quiser fazer uma captura usando no início, eu posso utilizar o circunflexo, está. Aqui ele não vai casar com qualquer outra letra ou com qualquer outra palavra que não seja aquilo que está no início da string.

## Fim de string: o cifrão

Então esse cara que representa o início de string, está. Cifrão, dentro da regex, ele representa fim [de] string.

Então, basicamente, o cifrão vai casar com aquilo que foi fim de string. Como é que eu utilizo? O cifrão, novamente, vai ser a última coisa que você vai adicionar.

Então, por exemplo, eu quero que o erre é o fim da string, não o fim da minha string. Esse cara aqui é o fechamento da tag, ou sinal de maior. Se eu perguntar aqui a final da string, sinal de maior, isso aqui na verdade está perguntando se depois do final da string ainda tenho um sinal de maior. Entendeu?

Então, na verdade, você nunca vai utilizar dessa forma. O final da string vai ser sempre depois. E aqui você vai usar o final da string: ele vai ver se a tua, a tua string, ela termina com esse caractere aqui que vem antes do final de sua entrada.

Então aqui eu estou verificando se o final da string termina com o sinal de maior, que eu estou fazendo match aqui, porque, sim, a string termina com o sinal de maior.

Então, como faço para testar o início e o fim de uma string? Eu posso testar se ele começa, por exemplo, com o sinal de menor, seguido de qualquer coisa, e se ele termina com o sinal de maior. Termina aqui com cifrão. Então isso é que eu consigo fazer um casamento. Se eu quiser fazer o match... Quero fazer um match do início da string pra ele pegar aqui o início. Então ele fez um match com o sinal de maior. E se eu quiser fazer o match com o final da string, para dizer que ele tem que finalizar com fechamento, então consigo também fazer o match com o fechamento desse. Ele vai fazer o match total, mas ele vai fazer duas capturas: da, a captura aqui do início e do final. Isso aí, está.

Então: circunflexo, início de string, e cifrão, no final de string. O circunflexo dentro de uma lista: aqui eu pego todos os números. Com circunflexo e digo que eu não pego, eu não quero nenhum número. Com o primeiro caractere não é o número, então ele casou. Se eu quiser fugir aqui, ele vai casar com todos que não são o número, está. Bem simples.

## Flags: g, i e m

E também o próximo: flags g, i, m. M de multiline. Bom, a gente já viu as flags g e i.

Quem tiver a flag g, ela casa globalmente. Ou seja, ela faz um casamento. Por exemplo, quero pegar todas as letras t aqui do meu texto: eu utilizo o g. Se eu não utilizar o g, ele pega somente o primeiro resultado, ele faz o match com o primeiro aqui. Se eu usar o g, ele vai fazer o match com todas as tags d aqui do meu texto.

Mas eu queria pegar essa tag team aqui também. Eu faço o T, T maiúsculo. Não, posso fazer dessa forma. Ou simplesmente posso colocar o t e usar [a] flag [i] para dizer: ok. Ou seja, estou ignorando se ela é maiúscula, minúscula. Eu quero que ele pegue independente de ser maiúsculo ou seja minúsculo. Então é isso que ele está fazendo aqui. Quero, quero que ele pegue t. Quero que ele pegue também users que so maiúscula, minúscula. Ou seja, independente da forma como eu passar aqui, se usar o i, vai ignorar. Vai fazer o ignore case: ele vai ignorar o minúsculo, vai pegar só a letra.

Então, basicamente, era isso. Aqui seria a mesma coisa de eu fazer uma lista, por exemplo, com t minúsculo, T maiúsculo e minúsculo e o email esse contato. Seria basicamente a mesma coisa que eu utilizar... E eu posso utilizar somente o t, tanto minúsculo como maiúsculo, ele vai funcionar do mesmo jeitinho daquela pessoa, da mesma forma, porque o que ele faz: ignore case. Isso é o i. E o m? O m, multiline, que significa multiline. Ele, por exemplo, se eu tiver uma tag quebrada.

Olha só, a tag quebrada. Basicamente ele vai fazer a captura em mais de uma linha. Só aqui você pode ver que o meu, com m, ele continua fazendo a captura. Só que a diferença maior é do multiline quando eu utilizo o caractere de início de linha. Então o início de string, o caractere circunflexo, quando eu utilizo com m, ele faz, na verdade, um início de linha. Se eu perguntar aqui se a linha começa com esse cara, olha só: ele vai casar com três caracteres agora, ao invés de casar com um só. Se eu tirar o m aqui, ele vai procurar somente no início da string. Essa que é isso aí.

E se eu não usar o m, ele vai procurar o sinal de menor somente no início da string, que ela começa. Agora, a utilizar o m e dizer que é multiline: então cada linha vai ser uma string que ainda vai tentar... cada estado da linha vai ser uma string que ele vai tentar casar.

Eu posso utilizar aqui. Claro que eu tenho que utilizar o g pra o match não [ser] somente com o primeiro. Você utilizar o g e o m. Não preciso do i, porque não é uma letra S aqui. Mas utilizando o g e o m, ele vai fazer a busca global na string, e ele vai casar com todos os resultados, ou todos os inícios de linha.

Eu posso dizer que isso aqui é seguido de qualquer coisa, né, e finaliza com o fechamento. Então você pode ver que ele vai casar com os três. Ele vai fazer os três casamentos aqui. Se eu quiser fazer a captura, eu posso fazer a captura aqui desse cara, que é o final de linha. Olha só: eu vou fazer uma captura, que ele faz 3 capturas. Eu posso fazer a captura aqui também com o início da linha. Então eu iria fazer 3 capturas de início e de fim de linha, porque ele está casando multiline. Se eu tirar o multiline, aí que ele vai fazer: ele vai tentar fazer o casamento aqui de início, ele tenta fazer uma global, seguido de qualquer coisa, mas ele não vai conseguir, porque eu não estou utilizando o multiline. Que beleza.

## O sinal de interrogação: opcional

O próximo é o sinal de interrogação. Bonitinho, com sinal de interrogação. Ele também representa... Ele também representa um ou zero caracteres daquele jeito que ele funciona, mais ou menos como repetidor, mas ele pode ser 1 ou 0 caractere, aquele que vem antes dele, certo.

Então, por exemplo, se eu quiser pegar aquilo... vou voltar a minha mensagem. E se eu utilizar, por exemplo, eu quero que ele pegue a letra g globalmente. Aqui tem um g. Eu ver o y: eu não tenho aqui, não tenho o y. Mas eu quero que ele pegue o y seguido de qualquer coisa, ou seja, ele vai fazer o match com o y ou sem o y. Então você vê que ele faz 75 matches. Aquilo, ele fez match com todos os caracteres que são g, ou não, só o y. Então, independente se eu tenho esse cara, é uma vez ou nem uma vez, que ele apareça com a interrogação.

## Repetição gulosa e não gulosa

Só que quando você utiliza ele após os repetidores, ou um repetidor, ele faz uma repetição não gulosa. O que é a repetição gulosa e a repetição não gulosa? Bom, vou explicar para você. Que você lembra da nossa regex que faz, que pega os nossos, as nossas tags de abertura e de fechamento. Então quando a gente fez para ele pegar todos os caracteres, certo, e depois pegar o fechamento da tag. Você lembra do exercício que fez aqui? Para ele funcionar com o fechamento da tag... não está funcionando aqui. Esse aqui do barra deve estar. Então, basicamente, acontece: quando você casa, eu casei, eu casei aqui com abertura, certo, casei com qualquer caractere que vem depois, casei aqui com o fechamento.

Bom saber que eu não precisaria ficar aqui pra casar com todos os outros caracteres, certo, porque ele fez uma captura gulosa. Ou seja, ele vai pegar o máximo de caracteres possível que ele conseguiu casar. O que isso significa? Significa o seguinte: se eu voltar aqui, por exemplo, e fizer uma captura com esse cara, se eu fizer uma captura aqui no início e fizer uma captura aqui no fim, já estou pegando aquelas duas tags. Eu pego a tag de abertura e fechamento. O que vai acontecer? Olha só como aquele casa aqui: ele casou com o h1 que está no início. Depois ele vai, porque vai verificar qualquer outro tipo de caractere seguido de um fechamento de tag, ou o sinal de menor, que ela só como último sinal de menor do footer. Ele só vai casar com o footer no final. Ou seja, ele vai fazer uma captura gulosa: ele vai capturar o máximo de caracteres possíveis, se ele quiser, caso ele puder capturar até.

Eu poderia utilizar essa expressão aqui para fazer ele capturar somente até o h aqui, já que eu tenho também o fechamento. Ou estou dizendo que eu quero que ele basicamente case com esse cara aqui, mas ele está casando aqui com o final do footer. Como eu faço pela casa? Bom, a gente viu que da última vez lá a gente pode fazer uma lista e negar o caractere de abertura. Aí ele vai fazer o match aqui com até o final, até porque eu estou dizendo qualquer caractere menos esse. Ou eu posso também utilizar o interrogação, que ele vai fazer uma captura não gulosa. Que a captura não gulosa, ele vai capturar o mar com o mínimo de caracteres necessários pra fazer o match.

Então o que eu estou dizendo aqui? Eu estou dizendo que eu quero o campo, que eu quero capturar, fazer uma captura aqui da abertura de tag, seguido de qualquer letra, seguida do fechamento, vá até que ele vai pegar o lugar aqui, vai fazer o match pra mim, certo. Aí depois eu vou dizer que é seguido de qualquer outro caractere. Lembre que o ponto não representa qualquer outro caractere menos quebra de linha. Quantas vezes for necessário. Por isso ele casou até o fim do footer.

Só que eu quero que ele faça uma captura não gulosa. Ou seja, eu coloco a interrogação aqui para dizer que isso é uma captura não gulosa. Ou seja, ele vai casar somente até os caracteres que eu preciso. Ou seja, como o próximo caractere, que é o caractere de abertura, pegue de novo para fazer o fechamento aqui, então ele vai casar somente até ele deixar o primeiro caracteres. Entendeu? Estou no mercado somente até aqui. E vai fazer para mim a captura correta.

Ou seja, se eu não utilizar esse cara aqui, ele vai capturando para mim até o fim. Ou seja, até aqui, até onde ele viu que não tem mais para capturar, aí ele para de capturar e começa a fazer o restante da regex aqui, que essa segunda captura, que é o fechamento no footer.

Então o caractere de interrogação, ele tem dois usos. O primeiro: quando utilizado com um caractere, ele representa que aquele caractere pode ser incluído ou não. Eu quero fazer um match com o zero ou com o um daquele caractere. Ou, se utilizar ele logo após um repetidor, ele vai fazer a captura não gulosa. É basicamente para isso que ele serve.

## Agrupamento sem captura

E a gente tem também o cara que é e que representam somente agrupamento sem capturar. O que isso significa? Bom, isso significa basicamente o seguinte: eu quero fazer um agrupamento sem capturar aquilo. Que quer dizer isso? Por exemplo, digamos que eu queira pegar todos os deixou ver que tem mais de um jogo. Se eu quero pegar o footer... Eu quero pegar em todo o lugar onde tenho um ou seguido de outro estado, e eu quero fazer isso. Ou eu quero que ele traga isso como liberdade. Quero aquele que ele me traga as palavras, ou o fechamento aqui do footer... Eu quero que ele me traga... Melhor: vamos dar o exemplo aqui do junho, que eu acho que ficou mais claro, em junho e julho. A escola fica mais claro pra gente entender essa parte aqui.

Como faço para casar em junho ou julho? Eu posso fazer em junho ou julho, certo. Poderia fazer dessa forma para casar em junho ou julho. Ou, como a gente viu no exercício, eu posso casar já está ou... o n ou l, eu posso colocar em um agrupamento: n ou l é seguido do h. Sabe o que acontece? Eu posso utilizar essa forma, como posso utilizar a lista, como a gente viu lá no exercício: o n ou l. Ele vai casar com junho e vai casar com julho.

Só que quando eu utilizo a captura, por exemplo, se eu utilizar os parênteses aqui, que vai fazer o grupo e a captura. Nesse caso, porque eu bem esse cara, estou dizendo ou ele. Porque se eu não utilizar o grupo aqui, o que é que vai acontecer? Ele vai procurar por jun ou é legal. Mas não é isso que eu quero. Eu quero que ele procure por j, o, seguido de um n ou l, seguindo o jogador. Então o que é que eu vou fazer? Pegar o n ou l, ele é agrupado, certo. Só que esse agrupamento, eu quero somente que ele faça somente... Eu não quero fazer captura, está. Aqui estou fazendo captura. Como eu faço para usar o agrupamento sem captura? Porque esse agrupamento com os parênteses, ele faz agrupamento e captura ao mesmo tempo.

Se eu não quiser fazer uma captura, no início do meu grupo eu coloco o sinal de interrogação e dois pontos. E olha só: que ele não faz captura, mas ele faz o match corretamente, como eu precisava. Para deixar um pouquinho mais complicado do que já estava. Você acredita que se ele é bem, bem explicadinho mesmo. Só que quando você passa a entender, você vê que ele tem um poder muito grande para você utilizar, pra você fazer tratamento disto. É também importante você entender essa parte, quem está passando aqui e agora.

Então, olha só: eu consigo fazer um match com junho, julho, sem negar fazer a captura, utilizando a interrogação e dois pontos. Lembrando que isso aqui só funciona dentro do grupo, ou seja, dentro de parênteses. Beleza. No início do parênteses aqui significa que não vai significar que é ou é o parente ou não. Porque como eu tenho a interrogação e dois pontos junto, eu estou dizendo que esse grupo aqui, na verdade, eu só estou agrupando, não quero capturar. Eu quero saber... Se eu quiser capturar o h ou, por exemplo, eu consigo, consigo. Eu posso fazer uma captura normal. Ele fez o match só com os dois gols, que é o do junho e do julho. Se eu não quiser capturar a uma coisa, coloco interrogação e dois pontos, ele não vai fazer a captura. Beleza, vai fazer só o agrupamento, ok.

## Referência dentro da regex: barra um, barra 2

Bom, é o próximo, que é referência dentro de regex, que é o barra. Vou te dar um beijo Valentina 2. É basicamente como a gente faz quando utilizo o replace. Então, se eu voltar aqui, já tinha... utilizar aqui. Essa gente estava usando o mesmo. Então, basicamente, é aquela segue.

Então, por exemplo, imagine que você queira fazer um casamento, né. Aqui ele está casando com as tags. Eu vou remover a captura da tag. Digamos que você queira fazer o casamento... Digamos que você queira aquilo, eu estou fazendo uma captura da política, não trouxe nada que ele está fazendo match com a expressão regular. Mas digamos que imagina que isso aqui é uma tag. Isso aqui é o texto dentro da tag. Isso é um fechamento da tag.

Então vou fazer assim, que ele casar somente com até mesmo o texto, está. Digamos que você quer garantir... Digamos que eu vou utilizar captura gulosa mesmo, mas eu quero garantir que esse cara aqui, que é o fechamento da tag, ele tem o mesmo nome da captura do início da tag. Então o que eu posso fazer? Basicamente, eu vou utilizar a captura aqui para esse cara. Ele vai fazer o match aqui com uma mulher que está no início da tag. Ele fez o match com o nome, que é o avião.

Agora quero garantir que o fechamento da tag aqui também se ele jogar. Porque se eu tentar capturar esse cara aqui, olha o que vai acontecer. Como a gente viu lá... coloquei o palito no lugar errado aqui... como a gente viu lá, se você tirar aquilo, a barra do final, e capturar só o nome. Então aqui ele casa com h1, aqui ele casa com o footer. Como que eu faço para garantir que ele vai casar com exatamente o mesmo nome da tag? Bom, eu posso utilizar aquele cara que barra um, barra 2. O que ele vai fazer? Ele vai fazer a captura de uma outra forma.

Só sei utilizar o operador guloso, mas o que eu estou dizendo: que eu quero fazer a primeira captura, que você quer... Não precisa necessariamente de uma captura, mas estou fazendo pra você poder visualizar aqui no match a captura que ele tá fazendo. A primeira captura, ele tá fazendo, pode ser uma palavra qualquer. E aqui eu estou dizendo que eu quero que ele feche até alguém exata com exatamente a referência da primeira captura. Então essa foi a primeira captura, que foi legal. Eu quero que ele termine com o ladrão. Então eu penso aqui: olha só que legal, você consegue pegar a abertura e fechamento exato da tag. Esse é um exemplo bastante usual, bastante comum, de você... que você pode utilizar. Você pode fazer o match exatamente com a referência.

A gente viu lá no JavaScript que você consegue utilizar o cifrão no replace, se você consegue utilizar $1, $2 para fazer o match como as primeiras referências, a primeira captura e a segunda captura aqui. Só que você consegue também fazer isso dentro da regex, que é utilizando o barra. Se você quiser uma outra captura, por exemplo, esse texto aqui, eu quero que ele seja uma outra captura. Então eu vou ficar aqui venceu dois. Se eu quiser que ele case, fique com barra 2, eu posso passar aqui. Claro que ele não vai casar, porque não tem essa referência aqui, mas o barra 2 ele vai ser exatamente o texto que está dentro da tag.

Então isso aqui é só para você entender, pra você ver que é bem simples de você fazer isso, porque você consegue manter esse padrão, que tem muitos casos de uso mais simples, de se usar HTML ou XML ou qualquer outra, está aí, que você pode utilizar e você precisar fazer o match exatamente como uma captura específica. Então você consegue utilizar o barra um, barra 2, que ele vai fazer exatamente com aquela captura. Beleza.

Vou tirar, extrapolou bastante o tempo. Decidiu no próximo vídeo e vai continuar falando um pouco mais sobre regex. Beleza. Abraços e até.
