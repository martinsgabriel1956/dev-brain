---
type: concept
title: "Tech Debt como Ferramenta"
aliases: ["tech debt deliberado", "dívida técnica estratégica", "ship with debt"]
date_created: 2026-04-26
date_updated: 2026-12-11
source_count: 23
tags: [tech-debt, carreira, craftsmanship, estrategia, velocidade, under-engineering, alocacao-de-tempo, medicao]
skill: tech-mentor-leadership
status: draft
---

# Tech Debt como Ferramenta

Tech debt não é sinônimo de código ruim — é uma **decisão financeira consciente**: aceitar custo futuro em troca de velocidade presente. O erro não é ter debt; é não saber quando tomá-lo e quando pagá-lo.

## O Quadrante de Fowler

```
                    Deliberado            Inadvertido
                  ┌─────────────────┬──────────────────┐
   Imprudente     │ "Não temos tempo │ "O que é design  │
                  │ para design"     │ em camadas?"     │
                  ├─────────────────┼──────────────────┤
   Prudente       │ "Ship agora,     │ "Agora entendemos│
                  │ refatorar depois"│ como deveria ser"│
                  └─────────────────┴──────────────────┘
```

Único debt aceitável: **Prudente + Deliberado** — decisão consciente de ir rápido para validar, com plano de pagar se a feature sobreviver.

## Quando tomar debt deliberado

- Feature em fase de validação — pode ser descartada se não funcionar
- Prazo real com impacto de negócio mensurável
- O shortcut é localizado e reversível (não contamina arquitetura inteira)

## Quando NÃO tomar debt

- Código em módulo crítico que muda com frequência (hotspot)
- Ausência de testes em lógica financeira ou de segurança
- "Vamos reescrever depois" sem data e sem dono — isso é negligência, não debt

## A regra do if

> "Entregue com dívida. Pague de volta **se** sobreviver. Palavra-chave: *se*."

A maioria das features falha. Não construa uma catedral para algo que pode ser demolido no mês que vem.

## Pagando o Debt Inadvertido — Boy Scout Rule

O quadrante de Fowler descreve como *tomar* debt conscientemente. Para o debt inadvertido que se acumula de qualquer forma (código que degrada com o tempo mesmo sem decisão explícita), a estratégia de pagamento contínuo mais citada é a [[wiki/concepts/boy-scout-rule]]: deixar o código um pouco mais limpo a cada mudança, em vez de esperar por um projeto de refactoring dedicado.

## Leitura via Tríade Retorno-Risco-Liquidez

O [[wiki/concepts/avaliar-hype-tecnologico]] descreve o mesmo raciocínio com outro vocabulário: tomar tech debt (ou over-engineering, ou adotar uma tecnologia hype) sempre significa aceitar risco alto e liquidez baixa — a decisão só é boa se a rentabilidade esperada compensar esses dois eixos ruins. Uma dívida tomada sem retorno proporcional é, nesse modelo, simplesmente um mau negócio, e é isso que separa debt Prudente+Deliberado de debt Imprudente.

## Hábito Prático: Linkar Ticket ao Código no Momento da Entrega Tática

[[wiki/sources/filosofia-design-software-podcast-eduardo-matos-otavio-santana-mauricio-linhares]] descreve uma prática concreta de disciplina individual para o débito Prudente+Deliberado: ao entregar uma solução sob pressão sabendo que não é a ideal, criar imediatamente um card/ticket (ex.: Jira) e deixar um link para ele no próprio código, explicando por que a solução foi feita daquele jeito (prazo, falta de conhecimento no momento, restrição de negócio) e o que precisa ser revisto — repetição de código, problema de entendimento, manutenção de longo prazo, estabilidade. A vantagem sobre deixar a dívida implícita: o card serve tanto de lembrete futuro quanto de comunicação com o time sobre o que foi conscientemente adiado, sem depender da memória de quem escreveu o código original. Conecta-se ao "tactical tornado" do livro (Cap. 3, já registrado acima) pelo ângulo oposto: é justamente o hábito que separa um programador tático disciplinado de um "tornado" — que também entrega rápido, mas sem deixar rastro documentado do que precisa ser corrigido depois.

## Quando refatoração vira débito técnico

