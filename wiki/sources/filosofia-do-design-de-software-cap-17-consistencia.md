---
type: source
title: "A Filosofia do Design de Software — Cap. 17: Consistência"
aliases: ["philosophy of software design cap 17", "ousterhout capítulo 17", "consistency", "consistência", "when in rome", "em roma faça como os romanos", "don't change existing conventions", "não mude as convenções existentes"]
date_created: 2026-12-03
date_updated: 2026-12-03
source_file: /home/gabriel-martins/Documentos/dev-brain/raw/filosofia-do-design-de-software-cap-17-consistencia.md
source_url: ""
author: "John Ousterhout (tradução do usuário)"
date_published: "2018 (1ª ed.), 2021 (2ª ed.)"
date_ingested: 2026-12-03
source_count: 0
tags: [design, ousterhout, traducao, consistencia, convencoes, style-guide, design-patterns, invariantes, code-review, pre-commit, carga-cognitiva]
skill: tech-mentor-backend
status: stable
---

## TL;DR

Tradução do usuário do capítulo 17 de *A Philosophy of Software Design*, de [[wiki/entities/john-ousterhout]]. Capítulo curto. Consistência é fazer coisas semelhantes de modo semelhante e coisas diferentes de modo diferente; dá **alavancagem cognitiva** (aprendeu num lugar, entende os outros) e reduz erros, porque suposições tiradas de algo familiar passam a ser seguras. **17.1:** cinco níveis em que aparece: nomes (cap. 14), estilo de código, interfaces com várias implementações, padrões de projeto e invariantes. **17.2:** como garantir: documentar as convenções (gerais na wiki do projeto, locais no código), impor com ferramenta (o script pre-commit contra *carriage returns* num projeto do autor) e com code review, "Em Roma, faça como os romanos" e não mudar convenções existentes sem informação nova significativa e disposição para atualizar todos os usos antigos. **17.3:** consistência demais também é erro: forçar coisas diferentes na mesma abordagem gera complexidade; só vale se "se algo se parece com um x, então realmente é um x". **17.4:** é outra forma da mentalidade de investimento. Ver [[wiki/concepts/consistencia-no-design-de-software]].

## Key Claims

**Claim:** Consistência significa coisas semelhantes feitas de maneiras semelhantes e coisas diferentes de maneiras diferentes. Cria alavancagem cognitiva: aprendido um lugar, o mesmo conhecimento explica na hora os outros que usam a mesma abordagem. Sem ela, cada situação é aprendida em separado, e isso leva mais tempo.
**Evidence:** Introdução do capítulo, primeiro parágrafo. Ver [[wiki/concepts/carga-cognitiva]].
**Confidence:** alta quanto ao argumento; sem dado.

**Claim:** Consistência reduz erros. Num sistema inconsistente, duas situações parecem iguais e são diferentes; o desenvolvedor reconhece um padrão familiar e faz suposições erradas. Num sistema consistente, as suposições tiradas do familiar são seguras.
**Evidence:** Introdução, segundo parágrafo. É o mecanismo da obscuridade em [[wiki/concepts/causas-de-complexidade-ousterhout]], que o cap. 2 já ligava a inconsistência.
**Confidence:** alta quanto ao argumento; sem dado.

**Claim:** Nomes são o primeiro nível de consistência, já tratado no cap. 14.
**Evidence:** 17.1, "Nomes". Remete aos três requisitos da 14.4 ([[wiki/concepts/naming]], [[wiki/sources/filosofia-do-design-de-software-cap-14-escolhendo-nomes]]).
**Confidence:** alta.

**Claim:** Guias de estilo modernos restringem o programa muito além do que o compilador impõe: indentação, chaves, ordem das declarações, nomenclatura, comentários e restrições a recursos perigosos da linguagem. Deixam o código mais fácil de ler e reduzem alguns tipos de erro.
**Evidence:** 17.1, "Estilo de código". O livro não cita guia específico.
**Confidence:** alta quanto à descrição; "reduzem alguns tipos de erro" sem dado.

