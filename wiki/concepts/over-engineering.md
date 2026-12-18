---
type: concept
title: "Over-Engineering"
aliases: ["overengineering", "verde neném", "engenharia excessiva", "gold plating"]
date_created: 2026-06-09
date_updated: 2026-12-17
source_count: 23
tags: [design, qualidade, anti-pattern, aprendizado, design-patterns, dora, under-engineering]
skill: tech-mentor-leadership
status: stable
---

## Definição

Aplicar soluções mais complexas do que o problema exige — frequentemente por falta de entendimento do domínio, por querer usar um conceito recém-aprendido, ou por antecipar requisitos que nunca chegarão.

No contexto de aprendizado, a forma mais comum é a de alguém que acabou de aprender design patterns e tenta aplicar todos eles em tudo, tornando o código mais difícil, não melhor.

---

## O maior problema da indústria não é over-engineering — é under-engineering

Antes de tratar dos cuidados contra over-engineering, vale registrar a proporção: segundo observação de David Farley e consenso informal coletado entre desenvolvedores, o problema mais comum na indústria de software é o oposto — falta de engenharia, não excesso. Over-engineering é real e merece atenção, mas não é a causa mais frequente de sistemas ruins. Ver [[wiki/sources/como-evitar-over-engineering-david-farley]].

Essa mesma tese aparece de forma independente em [[wiki/sources/underengineering-overengineering-mario-souto]] (Mário Souto), que descreve a versão detalhada do problema oposto em [[wiki/concepts/under-engineering]] — com sintomas concretos (acoplamento, hardcode, ausência de CI) e antídotos práticos que não exigem nenhuma técnica de over-engineering para serem resolvidos.

## Heurística Concreta: Load Balancer Antes da Hora

Exemplo didático dado em [[wiki/sources/system-design-load-balancer-nivel-macaco]]: introduzir um [[wiki/concepts/load-balancer]] e múltiplos servidores quando o sistema ainda tem baixa complexidade, poucos usuários e latência já baixa é over-engineering — o servidor único resolve CRUDs pequenos sem ganho real. O sinal correto para introduzir o load balancer é a saturação observável do servidor único sob carga real (latência subindo, taxa de falha subindo), não uma meta arbitrária de "arquitetura escalável desde o dia 1".

## Por Que Acontece

### Em iniciantes
- Querer aplicar tudo que aprendeu de uma vez
- Ainda não ter julgamento para saber quando um pattern cabe
- Confundir complexidade com qualidade

### Em devs experientes

**Perfeccionismo por falta de objetivo ou conhecimento** — construir uma "torre de marfim" sem fim, geralmente por não ter claro qual valor de negócio está sendo entregue, ou por aplicar princípios (Clean Code, Clean Architecture) sem entender por que — o "gamer" que tem noções vagas dos princípios e se perde no processo em vez de entregar.

**Falta de confiança — resolver requisitos não-funcionais antes de qualquer valor** — antecipar escala, performance e resiliência antes de ter algo rodando: já entrar com Kubernetes, microsserviços e arquitetura "à prova de tudo" de cara. O antídoto documentado por David Farley é o [[walking-skeleton]]: implementar uma fatia mínima da arquitetura fim-a-fim, colocar em produção cedo, isolar as peças provisórias atrás de abstrações trocáveis, e só otimizar quando a necessidade for comprovada (caso do LMAX).

- Antecipar requisitos hipotéticos ("vamos precisar disso no futuro")
- Otimizar prematuramente para flexibilidade que nunca será necessária

---

## Velocidade e qualidade não competem (refutação do "triângulo de ferro")

O "triângulo de ferro" — a ideia de que entre rápido, barato e bom você só pode escolher dois — é tratado como mito para software. Dados do [[dora-metrics|DORA]] (publicados em *Accelerate*) mostram que equipes que entregam mais rápido, em incrementos pequenos e frequentes, também entregam com **mais** qualidade, não menos. Isso reformula o motivo de se evitar over-engineering: não é só "para entregar mais rápido", é porque a mesma disciplina que evita over-engineering (fatias pequenas, feedback cedo, abstrações só quando necessárias) é a que a pesquisa DORA associa a menor change failure rate e menor MTTR.

