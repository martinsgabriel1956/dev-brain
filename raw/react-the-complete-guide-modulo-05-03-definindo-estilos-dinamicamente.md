# Definindo estilos dinamicamente

Então, com os problemas que delineei na última aula, vamos ajustar dinamicamente o estilo do botão dependendo de estarmos prestes a mostrar pessoas ou não. Já demos uma olhada em como podemos renderizar conteúdo dinamicamente, como aqui com a instrução if, onde guardamos algum JSX numa variável e então mostramos essa variável no nosso template, ou na nossa função return aqui, eu deveria dizer.

Agora, como sempre, tudo aqui é JavaScript. Então, se atribuímos um style ao botão aqui, esta parte entre as chaves pode ser qualquer expressão JavaScript. Por um lado, poderíamos, claro, passar um objeto JavaScript aqui onde definimos os estilos, ou podemos, claro, recorrer à propriedade style, com licença, variável, eu deveria dizer, como fazemos, e poderíamos ajustar esta variável style dinamicamente, portanto.

## Mudando o objeto style no if

Basicamente aqui, este state showPersons: se este for true, isso significa que as pessoas podem ser vistas. Então, como delineei na última aula, o botão deveria então ter um fundo vermelho, porque um clique vai remover as pessoas. Por outro lado, a configuração padrão deveria ser não ter uma cor de fundo branca, mas uma verde, e talvez queiramos definir a cor do texto como branca, para que ele se destaque, com a propriedade color normal. Agora, se eu salvar isto, temos uma cor de fundo verde; se eu clico nele, vemos as pessoas. Agora que as pessoas estão visíveis, porém, isto deveria receber uma cor de fundo vermelha.

Então o que podemos fazer é, na nossa instrução if, que já temos, onde definimos uma variável persons, podemos, claro, fazer mais além de definir esta variável persons aqui. Depois de fazer isso, também posso recorrer a style e definir a propriedade backgroundColor, que o objeto style claramente tem, nós a configuramos aqui, como red, claro, simplesmente assim.

Então simplesmente entramos neste objeto style; não atribuímos um novo valor, então ele ainda é uma constante, mas atribuímos um novo valor a uma das suas propriedades, à backgroundColor, e com esta pequena mudança no lugar, já temos estilização dinâmica. Deixe-me recarregar esta aplicação: botão verde, botão vermelho, botão verde e assim por diante.

## Tudo é JavaScript

Então isto mostra uma coisa crucial, na qual você realmente tem que botar a cabeça para entender, se ainda não fez isso: tudo é JavaScript. Acho que já disse isto antes. Mudamos o estilo dinamicamente, assim como mudamos esta variável persons dinamicamente, assim como mudamos qualquer coisa dinamicamente; estamos falando de JavaScript aqui. Você pode manipular o objeto style com qualquer código JavaScript que quiser e, no fim, quando você então o vincula aqui, ele simplesmente vai aplicar isso, não importa como você o editou.

Esta é uma lição crucial, e isto te mostra como você pode atribuir estilos dinamicamente. Agora, e quanto a nomes de classe, porém? Podemos também defini-los dinamicamente, podemos passar uma lista de nomes de classe? Sim, podemos, e vou te mostrar como funciona na próxima aula.