**Claim:** Uma interface com várias implementações é consistência: entendida uma implementação, as outras ficam mais fáceis, porque já se sabe o que precisam fornecer.
**Evidence:** 17.1, "Interfaces". Mesmo argumento da 7.2 (várias implementações da mesma interface reduzem a carga; [[wiki/sources/filosofia-do-design-de-software-cap-07-camada-diferente-abstracao-diferente]]) e do [[wiki/concepts/polimorfismo]].
**Confidence:** alta.

**Claim:** Padrões de projeto (ex.: model-view-controller para interface de usuário) são soluções amplamente aceitas para problemas comuns. Usar um padrão existente acelera a implementação, aumenta a chance de funcionar e deixa o código mais óbvio para o leitor. A 19.5 volta ao assunto.
**Evidence:** 17.1, "Padrões de projeto". A N.T. registra *design patterns* como "padrões de projeto" e mantém MVC em inglês. Ver [[wiki/concepts/design-patterns]].
**Confidence:** alta quanto ao argumento; "maior probabilidade de funcionar" sem dado.

**Claim:** Invariante é uma propriedade de variável ou estrutura que é sempre verdadeira (ex.: toda linha de um armazenamento de texto termina com quebra de linha). Invariantes reduzem os casos especiais que o código precisa considerar e facilitam raciocinar sobre o sistema.
**Evidence:** 17.1, "Invariantes". Liga-se a [[wiki/concepts/precondicao-poscondicao-invariante]] e aos casos especiais do cap. 10 ([[wiki/concepts/define-errors-out-of-existence]]).
**Confidence:** alta.

**Claim:** Consistência é difícil de manter com muita gente por muito tempo: um grupo não conhece as convenções de outro, e novatos violam regras que não conhecem e criam convenções conflitantes.
**Evidence:** 17.2, primeiro parágrafo. Ver [[wiki/concepts/onboarding-de-codebase]].
**Confidence:** alta quanto à observação; sem dado.

**Claim:** Documente. Um documento com as convenções gerais mais importantes (ex.: diretrizes de estilo) num lugar de destaque, como a wiki do projeto; novatos leem ao entrar, veteranos revisam de vez em quando; dá para partir de um guia publicado na Web. Convenções locais, como invariantes, vão num lugar apropriado do código. "Se você não escrever as convenções, é improvável que outras pessoas as sigam."
**Evidence:** 17.2, "Documente". A documentação de invariantes no código bate com a 13.3 (invariante no comentário da variável).
**Confidence:** alta quanto à recomendação.

**Claim:** Imponha. Mesmo documentadas, ninguém lembra de todas as convenções. A melhor maneira é uma ferramenta que verifica violações, e o código não entra no repositório sem passar por ela. Verificadores automatizados funcionam muito bem para convenções sintáticas de baixo nível.
**Evidence:** 17.2, "Imponha", primeiro parágrafo. É o "sensor" de [[wiki/concepts/sensores-vs-guias]] aplicado a convenções; a documentação é o "guia".
**Confidence:** alta quanto à recomendação.

