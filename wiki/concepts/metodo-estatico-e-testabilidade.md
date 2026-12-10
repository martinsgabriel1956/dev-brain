---
type: concept
title: "Método Estático e Testabilidade"
aliases: ["classe estática", "static helper", "ApiHelper"]
date_created: 2026-10-05
date_updated: 2026-12-10
source_count: 2
tags: [static, testabilidade, acoplamento, helper, camada-cross]
skill: tech-mentor-testing
status: draft
---

# Método Estático e Testabilidade

Refatorar o método herdado para um `ApiHelper` estático **só move o acoplamento**: o consumidor chama `ApiHelper.ChamarApi` diretamente e não há ponto para substituir a chamada nem criar mock — o teste sai para a rede de novo ([[wiki/sources/tres-tipos-de-acoplamento-que-impedem-teste-unitario-andre-casciotti]]).

Pontos do autor:

- O estático "vale para a aplicação toda" e vive enquanto a aplicação estiver no ar; uma variável estática funciona como cache global (apagar afeta todos). Questões de threads existem.
- Nome genérico (*Helper*) é sinal de falta de limite de responsabilidade.
- **Não é proibido:** camadas *cross* e classes estáticas são válidas; o que não se pode é furar limites ou ligar o contexto de negócio à tecnologia.
- Cura: classe instanciável + interface, injetada no construtor.

**[inferência]** Estático puro (sem I/O nem estado compartilhado) não atrapalha o teste; o dano vem do estático que embute infraestrutura ou estado. Relaciona-se a [[wiki/concepts/singleton-pattern]] (estado global) e a [[wiki/concepts/acoplamento-que-impede-teste-unitario]].

## Outra objeção: OOP e legibilidade (Yegor Bugayenko)

[[wiki/sources/traits-e-mixins-nao-sao-oop-yegor-bugayenko]] critica o procedimento estático por não ser OOP, sem falar de testes. Ele compara a [[wiki/concepts/classe-utilitaria]] explícita (`TextUtils.caps(@title)`) com o mesmo método vindo de um [[wiki/concepts/mixin-oop|mixin]] (`caps(@title)`) e prefere a primeira por legibilidade: o prefixo diz de onde o método vem. Trocar o helper estático por um mixin, portanto, não resolve nem a objeção de testabilidade daqui nem a dele.

## Key sources

- [[wiki/sources/tres-tipos-de-acoplamento-que-impedem-teste-unitario-andre-casciotti]]
- [[wiki/sources/traits-e-mixins-nao-sao-oop-yegor-bugayenko]] — crítica a classe utilitária por pureza OOP e legibilidade