[[wiki/sources/o-que-e-refatoracao-quando-usar]] dá um critério prático de fronteira, complementar ao Quadrante de Fowler: se uma [[wiki/concepts/refatoracao|refatoração]] identificada durante o trabalho normal (a "refatoração oportunista") exigir mais que algumas horas de esforço, ela deixa de ser algo a se resolver ali mesmo e deve ser mapeada como débito técnico formal, para ser priorizada num momento mais oportuno — em vez de bloquear a entrega atual tentando reescrever tudo de uma vez.

## Onde o débito mora: código vs. cabeça do time

Todo o raciocínio acima (Quadrante de Fowler, regra do if, Boy Scout Rule) assume que o débito reside **no código** — é isso que a métrica de hotspot, o refactoring e o backlog técnico atacam. [[wiki/concepts/divida-cognitiva]] descreve uma categoria distinta que esse ferramental não cobre: débito que reside **na cabeça dos desenvolvedores** — entendimento compartilhado sobre por que decisões foram tomadas, que se perde ou nunca se forma, especialmente quando IA generativa/agêntica gera código mais rápido do que o time consegue internalizar a teoria por trás dele (ver [[wiki/concepts/teoria-do-programa-naur]]). Um time pode ter zero débito técnico mensurável (baixa complexidade ciclomática, boa cobertura de testes) e ainda assim travar por dívida cognitiva alta — os dois eixos são independentes, não o mesmo problema com nomes diferentes.

## "Mais Rápido" É Relativo — Atalho Sem Decisão Consciente

[[wiki/sources/underengineering-overengineering-mario-souto]] descreve, sem usar o vocabulário do Quadrante de Fowler, exatamente a célula **Imprudente + Inadvertido** (a pior, "risco" e não "débito" no sentido estrito): atalhos como hardcode, código copiado sem estrutura, ou pular CI, tomados só porque "o projeto está corrido", sem qualquer plano de pagamento. A formulação da fonte: "o mais rápido é muito relativo — ele é mais rápido no momento em que você tá fazendo, porque pode ser que daqui três dias dê um problema, e você vai pagar por esse mais rápido que você fez três dias atrás." Isso é o mesmo raciocínio já documentado no Quadrante de Fowler, mas aplicado aos sintomas concretos de [[wiki/concepts/under-engineering]] em vez de a uma decisão arquitetural maior.

## Quanto Tempo Alocar: Regra dos 20% vs. Regra dos 25% do Shopify

[[wiki/sources/tech-debt-guia-completo-gestao-metricas]] documenta dois modelos concretos de alocação de tempo, complementares à decisão binária de "tomar ou não tomar" debt já coberta acima:

- **Regra dos 20%** — 1 dia por semana (de uma semana de 5 dias úteis) dedicado a dívida técnica e manutenção, incluindo o pagamento de dívida inadvertida acumulada.
- **Regra dos 25% do Shopify** — mais granular: 10% para **dívida diária** (a fricção sentida ao implementar algo no dia a dia — não é caçar code smell aleatório, é refatorar o que já está causando atrito agora), 10% para **dívida semanal** (planejada, com item no board do projeto), e 5% para **dívida mensal/anual** (reuniões dedicadas a discutir se os problemas maiores viraram prioridade).
- **Sprint dedicado** — um sprint inteiro a cada 6-8 sprints (assumindo sprints de 1 semana) só para dívida e manutenção, com os demais focados em feature.

A diferença central entre os três modelos não é o percentual total — é **onde a decisão de "posso mexer nisso agora?" é tomada**: no modelo dos 20%, o dia é um bloco fixo e pode ser sabotado sob pressão de prazo; no modelo dos 25% do Shopify, 10 dos 25 pontos percentuais estão amarrados à fricção real do trabalho do dia a dia, o que torna mais difícil o time simplesmente pular essa fatia.

## Medindo Dívida: Debt Ratio, Hotspots e PAID

Além de decidir *se* e *quando* tomar debt (Quadrante de Fowler), há uma camada separada de **quantificar** o quanto de dívida já existe e onde ela está concentrada:

- [[wiki/concepts/debt-ratio-sqale]] — fórmula `remediation cost / development cost`, com faixas de risco (o método por trás do número que ferramentas como SonarQube reportam).
- [[wiki/concepts/hotspot-analysis]] — cruza complexidade ciclomática com frequência de mudança (code churn) para achar os 20% de arquivos responsáveis por 80% da dor (regra de Pareto aplicada a tech debt).
- [[wiki/concepts/paid-framework]] — heurística mnemônica (Performance/Architectural/Integration/Dependency) para priorizar sem precisar de ferramenta de análise.
- [[wiki/concepts/refactor-vs-rewrite-matrix]] — depois de priorizado, decide entre refatorar, reescrever, conviver ou depreciar, cruzando valor de negócio × risco técnico.

