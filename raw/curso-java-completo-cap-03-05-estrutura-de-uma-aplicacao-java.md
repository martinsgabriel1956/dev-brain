# Estrutura de uma aplicação Java

Muito bem, pessoal, vamos falar agora rapidamente sobre a estrutura de uma aplicação Java. Tudo isso que a gente for falar aqui vai ficar mais claro daqui a pouco, quando a gente for ver na prática, mas, como a gente tá na introdução, é importante nós falarmos sobre esses conceitos.

## Classe

Vamos lá, então. Java é uma linguagem orientada a objetos, e a unidade lógica básica de um programa orientado [a] objetos é [a] classe. Todo código em Java tem que estar dentro de classes.

## Pacote

Depois da classe, nós temos o conceito de pacote, o package, o pacote. Ele é um agrupamento lógico de classes relacionadas. Como assim? Na minha aplicação eu posso ter vários tipos de classes. Eu posso ter, por exemplo, classes que representam entidades do negócio, como Produto, Cliente, Pedido. Essas classes, que são entidades, eu posso criar um pacote para elas chamado de entities, por exemplo, para agrupar e organizar minha aplicação.

Da mesma forma, eu posso agrupar as classes que representam serviços em outro pacote. Classe de serviços seria um serviço de e-mail, ou um serviço de pedidos, um serviço de login e assim por diante. Muito bem. Aqui tem um outro tipo de classe, que seriam os repositórios, que são as classes para acessar os dados.

## Módulo

Depois do pacote, tem um conceito de módulo, que foi introduzido no Java a versão 9 em diante. O módulo, ele é um agrupamento lógico de pacotes relacionados. Então agora, a partir do Java 9, eu posso agrupar pacotes e classes num conceito chamado módulo.

Aqui eu coloquei um exemplo que seria um módulo financeiro. Então eu posso ter ali entidades, serviços, repositórios, tudo relacionado ao financeiro. Eu agrupo isso em um módulo. Eu dei um outro exemplo aqui, que seria o módulo de gráficos. Vamos supor que você tem uma biblioteca gráfica lá, com gráficos 3D e gráficos 2D e utilitários. Então você pode agrupar isso também em um módulo para organizar sua aplicação.

## Agrupamento lógico e agrupamento físico

Aqui eu coloquei também uma observação: runtime é o agrupamento físico. Como assim? Quando a gente fala que o agrupamento é lógico, isso significa que o agrupamento, ele está num nível conceitual, é o nível de código. Agora, esses agrupamentos lógicos, eles podem ser compilados e gerado o build ou runtime, que seria o agrupamento físico, que estaria representado por arquivos. E então cada build ou runtime, ele é uma unidade física que pode ser instalada para rodar nos dispositivos.

## Aplicação

E, para finalizar, eu tenho a minha aplicação. A aplicação, ela é um agrupamento de módulos relacionados. Então, por exemplo, eu posso ter um sistema de comércio eletrônico que ele é composto por vários módulos.

Então é isso, pessoal. Um grande abraço. Bons estudos e até a próxima.
