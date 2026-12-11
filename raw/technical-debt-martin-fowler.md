# Technical Debt (Dívida Técnica)

> Versão em português, reescrita com palavras próprias, de "Technical Debt", de Martin Fowler, bliki entry publicada em 21 de maio de 2019 em martinfowler.com.
> Fonte original: https://martinfowler.com/bliki/TechnicalDebt.html
>
> Não é tradução literal. O texto é protegido por direitos autorais, então este arquivo segue a ordem, os exemplos e os argumentos do autor, mas a redação é daqui e mais curta que o original. Para o texto exato, ler o original.
>
> Tags do original: technical debt · programming style. Revisão: publicado pela primeira vez em 1º de outubro de 2003 e reescrito por completo em abril de 2019.

---

## Cruft e a metáfora

Todo sistema tende a acumular **cruft**: deficiências de qualidade interna que deixam o sistema mais difícil de modificar e estender do que precisaria ser. **Dívida técnica** é a metáfora, criada por Ward Cunningham, que trata esse cruft como uma dívida financeira. O esforço a mais que cada nova funcionalidade exige por causa dele são os **juros**.

## O exemplo dos quatro, seis e nove dias

Fowler imagina uma estrutura de módulos confusa. Uma funcionalidade nova levaria quatro dias se a estrutura fosse clara; com o cruft, leva seis. Os dois dias de diferença são os juros.

O que ele mais gosta na metáfora é o jeito de pensar a decisão. Limpar a estrutura custaria cinco dias: isso seria pagar o **principal**. Se for só para essa funcionalidade, não compensa (nove dias em vez de seis). Se vierem mais duas funcionalidades parecidas, limpar antes sai mais rápido no total.

## Quadro lateral: "Is High Quality Software Worth the Cost?"

O post traz um chamado para o artigo de Fowler de 29 de maio de 2019 (https://martinfowler.com/articles/is-quality-worth-cost.html). Resumo do chamado: o debate comum opõe tempo para qualidade a tempo para funcionalidades, e a pressão por entrega costuma vencer, com desenvolvedores reclamando que não têm tempo para arquitetura e qualidade de código. O debate supõe que mais qualidade custa mais, o que é a experiência comum. Fowler diz que, com qualidade interna, é o contrário: ela remove o cruft que desacelera funcionalidades novas e, portanto, barateia evoluir o software.

## Por que não dá para resolver na planilha

Dito assim, parece conta simples que qualquer gerente faria numa planilha. O problema é que não se mede produtividade (Fowler linka *CannotMeasureProductivity*, https://martinfowler.com/bliki/CannotMeasureProductivity.html), então nenhum desses custos é objetivo. Dá para estimar quanto leva uma funcionalidade, quanto levaria sem o cruft e quanto custa removê-lo, mas essas estimativas são pouco precisas.

## Pagar o principal aos poucos

Por isso, o caminho geralmente melhor é o mesmo das dívidas financeiras: amortizar aos poucos. Na primeira funcionalidade, gastam-se uns dois dias a mais removendo parte do cruft, o que pode baixar os juros das próximas mudanças para um dia. Ainda custa tempo extra, mas cada mudança futura naquele código fica mais barata. A grande vantagem: melhorando aos poucos, o time naturalmente limpa mais as áreas que modifica com frequência, que são justamente as que mais precisam de limpeza.

## Qual cruft atacar

Pensar em juros contra principal ajuda a escolher. Uma área horrível do código não é problema se ninguém precisa mexer nela: os juros só são cobrados quando se trabalha naquela parte. Aqui a metáfora falha, observa Fowler, porque juros financeiros correm com o tempo, não com o uso. Então áreas com cruft mas estáveis podem ficar como estão. Já áreas de muita atividade pedem **tolerância zero** ao cruft, porque ali os juros são altíssimos. Isso pesa ainda mais porque o cruft se acumula onde se muda código sem cuidar da qualidade interna: quanto mais mudanças, maior o risco.

## Quando a metáfora vira desculpa

Às vezes a metáfora é usada para justificar descuido com qualidade interna: evitar cruft custa esforço, e se há funcionalidades urgentes, talvez seja melhor contrair a dívida e administrá-la depois.

O perigo, segundo Fowler, é que essa análise quase nunca é bem feita. O cruft cobra rápido e desacelera justamente as funcionalidades que eram urgentes. Times que agem assim estouram todos os cartões de crédito e ainda entregam mais tarde do que se tivessem cuidado da qualidade. Aqui a metáfora engana, porque a dinâmica não é a de um empréstimo real. Contrair dívida para acelerar só funciona abaixo da *design payoff line* da Design Stamina Hypothesis (https://martinfowler.com/bliki/DesignStaminaHypothesis.html), e os times chegam a essa linha em semanas, não meses.

## Que tipo de cruft conta como dívida

Há debates frequentes sobre se certos tipos de cruft devem ou não ser chamados de dívida. Fowler achou útil perguntar se a dívida foi contraída de propósito e se foi prudente ou imprudente, o que o levou ao *TechnicalDebtQuadrant* (https://martinfowler.com/bliki/TechnicalDebtQuadrant.html).

## Leituras adicionais (resumo da seção do original)

- Até onde Fowler sabe, Ward Cunningham introduziu o conceito num relato de experiência na OOPSLA 1992 (http://c2.com/doc/oopsla92.html). O tema também foi discutido no wiki do c2 (http://www.c2.com/cgi/wiki?ComplexityAsDebt), e Ward tem um vídeo sobre a metáfora (http://www.youtube.com/watch?v=pqeJFYwnkjE).
- "apenwarr", em *Tech debt metaphor maximalism* (https://apenwarr.ca/log/?m=202306), explora várias formas de aplicar a metáfora e diz que muita gente a rejeita por não levá-la longe o bastante ou por não entender bem dívida financeira.
- Dave Nicolette expande a visão de Ward com um estudo de caso do que Fowler chama de dívida Prudente e Intencional (http://neopragma.com/index.php/2019/03/30/technical-debt-the-man-the-metaphor-the-message/).
- Leitores sugeriram outros nomes. David Panariti chama programação feia de *deficit programming*. Scott Wood propõe *Technical Inflation*: o terreno perdido quando a tecnologia corrente ultrapassa a base do produto a ponto de ele perder compatibilidade com a indústria, por exemplo ficar tantas versões atrás da linguagem que o código deixa de compilar nos compiladores usuais.
- Steve McConnell (http://www.construx.com/10x_Software_Development/Technical_Debt/) destaca que manter baixa a dívida não intencional abre espaço para contrair dívida intencional quando ela for útil, e fala de **pagamentos mínimos** (muito altos em sistemas embarcados, comparados a sites).
- Aaron Erickson fala de "financiamento à Enron" (http://www.informit.com/articles/article.aspx?p=1401640).
- Henrik Kniberg argumenta que a dívida técnica mais antiga é a que mais causa problema e que convém um **teto de dívida** qualitativo para administrá-la (http://blog.crisp.se/2013/10/11/henrikkniberg/good-and-bad-technical-debt).
- Erik Dietrich discute o custo humano da dívida técnica: brigas no time, habilidades atrofiadas e saída de pessoas (http://www.daedtech.com/human-cost-tech-debt/).

## Imagem

O original abre com um esboço (https://martinfowler.com/bliki/images/tech-debt/sketch.png), sem legenda nem texto alternativo.
