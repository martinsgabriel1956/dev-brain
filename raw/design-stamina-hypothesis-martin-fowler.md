---
title: "Design Stamina Hypothesis"
author: "Martin Fowler"
source_url: "https://martinfowler.com/bliki/DesignStaminaHypothesis.html"
date_published: 2007-06-20
date_ingested: 2026-12-11
note: "Tradução para PT-BR do artigo original (bliki entry). Buscado via curl direto no HTML (não via resumo de modelo) para preservar o texto exato. O pseudo-gráfico do original é uma imagem (https://martinfowler.com/bliki/images/design-stamina-hypothesis/graph.png), descrita em texto abaixo. Para o texto exato em inglês, consultar a source_url."
---

# Design Stamina Hypothesis (Hipótese da Estamina do Design)

*Tags do original: productivity · technical debt · process theory · evolutionary design · programming style*

**Vale a pena o esforço de projetar bem um software?**

De tempos em tempos tenho conversas indiretas sobre se um bom design de software é uma atividade que vale a pena. Digo que essas conversas são indiretas porque acho que nunca encontrei alguém dizendo que design de software é inútil. Normalmente isso é expresso numa forma como "a gente realmente precisa andar rápido para bater nossa meta do ano que vem, então estamos reduzindo <alguma atividade de design>".

Aí dentro está a noção de que design é algo que você pode trocar por mais velocidade. Na verdade, já tive algumas vezes a impressão de que o esforço de design é tolerado para manter os programadores felizes, mesmo que reduza a velocidade.

Se fosse verdade que colocar esforço em design reduz a eficácia da programação, eu seria contra ele. Na verdade, acho que a maioria dos desenvolvedores de software seria contra design se fosse esse o caso. Desenvolvedores podem discordar sobre o que exatamente é um bom design, mas são a favor da vertente de bom design que preferem porque acreditam que ela melhora a produtividade. (E por "design" aqui quero dizer tanto design up-front quanto a abordagem ágil, ou seja, design planejado ou evolutivo.)

Atividades de design certamente consomem tempo e esforço, mas se pagam porque tornam mais fácil evoluir o software no futuro. Você pode economizar tempo no curto prazo negligenciando o design, mas isso acumula [TechnicalDebt](https://martinfowler.com/bliki/TechnicalDebt.html), que vai desacelerar sua produtividade mais tarde. Colocar esforço no design do seu software melhora a estamina do seu projeto, permitindo que você vá mais rápido por mais tempo.

Uma forma de visualizar isso é o seguinte pseudo-gráfico.

> *[Imagem no original: pseudo-gráfico com o tempo no eixo horizontal e a funcionalidade entregue (acumulada) no eixo vertical. Duas curvas: "no design" (sem design) sobe mais rápido no começo e depois achata; "good design" (bom design) começa abaixo, mas mantém a inclinação e a cruza. O ponto de cruzamento é marcado pela linha vertical "design payoff line" (linha de retorno do design).]*

O pseudo-gráfico plota funcionalidade entregue (acumulada) versus tempo para dois projetos estereotipados imaginários: um com bom design e um sem design. O projeto que não faz design não gasta esforço em atividades de design, sejam elas design up-front ou técnicas ágeis. Como não há esforço gasto nessas atividades, esse projeto produz funcionalidade mais rápido no início.

O problema do sem-design é que, por não colocar esforço no design, a base de código se deteriora e fica mais difícil de modificar, o que diminui a produtividade, que é a inclinação da linha. Um bom design mantém sua produtividade mais constante, de modo que em algum ponto (a linha de retorno do design) ele ultrapassa a funcionalidade acumulada do projeto sem design e continua se saindo melhor.

Chamo isso de hipótese porque é uma conjectura: não há prova objetiva de que esse fenômeno realmente ocorra. Em termos científicos não é uma hipótese muito boa, porque é difícil de testar. Nós [não conseguimos medir produtividade](https://martinfowler.com/bliki/CannotMeasureProductivity.html) (*CannotMeasureProductivity*), nem conseguimos medir qualidade de design.

Mas, apesar de ser só uma hipótese, ela também é um axioma para muitas pessoas, inclusive eu. Podemos não ter prova objetiva de que esse efeito ocorre, mas muitos de nós sentimos que ele explica o que vemos qualitativamente no campo. É um axioma para mim, pois é a suposição que sustenta toda a minha carreira como escritor sobre design de software. Se design não melhora de fato a produtividade de alguma forma, a maior parte dos meus escritos não vale nada.

Tenho certeza de que soa estranho para muita gente tratar uma hipótese como axioma, mas é algo comum de se fazer. Vejo assim: uso meu julgamento para avaliar que a hipótese é verdadeira, mas posso fazer isso sem ignorar a fraqueza objetiva da hipótese. Eu adoraria encontrar uma forma de prová-la e, quase na mesma medida, de refutá-la.

A hipótese tem um corolário, que vem da linha de retorno do design. Se a funcionalidade da sua release inicial está abaixo da linha de retorno do design, então pode valer a pena trocar qualidade de design por velocidade; mas, se está acima da linha, a troca é ilusória. Quando sua entrega está acima da linha de retorno do design, negligenciar o design sempre faz você entregar mais tarde. Em termos de dívida técnica, é como tomar um empréstimo mas não usar o principal por tanto tempo que, quando você o usa, já pagou mais em juros.

Isso levanta a pergunta de onde fica essa linha. Mesmo entre pessoas que aceitam a hipótese da estamina do design há diferenças substanciais, e importantes, sobre onde a linha de retorno fica. Eu defendo que ela é muito mais baixa do que a maioria das pessoas pensa: normalmente semanas, não meses. Mas, de novo, isso só pode ser uma questão de julgamento.

Isso leva a uma consequência para a [TechnicalDebt](https://martinfowler.com/bliki/TechnicalDebt.html). Dívida Técnica é uma analogia fantástica e eu a uso com frequência. Mas a linha de retorno do design nos lembra que contrair uma Dívida Técnica só vale a pena até certo ponto. Não basta considerarmos se o valor entregue é maior que os pagamentos de juros; também temos de julgar se a entrega está acima da linha de retorno, para começo de conversa.
