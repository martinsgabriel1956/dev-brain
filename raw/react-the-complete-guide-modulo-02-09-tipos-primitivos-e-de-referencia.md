# Relembrando tipos de referência e tipos primitivos

Agora, ao longo das últimas aulas, eu te apresentei alguns dos recursos de JavaScript de próxima geração mais importantes, que você vai ver neste curso. Tem duas outras coisas que eu definitivamente também quero cobrir. Elas não são JavaScript de próxima geração, mas são recursos que você pode ter deixado passar ou esquecido, e é super importante tê-los em mente.

## Tipos primitivos: cópia do valor

O primeiro recurso, ou conceito, do JavaScript de que estou falando é o fato de que você tem tipos de referência e tipos primitivos. Se eu crio um number assim, então isso é um tipo primitivo. Isso significa que, se eu criar um segundo número, num2, e defini-lo igual a este number, então ele vai na verdade criar uma cópia real de number. Então num2, claro, agora, se eu registrar isso, também vai ser um. Mas ele vai ter copiado aquele valor um para num2. Agora, números, strings, booleanos: esses são os chamados tipos primitivos. Sempre que você reatribui ou guarda uma variável em outra variável, ela vai copiar o valor.

## Objetos e arrays: cópia do ponteiro

Objetos e arrays são tipos de referência, porém. Deixa eu te mostrar o que quero dizer. Eu crio meu objeto person, que só tem um name aqui, e agora crio uma secondPerson e atribuo person como valor aqui. Se eu der console.log de secondPerson e apertar run, ele vai imprimir o mesmo valor da primeira person, mas não vai ter copiado a person de verdade. Em vez disso, person, o objeto, é guardado na memória e, na constante person, guardamos um ponteiro para aquele lugar na memória. E se então atribuímos person a secondPerson, esse ponteiro vai ser copiado.

Podemos ver que esse é o caso se mudarmos person.name depois de tê-la copiado. Com isso, você esperaria imprimir Max aqui ainda, uma person com name Max, porque copiamos person, a guardamos em secondPerson e só depois mudamos o name. Porém, se eu limpar e rodar, você vai ver name Manu aqui, mesmo que eu esteja imprimindo a secondPerson. Então, para secondPerson, o name também mudou, e o motivo disso é que ele só copiou o ponteiro e aponta para exatamente o mesmo objeto na memória que person aponta. Então, se mudamos name em person, mudamos automaticamente para secondPerson.

Agora, isso é importante ter em mente, e é o mesmo para arrays: se você "copia", entre aspas, um array assim e então muda um elemento do array, ele vai mudar no array dito copiado também.

## Por que isso importa no React

Isso vai se tornar importante no React, porque pode levar a comportamentos inesperados se você copiar objetos ou arrays assim, porque você então pode manipular um objeto num lugar do app e, sem querer, manipular outro uso do mesmo objeto em outro lugar do app. Por isso, vamos aprender técnicas para copiar isso de forma imutável, o que significa que copiamos aquilo copiando de verdade o objeto, e não só um ponteiro. Para isso, podemos usar o operador spread.

Agora, podemos simplesmente criar um objeto person novo aqui e espalhar as propriedades de person. Isso vai puxar as propriedades e os valores das propriedades do objeto e adicioná-los a este objeto recém-criado aqui, e de fato criamos um novo, com as chaves. Agora, se eu apertar clear e run, ainda imprimimos um objeto com name Max, mesmo que tenhamos mudado o name para Manu aqui, porque agora realmente criamos uma cópia real.

Esta é uma técnica à qual também vou voltar mais adiante neste curso. Só é importante perceber e ter em mente que objetos e arrays são tipos de referência. Se você os reatribui, está copiando o ponteiro, não o valor. Por isso, se você quer fazer isso de um jeito de cópia real, vai ter que criar um objeto novo e só copiar as propriedades, e não o objeto inteiro. Isso é algo muito importante de ter em mente para este curso.
