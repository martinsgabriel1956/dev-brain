---
type: entity
title: "Uncle Bob (Robert C. Martin)"
aliases: ["uncle bob", "robert c. martin", "robert cecil martin"]
date_created: 2026-07-03
date_updated: 2026-12-10
source_count: 38
tags: [clean-code, clean-architecture, solid, autor, quality-gate]
skill: tech-mentor-backend
status: stub
---

# Uncle Bob (Robert C. Martin)

Autor e figura conhecida da indústria de software, associado aos princípios de Clean Code, Clean Architecture e SOLID. Citado numa thread do Twitter reagindo a uma afirmação de que SQL nunca deveria ter sido incorporado a programas de computador — SQL teria sido pensado originalmente como linguagem de console para relatórios, não para uso embutido em aplicações.

## Contexto da Menção

Numa thread analisada em [[wiki/sources/sql-nao-e-banco-de-dados-uncle-bob]], Uncle Bob reage a uma afirmação (atribuída a outro "Bob" na thread) de que incorporar SQL em programas foi "um dos erros mais graves da nossa indústria". A discussão gerou confusão generalizada no Twitter, com muitos comentaristas comparando SQL a NoSQL — um eixo de discussão diferente do que estava sendo levantado (SQL embutido no código vs. abstraído por camadas como ORM/DSL).

**Nota de verificação**: a transcrição de origem não cita URL nem data da thread, e o autor da transcrição não confirma se o post referenciado ("Bob Tables: SQL is Demon Spawn...") é de fato de Robert C. Martin. Tratar a atribuição com cautela.

## Boy Scout Rule

Segunda menção, em [[wiki/sources/5-principios-que-mudaram-como-programador]]: Uncle Bob é creditado como quem popularizou a [[wiki/concepts/boy-scout-rule]] na comunidade de programação — a prática de deixar o código um pouco mais limpo a cada mudança feita numa base de código existente.

## Análise Estática no Pull Request como Não Negociável

Terceira menção, em [[wiki/sources/quality-gate-ratchet-multiplos-agentes-ia]]: citado via Twitter argumentando que programadores são lentos para escrever código, mas isso não é motivo para abrir mão de qualidade — a recomendação concreta atribuída a ele é colocar análise estática e análise de qualidade de código diretamente no fluxo de pull request. O autor da fonte credita essa citação como o gatilho direto que o levou a montar seu próprio [[wiki/concepts/quality-gate|quality gate]] com padrão [[wiki/concepts/ratchet-baseline|ratchet]].

## Objetos vs. Estruturas de Dados (Post de Blog)

Quarta menção, em [[wiki/sources/objetos-vs-estruturas-de-dados-clean-architecture]]: um post do blog de Uncle Bob, escrito em formato de diálogo, define **objeto** e **estrutura de dados** como conceitos literalmente opostos — objeto é um conjunto de funções que operam sobre dados implícitos/encapsulados; estrutura de dados é um conjunto de dados operados por funções implícitas/externas. A partir dessa definição, Uncle Bob argumenta que não existe mapeamento direto entre objetos e relações de banco de dados (só transferência de dados), e sugere que "Object-Relational Mapper" é um nome equivocado. Essa distinção é a base teórica de [[wiki/concepts/objeto-vs-estrutura-de-dados]], que por sua vez fundamenta como [[wiki/concepts/clean-architecture]] alterna entre objetos (Entities, Use Cases, Presenter) e estruturas de dados (Input/Output Data, ViewModel) no fluxo de uma aplicação web — diagrama descrito no livro *Clean Architecture* do próprio Uncle Bob.

**Nota de verificação (resolvida em 2026-08-23)**: confirmado contra a fonte primária — ver "Post Original 'Classes vs. Data Structures' (Fonte Primária)" ao final desta página.

## Livro *Arquitetura Limpa na Prática* (Otávio Lemos)