Medo de quebrar em produção tende a gerar o efeito oposto ao pretendido: portões de deploy excessivos (muitas aprovações, PRs grandes por serem "a única chance" de revisão) atrasam o feedback e, paradoxalmente, aumentam o risco por deploy em vez de reduzi-lo.

---

## Sintomas

- Abstração onde não há variação real
- Padrões GoF aplicados a problemas simples
- Interfaces com uma única implementação criadas "por precaução"
- Hierarquias de herança profundas para algo que poderia ser um enum
- Mais infraestrutura do que lógica de negócio

---

## Causa Raiz no Aprendizado

Over-engineering em quem está aprendendo é quase sempre sintoma de **pular etapas na progressão**. Quem aprende design patterns sem antes dominar [[modelagem-orientada-a-objetos]] não tem julgamento para saber quando um pattern resolve um problema real — então aplica em tudo.

A progressão que evita isso:
1. Dominar [[logica-de-programacao]] e algoritmos
2. Dominar [[modelagem-orientada-a-objetos]]
3. Só então estudar [[design-patterns]] e arquitetura

---

## Como Escape Malsucedido da Paralisia por Análise

[[wiki/sources/7-habitos-programador-altamente-eficaz]] amarra o over-engineering a um estágio específico de progressão de carreira, complementando a "causa raiz no aprendizado" já registrada acima: o pleno, ao ganhar uma altura de abstração maior, passa a enxergar mais variáveis do problema e tenta controlar todas — cai em [[wiki/concepts/paralisia-por-analise]]. Quem consegue sair da paralisia sem resolver a causa (julgamento de escopo ainda imaturo) tende a cair "na margem" do over-engineering: em vez de travar, produz uma solução desnecessariamente complexa só para ter "feito alguma coisa". A fonte nomeia o sênior como quem escapa dos dois extremos, produzindo um plano técnico *suficiente* — nem a paralisia do pleno, nem o excesso do over-engineering.

## "Escalável Para Quê?" — Complexidade Confundida com Maturidade

[[wiki/sources/arquitetura-frontend-dash-fornecedores-vs-microfrontends-super-roupas]] traz um caso de over-engineering em nível arquitetural que não é sobre um pattern isolado, mas sobre a escolha do desenho inteiro: diante de 4 sistemas de fornecedores heterogêneos, a solução "vendida" (unificar tudo via [[wiki/concepts/microfrontends-parciais|microfrontends parciais]] com container/shell e comunicação por eventos) resolve fragmentação de experiência — um problema que ninguém tinha reportado — em vez da causa raiz real (falta de visibilidade de status/atraso entre fornecedores), que uma solução muito mais enxuta (dashboard read-only + [[wiki/concepts/bff-pattern|BFF]] agregador) resolveria em uma fração do tempo. A fonte generaliza isso como pergunta de reflexão: "escalável" é relativo — escalável para produto, para usuário ou para times? — e a arquitetura deveria ser julgada por resolver o problema na causa raiz com o menor atrito, não por parecer madura ou "à prova de futuro". Ver [[wiki/concepts/causa-raiz]] e [[wiki/concepts/senior-vs-staff-visao-arquitetural]].

## Over-Engineering em Large Scale vs. Over-Thinking em Arquitetura Complexa

[[wiki/sources/large-scale-vs-complex-architecture]] propõe uma distinção terminológica simétrica: **over-engineering** aparece mais tipicamente em contextos de [[wiki/concepts/large-scale-architecture|large scale]] — "eu preciso de tanto, tanto, tanto" leva a empilhar ferramental e tecnologia (múltiplos storage engines, camadas de cache, control planes) além do que a escala real exige. Já o **over-thinking** — excesso de pensamento que não simplifica regras de negócio — é o anti-pattern espelho, mais associado à [[wiki/concepts/arquitetura-complexa|arquitetura complexa]] de ambientes enterprise legados. A fonte não deriva essa distinção de literatura formal, mas ela é consistente com a causa raiz já documentada aqui (falta de julgamento de escopo, medo de não ter preparado o suficiente).