**Claim:** Num projeto do autor, desenvolvedores Unix (linhas terminadas em *newline*) e Windows (*carriage-return* + *newline*) se atropelavam: uma pequena edição fazia o editor trocar todos os terminadores, o diff mostrava o arquivo inteiro alterado e as mudanças reais sumiam. A convenção "só *newlines*" existia, mas cada novato trazia uma enxurrada de problemas. Um script executado antes de cada commit passou a interromper o commit de arquivos com *carriage returns* e, rodado à mão, consertar os arquivos. Eliminou o problema e treinou os novatos.
**Evidence:** 17.2, "Imponha", segundo e terceiro parágrafos. Hoje o mesmo se faz com `.gitattributes` (`* text=auto eol=lf`) ou `core.autocrlf` no Git e `end_of_line = lf` no [[wiki/concepts/editorconfig]] `[external]` ([git-scm.com/docs/gitattributes](https://git-scm.com/docs/gitattributes)). Ver [[wiki/concepts/git]].
**Confidence:** alta quanto ao relato; é experiência do autor, sem dado.

**Claim:** Code reviews também impõem convenções e educam novatos. Quanto mais detalhistas os revisores, mais rápido a equipe aprende as convenções e mais limpo fica o código.
**Evidence:** 17.2, "Imponha", último parágrafo. Ver [[wiki/concepts/code-review]].
**Confidence:** alta quanto à recomendação; a relação com detalhismo é opinião.

**Claim:** "Em Roma, faça como os romanos" é a convenção mais importante. Ao trabalhar num arquivo novo, observe como o código está estruturado: públicos antes de privados? métodos em ordem alfabética? *camel case* (`firstServerName`) ou *snake case* (`first_server_name`)? O que parecer convenção, siga. Antes de uma decisão de design, pergunte se decisão semelhante já foi tomada no projeto; se sim, ache o exemplo e use a mesma abordagem.
**Evidence:** 17.2, "Em Roma...". A N.T. traduz o ditado *When in Rome, do as the Romans do* pelo equivalente português e mantém *camel case*, *snake case*, *commit*, *newlines* e *carriage-return* em inglês.
**Confidence:** alta.

**Claim:** Não mude as convenções existentes. "Ter uma 'ideia melhor' não é desculpa suficiente para introduzir inconsistências": o valor da consistência quase sempre supera o de uma abordagem sobre a outra. Duas perguntas antes: há informação nova e significativa, indisponível quando a convenção foi criada? A nova abordagem é tão superior que vale atualizar todos os usos antigos? Se a organização disser sim às duas, atualize e não deixe sinal da convenção antiga; ainda assim, quem não souber da mudança pode reintroduzir a antiga. Reconsiderar convenções raramente é bom uso do tempo.
**Evidence:** 17.2, "Não mude as convenções existentes" (frase em negrito no texto). Ver [[wiki/concepts/refatoracao]] e a tensão com a 16.1 em Contradições.
**Confidence:** alta quanto ao texto; "quase sempre maior" é opinião sem medição.

**Claim:** Consistência também é fazer coisas distintas de maneiras diferentes. Rigor excessivo, como o mesmo nome de variável para coisas diferentes ou um padrão de projeto numa tarefa que não se encaixa nele, gera complexidade e confusão. Consistência só ajuda quando o desenvolvedor confia que "se algo se parece com um x, então realmente é um x".
**Evidence:** 17.3, parágrafo único. O exemplo do nome é o bug do `block` (14.1); o do padrão antecipa a 19.5.
**Confidence:** alta.

**Claim:** Consistência é a mentalidade de investimento de novo: trabalho para definir convenções, criar verificadores, procurar situações semelhantes e educar nas revisões. O retorno é código mais óbvio, entendido mais rápido e com mais precisão, com mais agilidade e menos bugs.
**Evidence:** 17.4, parágrafo único. Ver [[wiki/concepts/programacao-tatica-vs-estrategica]].
**Confidence:** alta quanto ao argumento; retorno sem dado.

## Contradições e nuances com a wiki

- **Resumo do livro completo confere.** [[wiki/sources/filosofia-do-design-de-software-livro-completo]] resume o cap. 17 corretamente (alavancagem cognitiva, documentar, script pre-commit contra *carriage return*, "Em Roma", não mudar convenção por "ideia melhor"). Falta a 17.3 (excesso de consistência) e os cinco níveis da 17.1; registrado lá.
- **Não mudar convenções × manter-se estratégico (cap. 16).** A 16.1 manda deixar o sistema como se tivesse sido projetado com a mudança em mente e diz que não melhorar é piorar. A 17.2 manda não "melhorar" convenções. As duas cabem juntas se a convenção for tratada como parte do design já decidido: melhorar o design não autoriza criar uma segunda convenção ao lado da primeira; trocar a convenção exige as duas perguntas e a atualização completa, que é o refactor estratégico da 16.1 em escala de projeto. Leitura da wiki.
- **Consistência × mito da padronização.** [[wiki/concepts/mito-da-padronizacao-de-arquitetura]] critica regra universal de arquitetura ("microsserviço é sempre melhor"). Não contradiz a 17.2: Ousterhout pede consistência dentro de um sistema, não uma abordagem para todos os sistemas, e a 17.3 condena forçar a mesma abordagem em coisas diferentes. Leitura da wiki.
- **Padrões de projeto: a favor aqui, com ressalva no cap. 19.** A 17.1 trata padrões como ganho de consistência; a 17.3 e a 19.5 (resumida em [[wiki/sources/filosofia-do-design-de-software-livro-completo]]) avisam contra aplicá-los onde não cabem. [[wiki/concepts/design-patterns]] já trazia a ressalva de Akita sobre estudar padrões cedo demais; é outra crítica (pedagógica), não a mesma.
- **Linter na skill.** A skill põe "ESLint + Prettier com fix no pre-commit (husky + lint-staged). Zero debates sobre estilo, zero PR comments sobre formatação" entre os investimentos de alto ROI em DevEx ([skill: tech-mentor-backend, `references/software-craftsmanship.md`]). É a 17.2 com ferramentas atuais. Um ponto diverge: Ousterhout quer revisores detalhistas para ensinar convenções; a skill quer tirar formatação do review. Conciliação: o que a ferramenta verifica sai do review, e o review fica com as convenções que nenhuma ferramenta pega (estrutura, decisões de design, "Em Roma"). Leitura da wiki.
- **Consistência visual.** [[wiki/concepts/consistencia-visual]] traz o mesmo princípio em UI (uma família de ícones, uma paleta, o style guide como guarda) e a nuance "consistência não é harmonia". O paralelo com a 17.3 é direto: tratamento igual só para blocos iguais.
- **Sem dados.** Redução de erros, "maior probabilidade de funcionar", "o valor da consistência quase sempre é maior" e o retorno do investimento são opinião ou relato do autor.

## Entities & Concepts Touched

- [[wiki/entities/john-ousterhout]]
- [[wiki/sources/filosofia-do-design-de-software-livro-completo]]
- [[wiki/sources/filosofia-do-design-de-software-cap-14-escolhendo-nomes]]
- [[wiki/sources/filosofia-do-design-de-software-cap-16-modificando-codigo-existente]]
- [[wiki/concepts/consistencia-no-design-de-software]] (nova)
- [[wiki/concepts/naming]]
- [[wiki/concepts/design-patterns]]
- [[wiki/concepts/precondicao-poscondicao-invariante]]
- [[wiki/concepts/carga-cognitiva]]
- [[wiki/concepts/causas-de-complexidade-ousterhout]]
- [[wiki/concepts/code-review]]
- [[wiki/concepts/programacao-tatica-vs-estrategica]]
- [[wiki/concepts/git]]
- [[wiki/concepts/editorconfig]]
- [[wiki/concepts/sensores-vs-guias]]
- [[wiki/concepts/onboarding-de-codebase]]
- [[wiki/concepts/consistencia-visual]]
- [[wiki/concepts/refatoracao]]

## Próximo capítulo

[[wiki/sources/filosofia-do-design-de-software-cap-18-codigo-deve-ser-obvio]]: o cap. 18 trata de código óbvio e cita a consistência como uma das duas técnicas mais importantes para chegar lá (18.1). A 18.3 a reformula como "aproveitar as informações que os leitores já adquiriram": seguir convenções e corresponder a expectativas. O `RaftClient`, cujo `main` retorna sem a aplicação terminar, é o exemplo de violar uma expectativa.

## Open Questions

- A 17.2 manda perguntar se a nova convenção vale atualizar todos os usos antigos. Com codemods e refatoração automática (inclusive por agentes de código), o custo da migração cai muito. Isso muda a regra, ou o risco de quem não sabe reintroduzir a convenção antiga continua dominando?
- Como distinguir, na prática, "se parece com um x e é um x" (17.3) de "se parece com um x mas não é"? O livro dá exemplos do erro, não um critério.
- Agentes de código seguem "Em Roma" melhor ou pior que um novato humano? Imitam o código vizinho, mas também trazem convenções do treino. (pergunta da wiki, sem fonte)

## Raw Quotes

> "Ter uma 'ideia melhor' não é desculpa suficiente para introduzir inconsistências."

> "se algo se parece com um x, então realmente é um x"

> "Se você não escrever as convenções, é improvável que outras pessoas as sigam."