Quinta menção, em [[wiki/sources/arquitetura-limpa-na-pratica]]: o livro inteiro de Otávio Lemos é um tutorial prático em torno da Clean Architecture de Robert Martin, com um estudo de caso completo em TypeScript. Traz uma anedota pessoal do autor: um bate-papo com Robert Martin no canal do YouTube do próprio Otávio, no qual Martin defende que validação sintática de dados (formato de email, por exemplo) pode ficar em camadas mais externas — posição da qual Otávio conscientemente se desvia no livro, preferindo validar já na camada de Entidades para tornar o modelo mais autocontido.

## Post no Twitter/X: "Não Leio Mais Nenhuma Linha de Código dos Meus Agentes"

Sexta menção, em [[wiki/sources/uncle-bob-direito-de-nao-ler-codigo-agentes-ia]]: post recente (segundo a fonte, "semana passada") em que Uncle Bob afirma não ler mais nenhuma linha de código escrita pelos seus agentes de IA — aparente contradição com o argumento central de *Clean Code* de que se lê muito mais código do que se escreve, logo ele deve ser extremamente legível. O vídeo resolve a aparente contradição argumentando que o leitor mudou (é o próprio agente que lê cada linha, toda vez), mas as mesmas regras de legibilidade seguem se aplicando a esse novo leitor.

A parte central do post, segundo o autor da fonte, não é a frase de abertura e sim a segunda metade — a lista do que Uncle Bob faz **no lugar** de ler código: teste unitário, teste Gherkin, procedimento de QA, métrica de qualidade e mutation test ("vários outros"). Cada item citado pega um tipo de erro que os demais deixam passar — ver [[wiki/concepts/teste-de-mutacao]] e [[wiki/concepts/bdd]]. A fonte também traz uma nota de contexto pessoal citada pelo próprio Uncle Bob no Twitch: ele programa desde os anos 60, o que segundo o autor do vídeo explica a velocidade com que consegue confiar no próprio harness — resumida na frase "o direito de não ler código é conquistado, não copiado."

**Nota de verificação**: assim como nas menções anteriores, a fonte não cita URL nem data exata do post — tratar a atribuição e a citação textual com a mesma cautela já registrada acima.

## Segundo Post/Vídeo Sobre o Mesmo Tema: Quatro Técnicas de Gate de CI

Sétima menção, em [[wiki/sources/quatro-tecnicas-ci-cd-gate-qualidade-codigo-ia-uncle-bob]]: um vídeo de reação diferente, mas ao mesmo tipo de post de Uncle Bob sobre não revisar código de agentes e confiar em métricas (cobertura, dependency structure, complexidade ciclomática, tamanho de módulo, mutation tests) — não fica claro se é o mesmo tweet da sexta menção ou um post distinto na mesma janela de tempo. Essa fonte foca menos no debate teórico (função pequena vs. módulo profundo) e mais em detalhar quatro gates de CI concretos e bloqueáveis a partir da mesma lista: [[wiki/concepts/complexidade-ciclomatica|complexidade ciclomática]] com limite (CCN 1–20), cobertura + [[wiki/concepts/teste-de-mutacao|mutation testing]] com `mutmut`, limite de tamanho de arquivo (300 linhas), e análise de [[wiki/concepts/acoplamento|estrutura de dependências]] (import circular, camadas invertidas, módulo de API vs. implementação). O autor fecha admitindo que sua concordância com Uncle Bob é motivada por uma limitação prática: gera ~10.000 linhas de código por dia e não consegue revisar esse volume manualmente.

**Nota de verificação**: mesma cautela de atribuição das menções anteriores — sem URL nem data exata do post na fonte.

## Generalização de OCP + LSP em Dependency Inversion (1996)

Oitava menção, em [[wiki/sources/principios-solid-ilustrados]]: segundo a fonte, Robert C. Martin descreveu em 1996 que o uso rigoroso conjunto do [[wiki/concepts/open-closed-principle|Open/Closed]] e do [[wiki/concepts/liskov-substitution-principle|Liskov Substitution]] pode ser generalizado num princípio à parte, o [[wiki/concepts/dependency-inversion-principle|Dependency Inversion Principle]].

