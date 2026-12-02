# Percorrer o DOM, métodos, parte 2: removeChild, replaceChild, createTextNode e createElement

Olá, voltamos com o curso JavaScript Ninja. Eu sou o Fernando Daciuk, que nós estamos vendo alguns métodos do DOM, da API. Um método que nós vamos conhecer agora é o removeChild. Basicamente, remove um filho, ou remove um elemento filho, e você vai passar quem é esse elemento filho, por parâmetro.

## removeChild

Muito duro... murchar, como é que funciona? Então, até lá, e eu quero remover, por exemplo, largar o dedo. Como faço? O meu header aqui tem um h1 selecionado, e que eu vou fazer: header.removeChild, e agora, basicamente isso. Eu tenho um header.removeChild, porque eu vou remover o filho, ou filha, que eu vou me removê-la, do que é o primeiro elemento do header. OK. Feito isso, quando eu atualizar minha tela, se vê que ele aparece no título e depois já é removido do DOM. Então ele é arrancado daqui. Eu tenho aqui [o header], e não tenho mais o h1 no header. Beleza?

## replaceChild

O próximo é o replaceChild. Ele vai fazer o quê? Ele vai substituir, vai trocar, vai fazer um replace, isso, tá? Então vou pegar... vou passar por parâmetro tinha o novo filho, que eu tive o filho que vai ser... que vai ser trocado, tá? O novo e o child que vai ser trocado.

Então, como é que eu faço isso? Então, digamos que você tem lá um header. Aí eu vou fazer um clone do meu header e vou substituir o footer. Como faço? Para o meu footer: document.querySelector, em que a classe do footer está... não, onde aquilo ali, a classe também falta. Então tem o main-footer aqui. Que eu vou fazer? Eu vou fazer um replaceChild aqui dentro do main. Então vou usar aqui... isso não entra aqui para você visualizar.

Eu vou fazer... vou substituir o meu footer pelo meu header. Com o meu header vai ser o cara que vai entrar no lugar do meu footer, que eu vou fazer o replace do meu footer por meio dele, ok? Se olhar na tela: ou simplesmente pegar o header, ele jogava no lugar do meu footer. E que ele vai se atualizando aqui: ele simplesmente tira o header de lá e joga no lugar do footer.

Se eu for ver aqui na minha main, olha: não tem uma main-content aqui. Como eu peguei um elemento já existente, que é o header, ele remove do lugar onde ele estava, e eu deveria ser substituído pelo meu footer. Então ele removeu o footer e colocou o header no lugar.

E se eu quiser manter dois headers? Eu como faço? Aí eu faço um clone do meu header, para mim. Cadê o header? cloneNode, passou para true, ele copiou o conteúdo também. E daí ele vai jogar o meu header aqui, né? Ao invés de fazer um replace do meu footer por mim, eu faço o replace para o clone. Isso vai fazer o quê? Vai fazer ao manter dois headers na minha página. Então tem aqui o título da página, um título da página. Você vê que aqui dentro do main tem um header e tem um header. Ou seja, ele removeu o footer, porque ele fez a substituição, fez o replace aqui, dos dois lados. Beleza?

## createTextNode

O próximo método é o createTextNode. Faz exatamente isso que ele disse que ele faz, que é criar um nó de texto. Como faço para criar esse nó de texto? Basicamente utilizando o createTextNode. Eu posso criar um texto aqui. Só fazendo uma correção, o que acontece: o createTextNode é um método do document. Então ele vai criar um texto, que eu preciso atribuir [a] uma variável, por exemplo.

Então vou colocar aqui: var newText. Vou criar aqui: document.createTextNode. Vou criar um novo texto, com um texto ali chamado "Opa". Vou fazer o quê? Vou dar um append main... vai adicionar o meu newText. Questionou o editor. Então vai adicionar o meu newText no main, fazer um append. Sei que aqui eu criei um text chamado opa. Ele deve aparecer aqui na nossa página. Olha só: logo depois o footer, porque ele tem um append, que aparece logo depois do último elemento. Então o createTextNode é um método de document. Beleza?

## createElement

E outro método que a gente vai ver é o document.createElement, que ele faz: ele cria o elemento que você passa uma tag. Ele cria um novo elemento para você. Então, o que é que você pode fazer? Como é que te utilizei? E disponibilizar aqui um var newP, por exemplo. Vai criar um parágrafo: document.createElement, vou criar um elemento p.

Vou fazer o quê? Vou usar o newP, que ele já é um elemento. Ele não está inserido ainda na nossa tela, mas eu já posso manipular ele como objeto. Então: newP.appendChild, ou seja, vou adicionar o texto nesse meu p. E vou mudar o texto aqui pra "[novo] p". E depois eu vou dar um append do meu p no meu main.

Então o que acontece? Eu criei um novo p, criei um elemento, dei um appendChild do novo texto, ou seja, eu vou colocar um texto dentro do p, e vou colocar o novo p dentro do main. Ou seja, dentro do main vai aparecer agora um parágrafo escrito "novo p". É isso que é pra acontecer, pelo menos, pelo que acontece. Apareceu aqui: novo p. Como dar um inspect aqui, pra [ver] se criou? Era só... criou o parágrafo pra gente.

Então você vê que o createElement, ele que consegue criar o elemento, que você consegue manipular esse elemento antes mesmo de ele entrar no [DOM]. Você consegue criar qualquer tipo de elemento, manipular ele como você quiser, como você precisar. Beleza?

Bom, no próximo vídeo nós vamos continuar falando sobre... agora nós vamos ver sobre atributos. Beleza? No próximo vídeo, a gente continua. Um abraço, e até.
