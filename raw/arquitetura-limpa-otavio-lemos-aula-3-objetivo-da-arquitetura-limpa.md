# Aula 3 – Objetivo da Arquitetura Limpa

E aí, galera, beleza? Qual é o objetivo da arquitetura de software? Parece o tópico, mas é bem simples: objetivo é minimizar os recursos humanos necessários para construir e manter um sistema de software.

A medida da qualidade do design é o esforço necessário para construir e manter esse sistema. Se esse esforço permanece baixo durante a sobrevida do sistema, então o design do sistema está bom. Agora, se esse esforço vai aumentando conforme o tempo, então quer dizer que seu design está ruim. Então, arquitetura de software: quando ela é boa, o esforço para o sistema é baixo, que quando ela é ruim, o esforço para manter é alto.

## O exemplo da empresa

Lá no livro Clean Architecture, Bob Martin usa um exemplo real de uma empresa para mostrar, real, que o objetivo da arquitetura é minimizar os recursos humanos. A gente vai ver que, nessa empresa, arquitetura não foi priorizada, [e] isso teve um grande impacto nos recursos humanos. Dá uma olhada.

Então, esse slide mostra o crescimento no número de engenheiros, né, desenvolvedores necessários para manter o sistema. Então a gente pode ver que no começo tinha poucos engenheiros, e esse número foi aumentando conforme o tempo. No final, aqui, a gente vê que tinha [mil e] duzentos desenvolvedores. De olhar para esse slide, parece que a coisa tá indo bem, não é verdade?

Agora, se a gente olhar para produtividade, em milhares de linhas de código, a gente repara que, mesmo com o aumento de desenvolvedores periodicamente, o aumento da produtividade não foi na mesma proporção, e foi a TIM. Assim tu tá aqui, parece que tem um platô aqui, em que a produtividade não está aumentando mais, mesmo aumentando o número de desenvolvedores. Ou seja, tá aumentando o número de recursos humanos, mas não tá aumentando a produtividade.

O gra..., o gráfico mais medonho é esse aqui, que mostra o custo de produção por release. Então aqui é o custo por linha de código. Ó como ele aumentou entre os releases. Então você pode ver aqui: na release oito, é quase 40 vezes mais caro produzir uma linha de código do que na primeira. E esse tipo de tendência não é sustentável. Não importa a quantia de lucro que essa empresa tem no momento, essas curvas vão catastroficamente drenar esse do modelo de negócio e levar a empresa [a] um bloqueio, senão até a falência.

E o que causou essa mudança em produtividade? Por que o código ficou 40 [vezes] mais caro de produzir [na] 8, em oposição ao release um? O que a gente tá olhando aí é [a] assinatura de uma bagunça, de uma de quando o sistema são colocados, são apressadamente colocados para funcionar, sem nenhum pensamento na limpeza do código ou na estrutura [do] design. Você pode apostar que você vai surfar nessa linha do calço.

Esse gráfico mostra como essa curva de produtividade parece do lado dos desenvolvedores. Eles começaram com aproximadamente 100% de produtividade, mas a cada um deles, e a produtividade foi declinando. Lá pela quarta release, fica claro que a produtividade vai descer a quase zero. A gente pode imaginar esse tipo de situação como frustrante é para um desenvolvedor, porque não é que eles não estão trabalhando com esforço, eles estão trabalhando com isso. Mas o sistema tá tão difícil de ser alterado que a produtividade decai muito. [O] trabalho deles não é mais inserir novas features, desenvolver novas features, mas sim lutar contra a base do sistema, contra o caos [do] sistema.

Isso tudo parece muito ruim. Imagina o que é isso daqui parece para os executivos. Então aqui é o gráfico mostrando [a] escalada no gasto com salários [de] desenvolvedores. Então, no começo, a gente pode ver que eram gastos algumas centenas de milhares de dólares, na segunda e na terceira também, mas tem que olhar para [a] oitava: eles tá se gastando 20 milhões de dólares com os desenvolvedores. E essa curva não parece que vai diminuir.

[Se] a gente pensar na produtividade que estava sendo gerada no começo e no final, a gente pode perceber o seguinte: que no começo, [com] algumas centenas de milhares de dólares, estava se [comprando] muita coisa, mas no final está se gastando quase 20 milhões de dólares para não comprar nada de funcionalidade. Qualquer CFO que olhasse para esses gráficos saberia que imediato é necessário abrir Cat desastre. E qual ação deve ser tomada? O que aconteceu de errado que causou esse incrível declínio de produtividade? O que os chefes podem fazer? A gente ficar batendo o pé e ficar com raiva dos colaboradores?

## A lebre e a tartaruga

Eu acho muito engraçado que o Bob Martin, nesse momento, ele usa a fábula do, da lebre e a tartaruga para mostrar o problema que tá acontecendo aí. [O] problema somos nós, desenvolvedores, que temos que são muito confiantes no nosso trabalho, como a lebre. Não para para pensar em como fazer um código limpo, como fazer um bom design. A gente acha que a gente vai fazer aqui algumas gambiarras [e] em algum momento a gente vai parar para limpar essa sujeira e fazer um código limpo, só que a gente nunca faz isso, a gente nunca para.

Então, o segredo é o que a gente já desenvolveu o sistema de maneira limpa. E, às vezes, o desenvolvedor acha que é o parar e começar tudo de novo. Só que, quando ele começa tudo de novo, ele faz tudo errado tudo de novo. Então a gente tem que aprender o que a fazer arquitetura limpa e um design limpo desde o começo do projeto, e não ficar caindo nesse, nessa falácia da lebre, de achar que em algum momento a gente vai parar para arrumar o código.

É, esse curso serve para isso: tem que aprender o que é uma arquitetura e um design limpo para desenvolver o código da maneira correta desde o começo do sistema, para quem te produziu um sistema que gere lucro, ele falou para a empresa durante um longo tempo. Não só como as startups que ganha dinheiro só no começo, mas depois o código começa a ficar uma bagunça e a gente não consegue adicionar valor, a gente, porque a arquitetura está muito ruim.

Eu até tenho um amigo cuja esposa trabalha para uma startup dessas mais novas, moviment no meu canal o nome aqui para não ficar falando mal da empresa, mas ela disse isso: que não adianta você pedir novas funcionalidades, que a gente tem que fazer um marketing em cima das coisas que a gente já tem, tá? Porque não vai dar para desenvolver coisas novas, que, de fato, né, que ter colocado da pior maneira possível. É, o sistema foi colocado para rodar sem pensar na arquitetura, sem pensar no design do sistema.

Então é isso: a gente vai aprender e se desenvolver uma arquitetura limpa desde o começo, para que nós temos sistemas que sejam manutenidos [com] um mínimo de recurso humano possível. Que na próxima aula a gente vai continuar falando sobre arquitetura, sobre os fundamentos da arquitetura, para aprender de fato como fazer um design limpo. Te vejo lá.