## Prevenção: TDD, Pair Programming e CI/CD

A mesma fonte lista três práticas de prevenção que atacam principalmente a célula Imprudente do Quadrante de Fowler (evitar que dívida entre no sistema sem sequer ser uma decisão consciente), em vez de gerenciar dívida já existente: [[wiki/concepts/tdd]] (difícil escrever lógica confusa quando é preciso passar um teste limpo primeiro — ver também o ciclo Red-Green-Refactor, onde a etapa de refactor é o próprio [[wiki/concepts/boy-scout-rule]] aplicado dentro do ciclo TDD), [[wiki/concepts/pair-programming]] (atrito social contra atalhos ruins) e [[wiki/concepts/pipeline-de-qualidade]] com quality gates automatizados (análise estática, cobertura, lint — nunca deploy direto para produção sem passar por ambiente de teste).

## Débito Imposto por Decisão Organizacional, Não Técnica

Todo o raciocínio acima trata tech debt como decisão que o próprio time/dev toma (Quadrante de Fowler, regra do if, alocação de tempo). [[wiki/sources/7-habitos-programador-altamente-eficaz]] descreve um caso onde o débito é **imposto de fora**, por uma decisão de gestão que o programador não conseguiu reverter: o autor propôs um fluxo linear e simples para um problema de clientes; o chefe insistiu num fluxo alternativo muito mais complexo, cheio de exceções para cobrir todos os casos possíveis, e essa foi a versão implementada. Ambas as abordagens resolviam o mesmo problema, mas a complexidade extra do fluxo do chefe gerou o que a fonte chama de "inflamação técnica" no sistema — dívida sem nenhuma das características do debt Prudente+Deliberado (não foi uma troca consciente de velocidade por custo futuro; foi complexidade desnecessária imposta por preferência de quem estava mais distante do código). Esse caso reforça, pelo lado oposto, por que a fonte trata a pergunta "isso precisa mesmo ser resolvido desse jeito?" como hábito central de um programador eficaz — ver [[wiki/concepts/paralisia-por-analise]] e [[wiki/concepts/over-engineering]] para os ângulos já registrados dessa mesma fonte sobre planejamento excessivo.

## O Caso Knight Capital

[[wiki/entities/knight-capital]] é citado como o exemplo extremo de para onde leva não seguir a Boy Scout Rule: código morto não removido, reativado por engano num deploy, gerando perda estimada em centenas de milhões de dólares em cerca de 45 minutos (2012). Ilustra que "delete código morto" não é só estética — é prevenção de incidente.

## Programação Tática vs. Estratégica (Ousterhout) — mesma ideia, vocabulário independente

[[wiki/sources/filosofia-do-design-de-software-livro-completo]] (Cap. 3) chega à mesma distinção central do Quadrante de Fowler por um caminho totalmente independente, sem citar Fowler: **programação tática** é o mindset de "fazer funcionar o mais rápido possível", aceitando pequenas complexidades porque cada uma parece um compromisso razoável isoladamente — até que, somadas, tornam o sistema difícil de mudar. **Programação estratégica** trata "código funcionando" como necessário mas não suficiente; o objetivo real é a estrutura de longo prazo, o que exige investir tempo (a régua do autor: **10–20% do tempo total de desenvolvimento**) tanto proativamente (explorar 2-3 designs antes de escolher — ver [[wiki/concepts/projetar-duas-vezes]]) quanto reativamente (corrigir problemas de design assim que ficam visíveis, não só remendar).

O autor nomeia o extremo da tática como **"tactical tornado"**: o programador que entrega recursos muito mais rápido que os colegas, é tratado como herói pela gestão, mas deixa um rastro de complexidade que outros engenheiros (os heróis reais, segundo o autor) precisam limpar depois — o que paradoxalmente faz esses últimos parecerem mais lentos.

**Exemplo real citado — Facebook:** o motto "Move fast and break things" é descrito como cultura tática institucionalizada; o código resultante ficou instável, mal comentado e difícil de mexer, até a empresa trocar o motto para "Move fast with solid infrastructure". Em contraste, Google e VMware são citados como exemplos de sucesso com cultura estratégica desde o início — ambos com reputação forte o bastante para competir por talento técnico de ponta.