**Nota de verificação**: atribuição não cross-checada contra a fonte primária (o paper original "The Dependency Inversion Principle", C++ Report, 1996) — tratar como não confirmado até verificação.

## Terceiro Vídeo de Reação (Lucas Montano): Treta com "Fernando" e a Origem nos Anos 60

Nona menção, em [[wiki/sources/code-review-morreu-uncle-bob-push-force-prod-lucas-montano]]: [[wiki/entities/lucas-montano]] reage a mais um post de Uncle Bob sobre não ler código de agentes — desta vez com o elemento novo de uma treta pública no X com um "Fernando" que o cutucou ("tu sabe o que é estar *on call* ou só sabe escrever livros?"). Uncle Bob respondeu que foi líder técnico e passou muitos anos de plantão, e reforçou que começou a programar no final dos anos 60 — dado que Montano usa para reforçar a mesma tese de [[wiki/sources/uncle-bob-direito-de-nao-ler-codigo-agentes-ia]] ("o direito de não ler código é conquistado"). Novos elementos desta fonte: (1) a citação *"Code quality still matters. It matters a lot. I verify it by using tools that measure."*; (2) a observação de que os projetos no GitHub de Uncle Bob parecem *play projects* (ex.: "Missile Command dual platform"), o que reduz o risco de não ler código porque nada crítico vai pra produção; (3) o argumento "ele nunca falou sobre código, falou sobre **regras** mensuráveis". Não fica claro se é o mesmo post das menções anteriores ou um distinto na mesma janela — provavelmente posterior.

**Nota de verificação**: mesma cautela de sempre — a fonte não cita URL nem data, e as citações textuais são reportadas de segunda mão.

## Métricas de Acoplamento (Abstração, Instabilidade, Sequência Principal)

Décima menção, em [[wiki/sources/medindo-e-entendendo-acoplamento-matheus-castiglioni]]: o post de [[wiki/entities/matheus-castiglioni]] apresenta (sem citar a fonte explicitamente, mas de forma inequívoca) o conjunto de métricas de pacote que Robert C. Martin definiu em *Agile Software Development* / *Clean Architecture* — acoplamento **aferente** (Ca) e **eferente** (Ce), **abstração** `A = ma/(ma+mc)`, **instabilidade** `I = Ce/(Ca+Ce)`, **distância da sequência principal** `D = |A + I − 1|`, e as duas regiões-armadilha do gráfico A×I: **zona de dor** e **zona de inutilidade**. Consolidadas em [[wiki/concepts/metricas-de-acoplamento]]. É a base quantitativa da mesma "análise de estrutura de dependências" que aparece como gate de CI na sétima menção ([[wiki/sources/quatro-tecnicas-ci-cd-gate-qualidade-codigo-ia-uncle-bob]]).

**Nota de verificação**: atribuição a Uncle Bob é inferência de alta confiança (as fórmulas são exatamente as dele), mas o post-fonte não o nomeia explicitamente.

## Post Original "Classes vs. Data Structures" (Fonte Primária)

Décima primeira menção, em [[wiki/sources/classes-vs-estruturas-de-dados-uncle-bob]]: leitura completa do post original do blog Clean Coder, "Classes vs. Data Structures", publicado em 16/06/2019 (`blog.cleancoder.com/uncle-bob/2019/06/16/ObjectsAndDataStructures.html`) — resolve a nota de verificação da quarta menção acima (título exato, URL, autoria, todos confirmados). O post, em formato de diálogo socrático, vai além do que a transcrição de vídeo da quarta menção cobria: introduz o exemplo de formas geométricas (`Square`/`Circle`/`Triangle`) para mostrar que objetos e estruturas de dados invertem o trade-off de extensibilidade — fácil adicionar tipo vs. fácil adicionar operação, formalizado depois na literatura como [[wiki/concepts/expression-problem|Expression Problem]] — e usa esse mesmo exemplo para explicar **Dependency Inversion** pelo ângulo da direção de dependência de arquivos-fonte e do custo de recompilação/redeploy em cascata, não pelo ângulo usual de injeção de dependência.