## Recusa explícita como estratégia: Find My SaaS

Em [[wiki/sources/15-dias-depois-lancar-sas-numeros-ataques-vulnerabilidades]], o autor lista a recusa deliberada de Kubernetes, arquitetura de microsserviço, multicloud e arquitetura event-driven para um marketplace de SaaS que aguentou 230 mil+ requisições numa VPS única de 1 vCPU/4GB — um caso de MVP levando a recusa de over-engineering até a camada de infraestrutura, não só de código. Reforça o mesmo padrão já registrado em [[wiki/sources/vale-a-pena-estudar-microsservicos-mesmo-sem-usar]]: adotar arquitetura pesada "para parecer em dia com o mercado" antes de qualquer necessidade real comprovada. Ver [[wiki/concepts/mvp]].

## Clean Architecture: Trade-Off de Tempo de Vida do Projeto, Não Regra Fixa

[[wiki/sources/arquitetura-limpa-por-que-e-tao-popular]] enquadra [[wiki/concepts/clean-architecture]] como um caso concreto onde a linha entre engenharia adequada e over-engineering depende do tempo de vida esperado do projeto: o boilerplate e as abstrações extras (interface + adapter para algo que poderia ser 4-5 linhas) só se pagam se o projeto durar tempo suficiente (a fonte usa "meses" como possivelmente insuficiente e "anos" como cenário onde compensa) — e só se a regra de negócio efetivamente não vazar para outras camadas. Reforça que over-engineering não é uma propriedade fixa de uma técnica, mas do descompasso entre o investimento e o horizonte real do projeto.

## Relação com Otimização Prematura

[[otimizacao-prematura]] é o análogo de over-engineering no nível de performance: aplicar esforço excessivo onde não há necessidade comprovada. Ambos são sintomas de afoiteza.

---

## Conexões

- [[otimizacao-prematura]] — análogo em performance
- [[anti-pattern]] — over-engineering é um anti-pattern clássico
- [[design-patterns]] — fonte mais comum de over-engineering em quem está aprendendo
- [[modelagem-orientada-a-objetos]] — o pré-requisito que, quando pulado, leva ao over-engineering
- [[fundacao-tecnica]] — base necessária para o julgamento de quando não sobre-engenheirar
- [[walking-skeleton]] — técnica concreta para evitar over-engineering por falta de confiança
- [[dora-metrics]] — evidência empírica de que a disciplina que evita over-engineering também melhora velocidade de entrega
- [[kiss]] — princípio irmão, mesma disciplina de suprimir complexidade desnecessária
- [[wiki/concepts/under-engineering]] — extremo oposto; ambos derivados do mesmo card de sintomas em [[wiki/sources/underengineering-overengineering-mario-souto]]
- [[wiki/concepts/paralisia-por-analise]] — over-engineering como escape malsucedido da paralisia por análise, na leitura de estágios júnior/pleno/sênior
- [[wiki/concepts/large-scale-architecture]] — contexto onde over-engineering aparece com mais frequência, segundo distinção proposta em [[wiki/sources/large-scale-vs-complex-architecture]]
- [[wiki/concepts/arquitetura-complexa]] — contexto associado ao anti-pattern espelho, over-thinking

---

## Código Fonte TV — cinco tipos de armazenamento

Caso de dados: colocar cinco tecnologias de armazenamento numa loja pequena; ver [[wiki/concepts/comecar-simples-adicionar-peca-quando-doer]].

## Como se blindar: cinco defesas

[[wiki/sources/como-evitar-overengineering-kiss-yagni-decisoes-embasadas-abordagem-evolutiva]] organiza a prevenção em cinco defesas: [[wiki/concepts/kiss]]; [[wiki/concepts/yagni]] com levantamento de requisitos; razão em vez de empolgação ([[wiki/concepts/empresa-como-laboratorio-de-testes]]); números de testes e PoCs ([[wiki/concepts/decisao-tecnica-embasada-em-metricas]]); e [[wiki/concepts/abordagem-evolutiva]]. Os argumentos vêm de experiência declarada, sem caso nomeado.

