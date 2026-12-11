---
type: concept
title: "Emergent Design"
aliases: ["design emergente", "emergent design"]
date_created: 2026-09-04
date_updated: 2026-12-11
source_count: 6
tags: [testes, tdd, design, xunit, bduf]
skill: tech-mentor-testing
status: stable
---

# Emergent Design

Termo do glossário do xUnitPatterns.com ([[wiki/entities/gerard-meszaros]]), com verbete próprio dedicado em [[wiki/sources/emergent-design-xunitpatterns]]: o **oposto formal de [[wiki/concepts/bduf|BDUF]]** (Big Design, Up Front). Consiste em deixar o design certo ser **descoberto** à medida que o software evolui lentamente para passar em **um teste de cada vez** durante o [[wiki/concepts/tdd|test-driven development]] — em vez de o design ser definido antecipadamente.

É essa característica que distingue [[wiki/concepts/tdd|test-driven development]] de [[wiki/concepts/test-first-development|test-first development]], termo mais genérico que só implica "escrever o teste antes", sem exigir incrementalidade teste-a-teste.

Ver a discussão informal já existente em [[wiki/concepts/tdd]] ("As duas escolas") — a escola London/Mockist é descrita como tendo "o design emerge das interfaces que o teste exige", mesma ideia, agora com termo e fonte primária formais.

## Ousterhout contra (cap. 19)

A 19.4 de [[wiki/sources/filosofia-do-design-de-software-cap-19-tendencias-de-software]] é a crítica mais direta da wiki ao design emergente: construir a abstração um teste de cada vez a monta em pedaços que não se encaixam; melhor projetá-la de uma vez quando for necessária ([[wiki/concepts/incrementos-como-abstracoes]]).

## Também conta como design (Fowler, 2007)

[[wiki/sources/design-stamina-hypothesis-martin-fowler]] inclui o design evolutivo na definição de design. Fazer design emergente não é "não fazer design": o projeto sem design do gráfico de Fowler é o que não investe em nenhuma das duas formas. Ver [[wiki/concepts/design-stamina-hypothesis]].

## Key Sources

- [[wiki/sources/emergent-design-xunitpatterns]] — **fonte primária dedicada**: define o termo diretamente e nomeia o oposto formal, [[wiki/concepts/bduf|BDUF]]
- [[wiki/sources/bduf-xunitpatterns]] — fonte primária do termo-oposto: confirma BDUF diretamente, fechando o par de contraste com fonte dedicada dos dois lados
- [[wiki/sources/test-driven-development-xunitpatterns]] — cita o termo, cunhado por contraste com test-first development
- [[wiki/sources/test-first-development-xunitpatterns]] — confirma, pelo lado do termo-irmão test-first, que essa é a característica que TDD acrescenta e test-first não exige
- [[wiki/sources/filosofia-do-design-de-software-cap-19-tendencias-de-software]] — 19.4: crítica ao design que emerge um teste de cada vez
- [[wiki/sources/design-stamina-hypothesis-martin-fowler]] — design evolutivo conta como esforço de design; "sem design" é não fazer nem um nem outro
