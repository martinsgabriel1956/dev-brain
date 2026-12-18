---
type: concept
title: "Método Estático e Testabilidade"
aliases: ["classe estática", "static helper", "ApiHelper"]
date_created: 2026-10-05
date_updated: 2026-12-17
source_count: 3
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

## Dois argumentos que envelheceram (Yegor, 2014)

[[wiki/sources/sete-virtudes-de-um-bom-objeto-yegor-bugayenko]] acrescenta que estático é impossível de trocar por mock, salvo com PowerMock, e que não é seguro entre threads "por definição". Nenhum dos dois vale hoje como regra:

- **Mock:** o Mockito tem `mockStatic` desde a 3.4.0 `[external]` ([fonte](https://github.com/mockito/mockito/blob/main/mockito-core/src/main/java/org/mockito/Mockito.java)). Continua sendo remendo: a chamada direta segue sem ponto de troca no design, que é a objeção desta página.
- **Threads:** só há corrida com estado mutável compartilhado. Estático que usa apenas parâmetros e variáveis locais é seguro, o que reforça a inferência acima sobre o estático puro.

## Key sources

- [[wiki/sources/tres-tipos-de-acoplamento-que-impedem-teste-unitario-andre-casciotti]]
- [[wiki/sources/traits-e-mixins-nao-sao-oop-yegor-bugayenko]] — crítica a classe utilitária por pureza OOP e legibilidade
- [[wiki/sources/sete-virtudes-de-um-bom-objeto-yegor-bugayenko]] — estático como global; afirmações sobre mock e threads conferidas
