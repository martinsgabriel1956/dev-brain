# Entendendo let e const

Vamos mergulhar direto nisso com let e const. Essas são duas palavras-chave que você vai ver muito neste curso, especialmente const. Let e const são formas diferentes de criar variáveis. Você conhece var: var cria uma variável em JavaScript. Agora, a questão é que algumas variáveis nunca mudam de verdade, elas são as chamadas constantes. Tecnicamente, porém, elas são... elas são todas só variáveis, porque o JavaScript só conhece var.

Com o ES6, uma versão do JavaScript, duas palavras-chave diferentes foram introduzidas, let e const. Var ainda funciona, mas você é fortemente encorajado a usar let e const. Let é, por assim dizer, o novo var: você o usa para valores variáveis. Let e const também mudam algo por trás dos panos sobre o escopo das variáveis. Mas a lição mais importante aqui é: use let se você quer criar uma variável que realmente é variável. Use const se você planeja criar um valor constante, ou seja, algo que você só atribui uma vez e nunca muda. E esse é o caso com mais frequência do que você imagina.

Neste curso você nunca vai ver var, você só vai ver let e const, e na maior parte das vezes é const. Então isso não deve te confundir: é simplesmente o mesmo que var, só que de um jeito mais moderno, e no caso de const, mostrando claramente que isso nunca vai receber um valor novo.

## Na prática, no JSBin

Agora, como isso sempre fica um pouco mais claro na prática, vamos dar uma olhada. Para isso, é melhor usar o jsbin.com, que é outro editor web que facilita digitar um pouco de JavaScript e ver alguma saída de console. Para isso, desative HTML e output ali em cima e, em vez disso, ative JavaScript e console. Agora, do lado esquerdo você pode escrever JavaScript de próxima geração, do lado direito você vai ver a saída.

Então ali podemos criar uma variável, myName, e defini-la igual a Max; console.log de myName; agora aperte Ctrl+Enter e você vai ver Max à direita. Provavelmente não é tão novo para você. Obviamente, podemos então definir myName como Manu e, se então fizermos console.log de myName de novo... também pode não te surpreender totalmente que, se você limpar e rodar isso de novo, vai ver Max da primeira instrução e Manu da segunda.

Agora, se você trocar var por let, nada vai mudar. Apertar run ainda funciona exatamente do mesmo jeito. Se você usar const, porém, assim, então limpar e rodar isso vai exibir Max, mas depois lançar um erro, já que tentamos reatribuir uma variável constante, o que é um nome meio estranho. Isso é const, e essa é a ideia por trás de const: você pode dizer que isso nunca deve receber um valor novo e, se você então, sem querer, escrever algum código onde o reatribui, você recebe o erro e, portanto, uma chance de melhorar seu código.