**Estimativa de payback (opinião do autor, sem dado controlado):** a curva tática entrega mais rápido nos primeiros meses, mas cruza a curva estratégica em algum ponto entre **6 e 18 meses** — depois disso, a base tática é permanentemente mais lenta. O próprio autor marca essa cifra como opinião pessoal, não medição.

Ver também: o mesmo capítulo **usa** o termo "technical debt" (o texto diz que ele "é frequentemente usado"; Ousterhout não o cunha) para nomear o efeito da programação tática, com a ressalva de que, ao contrário de dívida financeira, a maior parte da dívida técnica nunca é quitada: "you'll keep paying and paying forever". O livro não restringe isso ao quadrante Imprudente de Fowler nem separa a dívida deliberada; a restrição que constava aqui era leitura da wiki e foi retirada ao ler o cap. 3 em primeira mão ([[wiki/sources/filosofia-do-design-de-software-cap-03-codigo-funcional-nao-e-suficiente]]). A distinção agora tem página própria: [[wiki/concepts/programacao-tatica-vs-estrategica]], com o extremo em [[wiki/concepts/tornado-tatico]].

## Test Debt — Caso Nomeado, Ancorado Especificamente em Ausência de Testes

[[wiki/sources/developers-not-writing-tests-xunitpatterns]] (Gerard Meszaros, xUnitPatterns.com) cunha o termo **test debt** para um caso específico do mesmo mecanismo já documentado nesta página: não escrever testes automatizados para todo código "que poderia quebrar" hipoteca o futuro do time — cada feature nova fica mais lenta de entregar, e refatorar fica cada vez mais arriscado (logo, cada vez mais raro). Diferente do Quadrante de Fowler, aqui a causa raiz não é uma decisão arquitetural consciente, mas uma de três causas concretas: falta de tempo, código difícil de testar, ou estratégia de automação de testes errada (testes frágeis/obscuros demais para escrever rápido). Ver [[wiki/concepts/developers-not-writing-tests]] para a árvore completa de causas.

[[wiki/sources/test-debt-xunitpatterns]] isola a definição formal do termo em fonte primária dedicada e revela a origem do vocabulário: Meszaros credita a metáfora de "dívida" ("não fazer o suficiente de algo") à lista de discussão Industrial XP, não à cunhagem de Cunningham. **Atenção à colisão terminológica**: a skill `tech-mentor-testing` (`references/test-strategy.md`) usa "Test Debt" para um conceito diferente — testes com ROI negativo (flaky, acoplados à implementação, lentos, redundantes) — que é dívida no *código de teste*, não dívida por *ausência* de testes. Os dois mecanismos compartilham nome mas não são intercambiáveis; nenhuma fonte na wiki reconcilia isso ainda.

## Relacionado

[[wiki/concepts/observabilidade]] · [[wiki/sources/conceitos-que-ninguem-ensina]] · [[wiki/concepts/boy-scout-rule]] · [[wiki/concepts/avaliar-hype-tecnologico]] · [[wiki/concepts/divida-cognitiva]] · [[wiki/concepts/debt-ratio-sqale]] · [[wiki/concepts/hotspot-analysis]] · [[wiki/concepts/paid-framework]] · [[wiki/concepts/refactor-vs-rewrite-matrix]] · [[wiki/concepts/developers-not-writing-tests]]

## Ciclos Mais Curtos Como Gatilho Para Alocar Tempo a Débito Técnico

[[wiki/sources/ia-nao-vai-substituir-desenvolvedor-2026-governanca-seguranca]] traz um mecanismo de origem diferente para o mesmo problema de alocação de tempo desta página: com a IA acelerando a entrega de features, ciclos de sprint encurtam (de duas semanas para uma semana ou três dias), o que libera tempo que antes nunca era priorizado — bons casos de teste, quality gates fortes, pagamento de débito técnico. A fonte propõe inclusive a ideia de sprints inteiras dedicadas a débito técnico como contrapartida ao ganho de velocidade, em vez de só cobrar mais entrega no mesmo ritmo. É uma variante do modelo de "sprint/percentual dedicado" já registrado nesta página ([[wiki/sources/tech-debt-guia-completo-gestao-metricas]]), mas motivada especificamente pela aceleração de IA, não por um percentual fixo de capacidade.

## "Build for Rebuilding": Descarte Deliberado Como Padrão Operacional

