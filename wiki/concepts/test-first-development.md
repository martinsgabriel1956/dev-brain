---
type: concept
title: "Test-First Development"
aliases: ["test first development", "desenvolvimento orientado a testes primeiro"]
date_created: 2026-09-04
date_updated: 2026-12-03
source_count: 5
tags: [testes, tdd, xunit]
skill: tech-mentor-testing
status: stable
---

# Test-First Development

Termo do glossário do xUnitPatterns.com ([[wiki/entities/gerard-meszaros]]) para a prática genérica de **escrever e automatizar os testes antes do código de produção**, garantindo que as responsabilidades de cada unidade fiquem claras antes de serem codificadas. É o guarda-chuva mais amplo do qual [[wiki/concepts/tdd|test-driven development]] é um caso específico: TDD acrescenta a exigência de que o código evolua **um teste de cada vez** (ver [[wiki/concepts/emergent-design]]), enquanto test-first development, por si só, não exige essa incrementalidade — é possível escrever todos os testes antes e só depois implementar o código de uma vez, e ainda assim ser "test-first".

Pode ser aplicado em dois níveis, dependendo de quais testes o time escolhe automatizar: **unit test** ou **customer test** (funcionalidade visível ao cliente — ver [[wiki/concepts/piramide-de-testes]]). Praticar test-first no nível de customer test é exatamente a definição de [[wiki/concepts/storytest-driven-development|storytest-driven development (STDD)]] — confirmado por [[wiki/sources/storytest-driven-development-xunitpatterns]], que fecha essa ligação antes só inferida por contraste.

## Test-first só na correção de bug (Ousterhout, cap. 19)

A 19.4 de [[wiki/sources/filosofia-do-design-de-software-cap-19-tendencias-de-software]] rejeita o TDD mas aceita o test-first num caso: correção de bug. Escrever primeiro o teste que falha, corrigir, ver o teste passar. Se o teste vier depois, pode ser que ele nem acione o bug. É test-first sem o "um teste de cada vez" do TDD, como esta página distingue.

## No JavaScript Ninja, semana 33 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-testes-introducao-ao-tdd]], a definição dada para TDD ("escrever primeiros testes antes mesmo de escrever o nosso código") é a de test-first; o refactor, que faz o TDD, só aparece no vídeo seguinte.

## Key Sources

- [[wiki/sources/test-first-development-xunitpatterns]] — **fonte primária dedicada**: define o termo diretamente e acrescenta o dado dos dois níveis de aplicação (unit test / customer test)
- [[wiki/sources/test-driven-development-xunitpatterns]] — citado por contraste no verbete de TDD, sem definição própria
- [[wiki/sources/storytest-driven-development-xunitpatterns]] — confirma que test-first no nível de customer test é operacionalmente a mesma prática nomeada STDD
- [[wiki/sources/filosofia-do-design-de-software-cap-19-tendencias-de-software]] — 19.4: test-first aceito só na correção de bug
- [[wiki/sources/javascript-ninja-testes-introducao-ao-tdd]]: JavaScript Ninja, semana 33, vídeo 01: introdução ao TDD; Mocha, describe e it
