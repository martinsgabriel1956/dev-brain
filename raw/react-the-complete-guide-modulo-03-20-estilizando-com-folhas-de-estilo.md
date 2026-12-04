# Adicionando estilo com folhas de estilo

Já aprendemos muito sobre o básico do React nas últimas aulas. Nossas aplicações ainda podem usar algum estilo extra, eu diria, porém. Por exemplo, estes componentes Person: seria legal se parecessem cartões e, portanto, fossem mais como objetos fechados. Agora não conseguimos realmente ver as diferenças, ou não conseguimos realmente ver as bordas entre este componente e os outros componentes. Então estilizar componentes é obviamente algo superimportante, e agora há duas formas de estilo que podemos implementar; vou te mostrar as duas.

## Person.css

Antes de tudo, vamos adicionar um arquivo Person.css ao nosso componente Person, e eu dei a ele o mesmo nome do arquivo JavaScript, só com uma extensão diferente. Claro, teoricamente, esse nome de arquivo é com você. Agora, uma coisa importante: qualquer código CSS que eu escrever aqui não tem escopo neste componente Person.js; é código CSS global.

Então vou definir uma nova classe CSS, que chamei de Person, com P maiúsculo; ainda assim, eu poderia adicioná-la em qualquer lugar na minha aplicação, já que é global, mas, usando o nome do meu componente, posso descartar o perigo de usá-la acidentalmente em outro lugar. Então vou simplesmente atribuí-la à minha div aqui: className, tenha em mente, não class, className é Person, uma string Person.

Agora, lá no arquivo CSS, posso agora mudar o estilo: talvez dar a ele uma largura de 60% e uma margem de auto, para centralizá-lo. Talvez também dar a ele uma borda de 1px solid #eee, um cinza claro, e uma box-shadow de 0 2px 3px e um cinza um pouco mais escuro, e vamos dar a ele um padding de 16px, talvez. Finalmente, vamos definir text-align como center, para centralizar todo o texto por enquanto.

## Importe o CSS

Salvo este arquivo CSS e salvo o arquivo Person.js, onde a atribuo como classe: nada acontece. Você sabe por quê? Bem, porque criamos nossa classe CSS no nosso arquivo CSS, mas, por padrão, e isso talvez seja algo que você não sabia, porque não é necessariamente intuitivo, mas, por padrão, nenhum arquivo é incluído no seu projeto, no código que é criado pelo fluxo de build. Você sempre tem que importar arquivos para colocá-los no jogo. Então importamos o componente Person no nosso arquivo App.js e também importamos o arquivo App.css aqui.

Agora, pode parecer estranho importar um arquivo CSS num arquivo JavaScript assim, mas, graças ao webpack, que é a ferramenta de build que no fim é usada por este pacote react-scripts que estamos usando implicitamente aqui, graças ao webpack, podemos de fato importar CSS em JavaScript, embora ele não vá realmente mesclar os dois arquivos nem nada assim; ele só fica ciente desse arquivo CSS e vai lidar com isso de forma diferente, vai basicamente importá-lo no nosso arquivo HTML.

Então, no Person.js, também vou adicionar um import de ./Person.css, e aqui você precisa da extensão do arquivo; você só pode omiti-la para arquivos JavaScript. Agora, com isso, você adicionou isto, você deixou o webpack ciente disso; ele agora vai adicioná-lo ao seu arquivo HTML e, por isso, se você agora voltar, vê que temos este estilo extra nos nossos componentes.

## As tags style injetadas

Você também pode ver isso se inspecionar seu código: temos a classe Person aqui e, se você rolar todo o caminho até a seção head aqui nas ferramentas de desenvolvedor, você vê que ali de fato temos essas tags style, que você não consegue encontrar no arquivo HTML da pasta public. Ali, não temos nenhuma tag style na seção head, só alguns links para o manifest e assim por diante, então nem para arquivos CSS. O motivo disso é que as tags style são injetadas dinamicamente pelo webpack; esta é a parte a que eu me referia com "ele gerencia os imports que você adiciona".

E esta última tag style aqui deveria de fato guardar sua classe Person, e ali você pode ver claramente que é uma classe CSS global normal. Você também vê aquela prefixação automática, porém, o que é muito conveniente, porque garante que não tenhamos que fazer isso. Podemos escrever o código CSS mais curto possível, ou necessário, e ele vai prefixá-lo automaticamente para funcionar no maior número de navegadores possível.

Então este é o estilo que configuramos; vamos talvez ajustá-lo um pouco mais, adicionando uma margem em cima e embaixo aqui. Então vamos talvez definir isto como 16px, para que tenhamos alguma separação entre nossos cartões; fica bem melhor. Agora temos as pessoas aqui; agora vamos também estilizar aquele botão, e vamos estilizá-lo de forma diferente, porque mencionei que há duas formas de estilo que conhecemos agora, pelo menos.