[[wiki/sources/guia-claude-code-para-startups-anthropic-ai-native-sdlc]] descreve uma quarta regra do playbook da Anthropic — "build for rebuilding" — como uma variante deliberada e institucionalizada do descarte de código já documentado nesta página: como o custo de escrever e jogar fora código caiu, reconstruir (não só incrementar) uma feature várias vezes vira estratégia consciente, não sinal de falha de planejamento. Segundo a fonte, times costumam só entender de fato o problema depois de algumas reconstruções — o que reforça a lógica desta página de que dívida/descarte técnico bem gerido é uma ferramenta, não um fracasso a ser evitado a qualquer custo. Ver [[wiki/concepts/sdlc-nativo-de-ia]] para o framework completo.

## Um Framework de Quatro Fatores Não Técnicos (Sem Vocabulário de Fowler)

[[wiki/sources/fatores-nao-tecnicos-codigo-ruim-bons-desenvolvedores-bernardo-lobato]] enquadra o argumento central desta página — código ruim nem sempre é dev ruim — dentro de um framework mais amplo de quatro fatores não técnicos: pressão de prazo (a própria lógica do Quadrante de Fowler), contexto do projeto (legado, restrições, dependências), conhecimento incompleto/fator tempo, e incentivos organizacionais (que aqui se conecta a [[wiki/concepts/goodharts-law]]). O reforço específico a esta página: a mesma fonte adiciona a ressalva de que reconhecer contexto não é licença para normalizar qualquer atalho como "culpa do contexto" — o ponto central continua sendo tornar a dívida visível e registrar o tradeoff, não deixá-la implícita. Ver [[wiki/concepts/fatores-nao-tecnicos-qualidade-de-codigo]] para o framework completo.

## Por que tolerância zero: complexidade incremental (cap. 2.4)

O cap. 2.4 dá o argumento que o cap. 3 usa: a complexidade se acumula em pequenas concessões e, depois de acumulada, nenhuma correção isolada faz diferença. Por isso ele pede "tolerância zero" na entrada, em vez de confiar no pagamento posterior ([[wiki/concepts/complexidade-incremental]], [[wiki/sources/filosofia-do-design-de-software-cap-02-natureza-da-complexidade]]). Isso é mais restritivo que o quadrante de Fowler, que admite dívida deliberada e prudente; Ousterhout não discute essa exceção no cap. 2.

## Quando a gambiarra é aceitável (Ousterhout, cap. 16)

A 16.1 de [[wiki/sources/filosofia-do-design-de-software-cap-16-modificando-codigo-existente]] dá os dois casos em que o autor aceita a solução rápida e malfeita: refatoração "do jeito certo" de três meses contra duas horas, sob prazo apertado; e refatoração que criaria incompatibilidades para muitas pessoas e equipes. Mesmo aí, pede uma alternativa quase tão limpa que caiba em dias, ou tempo agendado com o chefe para voltar depois, e que toda organização reserve uma pequena fração do esforço para limpeza. Em termos dos quadrantes de Cunningham da skill, é dívida deliberada e prudente com plano de pagamento ([skill: tech-mentor-backend, `references/software-craftsmanship.md`]; leitura da wiki).

## Prazo de Validade da Ferramenta: a Design Payoff Line

Segundo [[wiki/sources/design-stamina-hypothesis-martin-fowler]], trocar design por velocidade só compensa enquanto a entrega está abaixo da [[wiki/concepts/design-stamina-hypothesis|design payoff line]], que Fowler estima em **semanas, não meses**. Isso aperta o "faça deploy com debt, pague depois se sobreviver": se a validação demora meses, a dívida já começou a cobrar juros maiores que o ganho antes de a feature provar valor.

## A análise que quase nunca é feita (Fowler, 2019)

[[wiki/sources/technical-debt-martin-fowler]] dá a crítica mais direta ao uso da metáfora como licença: o argumento "evitar cruft custa esforço, então com feature urgente contraímos dívida" quase nunca vem com a análise feita. Os juros chegam rápido e desaceleram justamente as features urgentes; os times "estouram todos os cartões" e entregam mais tarde do que entregariam cuidando da qualidade interna. Fowler também lembra que as estimativas para essa decisão (custo da feature com e sem cruft, custo da limpeza) são de baixa precisão, porque não se mede produtividade.

## Key Sources