**Nota sobre "verde neném":** o termo vem só do raw de [[wiki/sources/aprender-antes-de-aplicar-fundamentos-e-otimizacao-prematura]] e foi removido das páginas da wiki em 2026-11-03. Inferência minha, não confirmada: é erro de legenda automática para "over engineering", já que a transcrição desta fonte produziu formas parecidas ("o verde nire", "ver engineer", "vem dinheiro"). Fica só como alias, para quem buscar a grafia do raw.

## Métricas Acordadas Como Critério (Papinho Tech)

[[wiki/entities/valdemar-neto]]: só dá para dizer que algo é over engineering contra métricas acordadas pelo time (performance de um endpoint nomeado, complexidade, por exemplo "no máximo cinco services chamando"). Dentro delas, não é. O antiexemplo clássico é a startup de 2 a 3 devs com microsserviços, 70–80% do tempo em infraestrutura e sem logs, "mas um dia vamos ter 1 milhão de usuários". Ele também nomeia o oposto, under engineering, e trata o ex-Google que cria 30 microsserviços em um mês como sênior que não sabe fazer trade-off ([[wiki/sources/papinho-tech-valdemar-neto-senior-mais-tech-lead]]).

## "Todo método público vem de uma interface"

A segunda virtude de [[wiki/sources/sete-virtudes-de-um-bom-objeto-yegor-bugayenko]] gera em massa o terceiro sintoma da lista acima: interface com uma única implementação. Um dos motivos dados, permitir mock, não exige isso: o Mockito faz mock de classe concreta, e desde a 5.0.0 também de classe final por padrão `[external]` ([fonte](https://github.com/mockito/mockito/blob/main/mockito-core/src/main/java/org/mockito/Mockito.java)). O outro, decorar, é real, mas a interface pode ser extraída quando o primeiro decorador aparecer ([[wiki/concepts/extract-interface]]).

## Key Sources
- [[wiki/sources/o-que-faz-um-engenheiro-de-ia-ser-bom-ronald-hulk]] — complexidade adicionada para satisfazer o ego/currículo vs. resolver o problema de negócio ([[wiki/concepts/competencias-do-engenheiro-de-ia]])


- [[wiki/sources/cinco-tipos-de-armazenamento-de-dados-qual-usar-codigo-fonte-tv]] — mapa de armazenamento é possibilidade, não lista obrigatória
- [[wiki/sources/listen-notes-one-person-startup]] — Resumo em PT-BR da trilogia de artigos de Wenbin Fang sobre como ele construiu e opera o [Listen Notes](https://www.listennotes.com/) sozinho. Cobre infraestrutura (20 servidores AWS), modelo de...
- [[wiki/sources/arquitetura-de-sacrificio]] — priorizar flexibilidade sobre performance/escala no início ("performance é uma feature" é trade-off, não regra) é o antídoto direto à otimização prematura
- [[wiki/sources/aprender-antes-de-aplicar-fundamentos-e-otimizacao-prematura]]
- [[wiki/sources/como-evitar-over-engineering-david-farley]]
- [[wiki/sources/kiss-yagni-entrega-rapida-qualidade]] — KISS e YAGNI apresentados como os dois princípios que atacam diretamente o dilema velocidade vs. qualidade, o mesmo dilema que over-engineering resolve mal
- [[wiki/sources/underengineering-overengineering-mario-souto]] — segunda fonte, independente de David Farley, chegando à mesma conclusão de que under-engineering é o problema mais comum; origem da página [[wiki/concepts/under-engineering]]
- [[wiki/sources/vale-a-pena-estudar-microsservicos-mesmo-sem-usar]] — descreve o "efeito manada" histórico de microsserviços (startups adotando o estilo desde o início sem necessidade real, só para parecer em dia com o mercado) como caso concreto de over-engineering em nível arquitetural, hoje corrigido por decisões mais "com pé no chão"
- [[wiki/sources/verdades-duras-programador-20-anos-pedro-nauck]] — terceira fonte independente reforçando a refutação do "triângulo de ferro": entregar algo funcional e imperfeito vale mais que algo inacabado e "perfeito", e overthinking sobre escalabilidade sem usuários é citado como erro pessoal do próprio autor mesmo após 20+ anos de carreira
- [[wiki/sources/system-design-simulador-hotel-booking-replit]] — dois exemplos concretos no mesmo material: (1) Kafka citado como possível over-engineering para um sistema de reserva de hotel, usado mesmo assim como exercício didático com ressalva explícita; (2) o próprio autor admite ter incluído um "simulador de caos" no MVP de um produto novo antes de validar a funcionalidade central (o simulador), classificando isso como erro de escopo em retrospecto
- [[wiki/sources/7-habitos-programador-altamente-eficaz]] — amarra over-engineering a um estágio de carreira (pleno escapando da paralisia por análise sem julgamento maduro de escopo), complementar à causa raiz de aprendizado já registrada
- [[wiki/sources/15-dias-depois-lancar-sas-numeros-ataques-vulnerabilidades]] — recusa deliberada de Kubernetes/microsserviços/event-driven num SaaS real, rodando numa VPS de 1 vCPU/4GB sob carga e ataque
- [[wiki/sources/arquitetura-frontend-dash-fornecedores-vs-microfrontends-super-roupas]] — estudo de caso de over-engineering arquitetural completo (microfrontends parciais para unificar 4 sistemas de fornecedores) resolvendo o sintoma errado, contrastado com a solução enxuta (dashboard read-only + BFF) que resolve a causa raiz
- [[wiki/sources/large-scale-vs-complex-architecture]] — distinção terminológica entre over-engineering (excesso de ferramental, comum em large scale) e over-thinking (excesso de pensamento sobre regras, comum em arquitetura complexa)
- [[wiki/sources/arquitetura-limpa-por-que-e-tao-popular]] — Clean Architecture como exemplo de trade-off dependente do tempo de vida do projeto: boilerplate só se paga em projetos de longa duração onde a regra de negócio não vaza para outras camadas
- [[wiki/sources/system-design-load-balancer-nivel-macaco]] — heurística concreta e demonstrada em simulador: introduzir load balancer/múltiplos servidores sem carga real que os justifique é over-engineering; o gatilho correto é saturação observável, não uma meta de escala antecipada

- [[wiki/sources/decisoes-de-arquitetura-tradeoffs-e-contexto-bernardo-lobato]] — migrar para microsserviços sem diagnosticar o gargalo adiciona complexidade sem ganho ("de brinde"); decisão válida só após entender o problema ([[wiki/concepts/diagnostico-antes-de-reestruturar]]).
- [[wiki/sources/arquitetura-orientada-a-eventos-luiz-gago-faria-otavio-santana-eduardo-macris]] — EDA, DDD e microsserviços 'de fachada' como over-engineering sem benefício ([[wiki/concepts/eda-de-fachada]]); startup parada 3 meses
- [[wiki/sources/como-evitar-overengineering-kiss-yagni-decisoes-embasadas-abordagem-evolutiva]] — cinco defesas práticas contra o excesso; começar simples não é o erro, manter mal é
- [[wiki/sources/sete-virtudes-de-um-bom-objeto-yegor-bugayenko]] — interface obrigatória para todo método público

## Key sources (adição 2026-10-09)

- [[wiki/sources/cqrs-quando-faz-sentido-cqs-bernardo-lobato]] — CQRS em CRUD simples/baixo volume é complexidade sem benefício: "complexidade do sistema por si só não justifica"; critério: o problema concreto compensa o custo? Ver [[wiki/concepts/assimetria-leitura-escrita]]
- [[wiki/sources/papinho-tech-valdemar-neto-senior-mais-tech-lead]]: over engineering só contra métricas acordadas; startup com microsserviços e sem log
