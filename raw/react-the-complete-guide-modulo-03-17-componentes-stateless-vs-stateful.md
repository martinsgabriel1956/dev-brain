# Componentes stateless vs stateful

Nas últimas aulas, aprendemos muito sobre state e props, e você aprendeu que todo componente recebe props e que, desde o React 16.8, você também pode gerenciar state em todo componente. Antes dessa versão, você só podia gerenciar state em componentes baseados em classe.

## Stateful e stateless

Agora, de qualquer jeito, não importa se você está criando um componente com a palavra-chave class ou como um componente funcional, se você está gerenciando state nele, seja com a propriedade state e this.setState, seja com o hook useState do React, não importa qual das abordagens você está usando, você pode diferenciar seus componentes em componentes stateful e stateless. Um componente stateful é um componente que gerencia state, não importa se está usando o hook useState ou uma abordagem baseada em classe com a propriedade state.

Um componente como o do arquivo Person.js, ou seja, este componente Person, é um componente stateless, porque não tem gerenciamento de state interno, e é uma boa prática criar o máximo possível desses componentes stateless, também chamados de burros, porque não têm lógica interna, ou de apresentação, porque apresentam algo, exibem conteúdo, eles só recebem dados externos e os exibem de forma estruturada; é uma boa prática usar o máximo possível desses componentes stateless, burros, de apresentação na sua aplicação.

## Containers

Os componentes stateful, então, sejam baseados em classe com state, sejam funcionais com useState, também são chamados de componentes inteligentes, ou componentes containers, porque contêm o state da sua aplicação; desses componentes, você só quer ter alguns. Bem, claro, isso depende do tamanho do seu app; se você tem um app com milhares de componentes, você também vai ter vários containers, ou seja, componentes stateful. Mas a ideia é que você se restrinja a uma configuração em que tenha bem mais componentes funcionais de apresentação do que componentes stateful.

## Por quê

Agora, por quê? Porque isso torna seu app mais fácil de manter e gerenciar. Você tem um fluxo de dados claro, e fica muito claro onde fica sua lógica principal e onde seus dados mudam e então são distribuídos para o resto do seu app. Então, se alguém, incluindo você mesmo, algum dia precisar mudar algo no app, fica claro onde fazer essa mudança. Se todo componente no seu app gerencia seu próprio state, você rapidamente acaba com código espaguete, em que todo mundo está fazendo tudo, e isso pode tornar seu app muito difícil de reutilizar, de manter e assim por diante.

Então tenha o máximo possível de componentes puros, funcionais, de apresentação, e só use state, não importa como, em alguns poucos componentes selecionados, e tenha esses termos em mente, porque você vai me ouvir dizer componente container, ou stateful, ou inteligente, para os componentes stateful neste curso, e você também vai me ouvir dizer componente de apresentação, stateless ou burro, o que significa esses componentes, dos quais você deveria ter mais do que componentes stateful.
