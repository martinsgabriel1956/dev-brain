# Trabalhando com o React Developer Tools

Agora você aprendeu como ler e entender mensagens de erro e como encontrar erros lógicos. Às vezes você quer saber o estado atual do seu app React e, bem, você talvez consiga descobrir isso com o DevTools, mas pode ser inconveniente.

## Instalando a extensão

Felizmente, há uma extensão legal que você pode adicionar ao Chrome: o React Developer Tools. Vamos instalá-lo juntos. Você pode simplesmente pesquisar no Google por *react developer tools* e vai encontrar o repositório no GitHub, onde você pode aprender mais sobre eles, como usá-los, e pode até contribuir com o projeto, ou você vai direto à Chrome Web Store. Não, sem preocupações, eles são gratuitos na Chrome Web Store. Eu já os adicionei ao Chrome, mas você pode clicar em *Add to Chrome* se ainda não fez isso.

Depois de adicioná-los, você provavelmente precisa reiniciar o Chrome e, a partir daí, no Chrome DevTools, você deve encontrar duas entradas aqui, Components e Profiler, com este símbolo do React ao lado delas.

## A aba Components

E, se você clicar em Components, deve ver algo como isto aqui. Você vai ver uma representação dos componentes React atualmente renderizados na tela. Então, no momento, este é o meu componente App. Embaixo, você vai ver as props que este componente recebe e o state que este componente gerencia.

Agora, se eu clicar em Toggle Persons, vemos, portanto, todos os componentes Person aqui. Também podemos clicar neles para ver as propriedades que os componentes recebem, quais componentes os renderizam e assim por diante.

Você também pode logar um componente desses no console, para poder mergulhar nele com mais detalhes ali. Você também pode inspecionar o elemento do DOM correspondente, o que te leva à aba Elements e então te mostra qual elemento é renderizado por este componente concreto, e, claro, você também pode inspecionar o código-fonte. Você é levado à aba Sources, onde pode colocar breakpoints e assim por diante.

## Configurações e seleção

Você também pode ir às configurações aqui e ajustar isso um pouco. Ali você pode, por exemplo, mudar como as coisas são exibidas, de forma compacta ou confortável, se você tem modo claro ou escuro aqui. Você pode ir a Components especificamente e também destacar certos componentes de um certo tipo, se quiser, mas geralmente as configurações padrão devem estar ok.

Você também pode usar a ferramenta de seleção aqui, selecionar algo no DOM, e ela automaticamente seleciona o componente React responsável por renderizar aquela coisa. Então o React DevTools é uma ótima forma de mergulhar mais fundo nisso.

## Editando props e state

Mas você não pode só inspecionar coisas aqui, você também pode mudar coisas. Por exemplo, poderíamos mudar a prop `age` aqui e, portanto, aqui vemos 30. Também podemos, claro, mudar o state e definir isto como `false`, e tem o mesmo efeito que se clicássemos no botão de alternar.

Então é um ótimo lugar para brincar com seus componentes, testar diferentes states e props com facilidade, sem precisar fixar nada no seu código, e também é ótimo para inspecionar o que você tem na tela e entender o que está sendo exibido ali e por quê, e como as coisas funcionam juntas.