- [[wiki/sources/fatores-nao-tecnicos-codigo-ruim-bons-desenvolvedores-bernardo-lobato]] — framework de quatro fatores não técnicos; reforça "tornar a dívida visível" sem normalizar atalho como desculpa
- [[wiki/sources/guia-claude-code-para-startups-anthropic-ai-native-sdlc]] — "build for rebuilding": reconstrução iterativa deliberada como estratégia, não falha de planejamento
- [[wiki/sources/ia-nao-vai-substituir-desenvolvedor-2026-governanca-seguranca]] — ciclos de sprint mais curtos via IA liberando tempo para débito técnico e quality gates; proposta de sprint dedicada a débito técnico como contrapartida ao ganho de velocidade
- [[wiki/sources/arquitetura-de-sacrificio]] — arquitetura de sacrifício = dívida assumida *deliberadamente*, com plano de substituição, sem abrir mão da qualidade interna
- [[wiki/sources/5-principios-programador]]
- [[wiki/sources/5-principles-that-changed-me-as-a-programmer]]
- [[wiki/sources/5-principios-que-mudaram-como-programador]]
- [[wiki/sources/como-identificar-o-proximo-hype-tecnologico]]
- [[wiki/sources/o-que-e-refatoracao-quando-usar]] — critério prático: refatoração oportunista que passa de horas/dias vira débito técnico formal
- [[wiki/sources/cognitive-debt-margaret-storey]] — contraste "onde mora o débito": código (dívida técnica) vs. cabeça do time (dívida cognitiva)
- [[wiki/sources/underengineering-overengineering-mario-souto]] — "o mais rápido é relativo" como formulação prática do débito Imprudente+Inadvertido aplicado a sintomas de under-engineering
- [[wiki/sources/tech-debt-guia-completo-gestao-metricas]] — modelos de alocação de tempo (20%/25% Shopify/sprint dedicado), mensuração formal (debt ratio/SQALE, hotspot analysis, PAID), matriz refatorar-vs-reescrever e caso Knight Capital
- [[wiki/sources/7-habitos-programador-altamente-eficaz]] — caso de débito imposto por decisão de gestão (fluxo complexo vencendo fluxo simples), fora do modelo usual de decisão consciente do próprio time
- [[wiki/sources/filosofia-do-design-de-software-livro-completo]] — distinção tática/estratégica (Ousterhout, Cap. 3), independente do Quadrante de Fowler; "tactical tornado"; regra dos 10-20% de investimento; caso Facebook "move fast and break things"
- [[wiki/sources/por-que-code-bases-degradam-estrategias-code-rot]] — hotfix sob pressão como fonte típica de dívida imprudente; a [[wiki/concepts/folga-de-capacidade-slack|folga de ~20%]] como forma de não *ter* que emitir dívida ao responder a imprevistos
- [[wiki/sources/filosofia-design-software-podcast-eduardo-matos-otavio-santana-mauricio-linhares]] — hábito prático de linkar ticket ao código no momento de aceitar uma solução tática, com o que precisa ser revisto documentado explicitamente
- [[wiki/sources/developers-not-writing-tests-xunitpatterns]] — cunha "test debt": caso nomeado do mesmo mecanismo, ancorado especificamente em ausência de testes automatizados
- [[wiki/sources/test-debt-xunitpatterns]] — verbete de glossário isolando a definição formal de "test debt" e a origem do vocabulário de "dívida" (lista Industrial XP)
- [[wiki/sources/filosofia-do-design-de-software-cap-02-natureza-da-complexidade]] — complexidade incremental e tolerância zero (cap. 2.4)
- [[wiki/sources/filosofia-do-design-de-software-cap-03-codigo-funcional-nao-e-suficiente]]: texto do cap. 3; corrige que Ousterhout não cunha "dívida técnica" e que o "para sempre" não se limita à dívida imprudente
- [[wiki/sources/filosofia-do-design-de-software-cap-16-modificando-codigo-existente]] — 16.1: gambiarra aceita com prazo de 3 meses × 2 horas ou incompatibilidade entre equipes; fração do esforço para limpeza
- [[wiki/sources/design-stamina-hypothesis-martin-fowler]] — dívida como ferramenta tem prazo: só abaixo da payoff line, que Fowler põe em semanas
- [[wiki/sources/technical-debt-martin-fowler]] — a metáfora como desculpa: análise de dívida por urgência quase nunca é feita; juros cobram rápido; estimativas imprecisas