## Décima Segunda Menção: Signatário do Manifesto e Citação "Não Existe Metodologia Ágil, Existe Ser Ágil"

Em [[wiki/sources/agilidade-manifesto-agil-fabio-akita]], citado como um dos 17 signatários do Manifesto para o Desenvolvimento Ágil de Software (2001), e parafraseado defendendo uma posição radical: não existe "metodologia ágil" nem "implementar ágil" — existem métodos e práticas adotados por profissionais que **são** ágeis, ou não são. Essa citação sustenta o argumento central da fonte de que o termo foi distorcido de adjetivo para substantivo vendável — ver [[wiki/concepts/manifesto-agil-como-adjetivo]]. O autor da fonte (Akita) relata ter trocado ideias pessoalmente com Uncle Bob e descreve-o como "muito eloquente, um excelente orador", alertando que é fácil ser convencido só pelo carisma.

**Nota de verificação**: mesma cautela de atribuição das menções anteriores — a citação é parafraseada pela transcrição de Akita, sem link, data ou texto exato do post/palestra original de Uncle Bob.

## Décima Terceira Menção: Entrevista na RailsConf 2010

Em [[wiki/sources/agile-a-verdade-por-tras-do-metodo-akita]], [[wiki/entities/fabio-akita]] conta ter dito a Martin, na RailsConf 2010, sua teoria sobre o que motivou Ken Schwaber a criar a certificação de Scrum. A página da entrevista confirma a conversa sobre certificações e Ágil e a história do manifesto ([external](https://www.akitaonrails.com/2010/06/16/railsconf-2010-video-entrevista-robert-martin/)), mas a teoria só estaria no vídeo, não assistido.

## Classes um pouco maiores (Ousterhout, cap. 5)

No cap. 5 de *A Philosophy of Software Design*, Ousterhout diz que o ocultamento de informação "muitas vezes pode ser melhorado tornando uma classe um pouco maior", e usa como exemplo a fusão de duas classes rasas de um servidor HTTP ([[wiki/sources/filosofia-do-design-de-software-cap-05-ocultacao-de-informacao-e-vazamento]], 5.5). É a primeira aparição, no livro, do desacordo com a regra de classes e funções pequenas que ele explicita no cap. 9.

## A resposta de Ousterhout a *Clean Code* (cap. 9)

[[wiki/sources/filosofia-do-design-de-software-cap-09-melhor-juntos-ou-melhor-separados]] (9.8) cita o cap. 3 de *Clean Code* (funções pequenas, depois menores ainda; blocos de `if` com uma linha; um ou dois níveis de indentação) e responde que, abaixo de algumas dezenas de linhas, encurtar pouco ajuda e cada divisão é mais uma interface: "Não sacrifique a profundidade em prol do tamanho." O livro atribui a Martin "até mesmo 10 linhas é algo longo demais"; a regra das 20 linhas da 9.7 é de sala de aula. Ver [[wiki/concepts/juntar-ou-separar]].

## "Comentários são sempre falhas" e a resposta de Ousterhout (cap. 12)

[[wiki/sources/filosofia-do-design-de-software-cap-12-por-que-escrever-comentarios]] (12.6) cita o capítulo de comentários de *Clean Code* ("na melhor das hipóteses, um mal necessário"; "comentários são sempre falhas") e responde que a informação dos comentários é diferente da do código e hoje não cabe nele. Critica a técnica de extrair blocos em métodos com nomes longos no lugar de comentários e teme que a filosofia leve programadores a evitar comentários "para não parecerem fracassados". É a segunda discordância nomeada do livro com Martin, depois do tamanho dos métodos (cap. 9).

## No JavaScript Ninja, aula bônus

Em [[wiki/sources/javascript-ninja-objetos-garbage-collection-e-encerramento]], *Clean Code* (o autor não é nomeado) é o primeiro livro da lista de [[wiki/entities/fernando-daciuk|Fernando Daciuk]]: "todo programador deveria ler esse livro", de preferência em inglês, mesmo com exemplos em Java, por ensinar nomes, funções e espaço em branco.

## Programação funcional e segregação de mutabilidade (aula 10 de Otávio Lemos)

O cap. 6 de *Clean Architecture* chega ao curso de [[wiki/entities/otavio-lemos]]: todos os problemas de concorrência vêm de variáveis mutáveis, e a recomendação é separar componentes imutáveis dos mutáveis e proteger estes com transactional memory ([[wiki/concepts/segregacao-de-mutabilidade]]). O fecho da Parte II: o software continua sendo sequência, seleção, iteração e indireção ([[wiki/sources/arquitetura-limpa-otavio-lemos-aula-10-programacao-funcional]]).

## SOLID no curso de Otávio Lemos (aula 11)

Panorama da Parte III de *Clean Architecture*: os princípios nasceram em discussões de Martin na USENET nos anos 1980, e o acrônimo veio de Michael Feathers por volta de 2004. Valem para qualquer agrupamento de dados e funções e miram o nível médio, abaixo dos componentes ([[wiki/concepts/solid]]; [[wiki/sources/arquitetura-limpa-otavio-lemos-aula-11-solid]]).

## SRP: do "uma razão para mudar" ao ator (aula 12 de Otávio Lemos)

O cap. 7 no curso: "fazer uma coisa só" é regra de função; o SRP evolui de "uma razão para mudar" para "responsável por um, e somente um, ator". O exemplo `Employee` (CFO, COO, CTO) mostra os dois sintomas, [[wiki/concepts/duplicacao-acidental]] e merges, e a solução usa um `EmployeeFacade` que só instancia e delega ([[wiki/sources/arquitetura-limpa-otavio-lemos-aula-12-single-responsibility-principle]]).

## OCP como hierarquia de componentes (aula 13 de Otávio Lemos)

O cap. 8 no curso: o relatório financeiro web e impresso, as classes em componentes (Controller, Interactor, Database, Presenters, Views), fronteiras cruzadas num só sentido e as setas apontando para o que se protege ([[wiki/concepts/hierarquia-de-protecao]]; [[wiki/sources/arquitetura-limpa-otavio-lemos-aula-13-open-closed-principle]]).

## LSP da herança à arquitetura (aula 14 de Otávio Lemos)

O cap. 9 no curso: o LSP começa em hierarquias de herança (licenças, quadrado e retângulo) e se generaliza para qualquer interface, inclusive REST. No agregador de táxis, uma empresa que quebra o formato da URI força um mecanismo de configuração no sistema inteiro ([[wiki/sources/arquitetura-limpa-otavio-lemos-aula-14-liskov-substitution-principle]]).

## ISP da recompilação à arquitetura (aula 15 de Otávio Lemos)

O cap. 10 no curso: depender de uma classe com operações que não se usa força recompilação e redeploy em linguagens compiladas; na arquitetura, depender de um framework que arrasta um banco com features desnecessárias traz redeploys e falhas inesperadas ([[wiki/sources/arquitetura-limpa-otavio-lemos-aula-15-interface-segregation-principle]]).

## DIP: estável vs. volátil (aula 16 de Otávio Lemos)

O cap. 11 no curso: dependências de código-fonte devem apontar para abstrações, mas a regra só vale para o concreto volátil; `String` é concreto e estável, e tolerado. O main, "sujo", é onde as implementações concretas são injetadas ([[wiki/sources/arquitetura-limpa-otavio-lemos-aula-16-dependency-inversion-principle]]).

## Post original "The Clean Architecture" (2012)

Post de 13/08/2012 no blog Clean Coder que apresenta o diagrama de círculos concêntricos e a [[wiki/concepts/dependency-rule]], integrando cinco arquiteturas anteriores, entre elas o próprio post dele de 2011 sobre [[wiki/concepts/screaming-architecture]] ([[wiki/sources/the-clean-architecture-uncle-bob]]).

## Key Sources


- [[wiki/sources/senioridade-nao-e-so-tecnica-especializacao-negocio-dados-confianca-em-crise]] — contraste com a visão de Linus Torvalds: foco no dia a dia (TDD) vs. perto do processador; ambas válidas
- [[wiki/sources/prompt-context-harness-engineering-tres-pilares]] — citado de memória (sem capítulo/página) pelo gráfico de complexidade-versus-tempo de Clean Architecture, usado como justificativa para investir em [[wiki/concepts/harness|harness engineering]]
- [[wiki/sources/medindo-e-entendendo-acoplamento-matheus-castiglioni]] — métricas de acoplamento de pacote (A, I, D, aferente/eferente, zonas de dor/inutilidade), atribuição inferida
- [[wiki/sources/sql-nao-e-banco-de-dados-uncle-bob]]
- [[wiki/sources/principios-solid-ilustrados]] — atribuição da generalização de OCP+LSP em Dependency Inversion (1996), não confirmada contra fonte primária
- [[wiki/sources/5-principios-que-mudaram-como-programador]]
- [[wiki/sources/quality-gate-ratchet-multiplos-agentes-ia]] — citação sobre análise estática em PR como gatilho para o setup de quality gate do autor
- [[wiki/sources/objetos-vs-estruturas-de-dados-clean-architecture]] — post de blog sobre objeto vs. estrutura de dados, e diagrama de cenário web do livro *Clean Architecture*
- [[wiki/sources/classes-vs-estruturas-de-dados-uncle-bob]] — post original "Classes vs. Data Structures" (fonte primária, lido na íntegra): confirma título/URL/data, adiciona o exemplo Square/Circle/Triangle (Expression Problem) e o argumento de Dependency Inversion via direção de dependência de código-fonte
- [[wiki/sources/arquitetura-limpa-na-pratica]] — livro-tutorial inteiro construído em torno da Clean Architecture de Martin, incluindo anedota de bate-papo pessoal sobre onde validar dados de entrada
- [[wiki/sources/uncle-bob-direito-de-nao-ler-codigo-agentes-ia]] — post recente sobre não ler mais código de agentes, e o harness (testes, Gherkin, QA, métricas, mutation testing) que sustenta essa afirmação
- [[wiki/sources/quatro-tecnicas-ci-cd-gate-qualidade-codigo-ia-uncle-bob]] — segundo vídeo sobre o mesmo tema, detalhando quatro gates de CI concretos (CCN, cobertura+mutation, tamanho de módulo, dependency structure)
- [[wiki/sources/ninguem-mais-revisa-codigo-ia-migracao-review-galego]] — terceiro vídeo de reação (Galego): concorda que as métricas são objetivas mas insuficientes, e propõe a matriz risco × dificuldade para migrar de "reviso tudo" para "não reviso"
- [[wiki/sources/code-review-morreu-uncle-bob-push-force-prod-lucas-montano]] — vídeo de Lucas Montano: treta com "Fernando" sobre estar on call, origem nos anos 60, citação "code quality still matters... tools that measure", projetos GitHub como play projects
- [[wiki/sources/busca-linear-e-binaria-giovana]] — menção contextual: seu livro *Código Limpo* (*Clean Code*) usado como objeto físico na analogia da busca (procurar a página 310)
- [[wiki/sources/agilidade-manifesto-agil-fabio-akita]] — signatário do manifesto de 2001; citação parafraseada "não existe metodologia ágil, existe ser ágil"
- [[wiki/sources/agile-a-verdade-por-tras-do-metodo-akita]] — entrevista de 2010 sobre certificações e Ágil; teoria sobre Schwaber não conferida
- [[wiki/sources/filosofia-do-design-de-software-cap-05-ocultacao-de-informacao-e-vazamento]] — "tornar uma classe um pouco maior" contra a regra de classes pequenas
- [[wiki/sources/filosofia-do-design-de-software-cap-09-melhor-juntos-ou-melhor-separados]] — 9.8: Ousterhout cita e contesta a regra de funções pequenas de *Clean Code*
- [[wiki/sources/filosofia-do-design-de-software-cap-12-por-que-escrever-comentarios]] — cap. 12: "comentários são sempre falhas" citado e rebatido
- [[wiki/sources/arquitetura-limpa-otavio-lemos-aula-0-motivando-a-arquitetura-limpa]] — aula 0 do curso de Otávio Lemos, que parafraseia a introdução da Parte I de *Clean Architecture* (fazer funcionar é fácil; fazer certo é difícil; software feito certo precisa de uma fração das pessoas)
- [[wiki/sources/arquitetura-limpa-otavio-lemos-aula-1-os-4-sintomas-de-um-sistema-podre]] — aula 1 do curso de Otávio Lemos: os quatro sintomas de design podre do artigo *Design Principles and Design Patterns* (2000), sem atribuição; ver [[wiki/concepts/sintomas-de-design-podre]]
- [[wiki/sources/arquitetura-limpa-otavio-lemos-aula-2-o-que-e-arquitetura-de-software]] — aula 2 do curso de Otávio Lemos: cap. 1 de *Clean Architecture*, "não há diferença" entre arquitetura e design; analogia da planta da casa
- [[wiki/sources/arquitetura-limpa-otavio-lemos-aula-3-objetivo-da-arquitetura-limpa]] — aula 3 do curso de Otávio Lemos: estudo de caso do cap. 1 de *Clean Architecture* (time de ~20 para ~1.200, custo por linha ~30-40x, folha de US$ 20 mi/mês) e a fábula da lebre
- [[wiki/sources/arquitetura-limpa-otavio-lemos-aula-4-os-dois-valores-do-software]] — aula 4 do curso de Otávio Lemos: cap. 2 de *Clean Architecture* ("A Tale of Two Values"); ver [[wiki/concepts/dois-valores-do-software]]
- [[wiki/sources/arquitetura-limpa-otavio-lemos-aula-5-breve-historia-da-computacao]]: aula 5 do curso de Otávio Lemos: a história que abre a Parte II (paradigmas)
- [[wiki/sources/arquitetura-limpa-otavio-lemos-aula-6-overview-dos-paradigmas-de-programacao]]: aula 6: cap. 3, paradigmas como restrições
- [[wiki/sources/arquitetura-limpa-otavio-lemos-aula-7-programacao-estruturada]]: aula 7: cap. 4, programação estruturada e falseabilidade
- [[wiki/sources/arquitetura-limpa-otavio-lemos-aula-9-programacao-orientada-a-objetos]]: aula 9: cap. 5, OO como inversão de dependência e arquitetura de plugins
- [[wiki/sources/javascript-ninja-objetos-garbage-collection-e-encerramento]]: JavaScript Ninja, aula bônus, vídeo 06: Clean Code recomendado no encerramento do curso
- [[wiki/sources/arquitetura-limpa-otavio-lemos-aula-10-programacao-funcional]]: aula 10: cap. 6, programação funcional e segregação de mutabilidade
- [[wiki/sources/arquitetura-limpa-otavio-lemos-aula-11-solid]]: aula 11: Parte III, panorama dos princípios SOLID
- [[wiki/sources/arquitetura-limpa-otavio-lemos-aula-12-single-responsibility-principle]]: aula 12: cap. 7, SRP com atores e o exemplo Employee
- [[wiki/sources/arquitetura-limpa-otavio-lemos-aula-13-open-closed-principle]]: aula 13: cap. 8, OCP no nível de arquitetura
- [[wiki/sources/arquitetura-limpa-otavio-lemos-aula-14-liskov-substitution-principle]]: aula 14: cap. 9, LSP em herança e em interfaces REST
- [[wiki/sources/arquitetura-limpa-otavio-lemos-aula-15-interface-segregation-principle]]: aula 15: cap. 10, ISP em classes e na arquitetura
- [[wiki/sources/arquitetura-limpa-otavio-lemos-aula-16-dependency-inversion-principle]]: aula 16: cap. 11, DIP
- [[wiki/sources/the-clean-architecture-uncle-bob]] — post original de 2012 que apresenta a Clean Architecture
