---
type: source
title: "Design Stamina Hypothesis (Martin Fowler)"
aliases: ["DesignStaminaHypothesis", "hipótese da estamina do design (bliki)", "design payoff line (bliki)"]
date_created: 2026-12-11
date_updated: 2026-12-11
source_file: /home/nemomartins/Documentos/new/dev-study/raw/design-stamina-hypothesis-martin-fowler.md
source_url: "https://martinfowler.com/bliki/DesignStaminaHypothesis.html"
author: "Martin Fowler"
date_published: 2007-06-20
date_ingested: 2026-12-11
source_count: 0
tags: [tech-debt, design, produtividade, design-evolutivo, martin-fowler, bliki, arquitetura]
skill: tech-mentor-leadership
status: stable
---

# Design Stamina Hypothesis (Martin Fowler)

## TL;DR

Bliki entry de 2007 em que [[wiki/entities/martin-fowler]] responde ao discurso "precisamos andar rápido, então vamos cortar design". O argumento cabe num pseudo-gráfico: o projeto sem design entrega mais no começo, mas o código se deteriora e a produtividade (a inclinação da curva) cai; o projeto com bom design mantém a inclinação e ultrapassa o outro na **design payoff line**. Abaixo dessa linha, trocar design por velocidade pode valer; acima, a troca é ilusória e sempre atrasa a entrega. Fowler admite que é hipótese não testável (não dá para medir produtividade nem qualidade de design), mas a trata como axioma da carreira dele, e põe a linha em **semanas, não meses**. Ver [[wiki/concepts/design-stamina-hypothesis]].

## Key Claims

- **Ninguém diz que design é inútil; diz-se que dá para trocá-lo por velocidade.** A forma típica é "vamos reduzir <alguma atividade de design> para bater a meta". Fowler já viu design ser tratado como mimo tolerado para manter programadores felizes.
- **"Design" inclui o planejado e o evolutivo.** A hipótese não opõe [[wiki/concepts/bduf|design up-front]] a [[wiki/concepts/emergent-design|design ágil/evolutivo]]: os dois contam como esforço de design. O projeto "sem design" é o que não faz nenhum dos dois.
- **Design se paga porque facilita evoluir o software.** Negligenciá-lo economiza tempo no curto prazo e acumula [[wiki/concepts/tech-debt|dívida técnica]], que desacelera depois. Design melhora a "estamina" do projeto: ir mais rápido por mais tempo.
- **Mecanismo do gráfico:** funcionalidade acumulada × tempo. Sem design, a base de código se deteriora ([[wiki/concepts/entropia-de-software]]) e a inclinação cai; com bom design, a inclinação fica mais constante. O cruzamento das curvas acumuladas é a **design payoff line**.
- **É hipótese, não fato.** Não há prova objetiva; é difícil de testar porque não se mede produtividade (Fowler linka *CannotMeasureProductivity*) nem qualidade de design.
- **Hipótese usada como axioma, por julgamento.** Fowler diz que toda a obra dele sobre design depende dela ("se design não melhora a produtividade, a maior parte dos meus escritos não vale nada") e que gostaria de prová-la quase tanto quanto de refutá-la.
- **Corolário:** release inicial abaixo da linha → trocar qualidade de design por velocidade pode compensar. Acima da linha → negligenciar design **sempre** faz entregar mais tarde. Na metáfora da dívida: tomar um empréstimo e demorar tanto a usar o principal que os juros já superaram o ganho.
- **Onde fica a linha é a discordância real.** Mesmo quem aceita a hipótese diverge. Fowler a põe muito mais baixa do que a maioria pensa: semanas, não meses. Também é julgamento.
- **Limite da metáfora de dívida técnica.** Além de comparar valor entregue com juros, é preciso julgar se a entrega está abaixo da payoff line. Só abaixo dela contrair dívida vale. → [[wiki/concepts/quadrante-de-fowler]], [[wiki/concepts/tech-debt-como-ferramenta]]

## Entities

[[wiki/entities/martin-fowler]]

## Concepts

[[wiki/concepts/design-stamina-hypothesis]] · [[wiki/concepts/tech-debt]] · [[wiki/concepts/quadrante-de-fowler]] · [[wiki/concepts/tech-debt-como-ferramenta]] · [[wiki/concepts/bduf]] · [[wiki/concepts/emergent-design]] · [[wiki/concepts/entropia-de-software]] · [[wiki/concepts/refatoracao]] · [[wiki/concepts/yagni]] · [[wiki/concepts/monolith-first]] · [[wiki/concepts/arquitetura-de-sacrificio]] · [[wiki/concepts/triade-escopo-tempo-custo-qualidade]]

## Cruzamento com a skill

[skill: tech-mentor-leadership] `references/tech-debt-management.md` diz que o Prudente + Deliberado é o "único débito aceitável", decisão consciente de "fazer rápido para validar". Este artigo põe uma condição a mais que a referência não tem: mesmo prudente e deliberado, o débito só vale se a entrega estiver abaixo da payoff line. A frase do quadrante Imprudente + Deliberado na referência ("Não temos tempo para design") é exatamente o discurso que Fowler rebate aqui.

## Tensão com a wiki

[[wiki/sources/desconstruindo-o-monolito-shopify]] cita esta hipótese como "dá para trocar design por tempo de mercado; quando a velocidade de entrega começar a cair, é hora de investir em design", e a wiki a resumiu como base para "refatorar o mais tarde possível". A fonte primária é mais restritiva em dois pontos:

1. Fowler põe a linha em semanas, não meses, e diz que a maioria das pessoas a imagina alta demais.
2. *(inferência a partir do gráfico)* A queda de velocidade (inclinação) acontece **antes** do cruzamento das curvas acumuladas. Esperar a desaceleração aparecer significa já estar perto ou além da payoff line, onde Fowler diz que cortar design sempre atrasa.

Não é contradição frontal: a Shopify tinha mais de dez anos de código, e o investimento foi no monolito modular, não em design zero. Mas a leitura "adiar design é a regra" não está no artigo.

## Open Questions

- Fowler linka *TechnicalDebt* e *CannotMeasureProductivity* no bliki. *TechnicalDebt* foi ingerido em 2026-12-11 ([[wiki/sources/technical-debt-martin-fowler]]) e reafirma a payoff line em semanas; *CannotMeasureProductivity* segue pendente. *CannotMeasureProductivity* sustenta a parte "não testável" da hipótese e conversa com [[wiki/concepts/dora-metrics]]; candidato a próxima ingestão.
- Existe evidência empírica para ou contra a hipótese publicada depois de 2007? Fowler pede prova ou refutação; a wiki não tem nenhuma.
- "Semanas, não meses" é número de julgamento, sem dado. Muda com tamanho de time e domínio? A fonte não diz.

## Raw Quotes

> "Putting effort into to the design of your software improves the stamina of your project, allowing you to go faster for longer."

> "When your delivery is above the design payoff line neglecting design always makes you ship later."

> "I take the view that it's much lower than most people think: usually weeks not months."
