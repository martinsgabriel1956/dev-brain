---
type: concept
title: "ADR — Architecture Decision Record"
aliases: ["ADR", "Architecture Decision Record"]
date_created: 2026-05-17
date_updated: 2026-12-01
source_count: 5
tags: [adr, documentação, arquitetura, decisão]
skill: tech-mentor-system-design
status: stub
---

# ADR — Architecture Decision Record

Registro histórico de uma decisão arquitetural já tomada, com contexto, alternativas consideradas e motivo da escolha. Serve para rastreabilidade — futuros membros do time entendem *por que* o sistema é como é.

Diferente do [[rfc-request-for-comments]] (decisão em aberto) e do [[wiki/concepts/trd-technical-requirements-document]] (especificação para implementar).

Formato clássico: título · status · contexto · decisão · consequências.

## Alternativas consideradas e o "projete duas vezes" (2026-12-01)

A seção "Alternativas consideradas" do ADR é o [[wiki/concepts/projetar-duas-vezes]] de Ousterhout aplicado a decisões de sistema ([[wiki/sources/filosofia-do-design-de-software-cap-11-projete-duas-vezes]]). A skill trata como antipadrão o ADR escrito depois da decisão "sem alternativas reais consideradas" e manda sempre incluir alternativas [skill: tech-mentor-backend, `references/architecture/c4-adr.md`]. O livro pede alternativas "radicalmente diferentes" e uma segunda mesmo quando só uma parece razoável; leitura da wiki.

## Key Sources

- [[wiki/sources/trd-technical-requirements-document]]
- [[wiki/sources/por-que-code-bases-degradam-estrategias-code-rot]] — ADRs (e comentários explicando decisões não usuais) como forma de externalizar o *porquê* das decisões e reduzir a dependência do [[wiki/concepts/bus-factor|Dev Gandalf]]
- [[wiki/sources/tres-mentiras-que-te-reprovam-em-entrevistas-de-arquitetura-de-sistemas]] — "justificar cada escolha" como o que a entrevista de arquitetura de fato avalia; mesma lógica do ADR aplicada ao vivo
- [[wiki/sources/openrouter-como-profissional-provedores-quantizacao-retencao-fallback-ronald-hulk]] — escolha de modelo+provedor documentada em ADR/PR com tabela antes de implementar
- [[wiki/sources/filosofia-do-design-de-software-cap-11-projete-duas-vezes]] — comparar alternativas antes de escolher; equivalente à seção de alternativas do ADR
