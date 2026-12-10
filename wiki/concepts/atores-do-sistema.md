---
type: concept
title: "Atores do sistema"
aliases: ["ator do sistema", "atores", "actors", "papéis de usuário"]
date_created: 2026-11-24
date_updated: 2026-12-10
source_count: 3
tags: [levantamento-de-requisitos, atores, rbac, modelagem, dashboard, casos-de-uso]
skill: ux-ui-mentor
status: stub
---

# Atores do sistema

Quem opera ou interage com o sistema. Levantar os atores é um dos três produtos do levantamento de requisitos, ao lado dos fluxos e do banco de dados, segundo [[wiki/entities/nasser|Násser]] ([[wiki/sources/frontpush-dashboards-principios-parte-2]]).

- **Pergunta-base:** "quem é que vai operar o sistema?" Funcionário, gerente; "acima do gerente tem alguém? Tem a parte do administrador? Ou então os CEOs, que eles têm outro acesso personalizado?"
- **Em hierarquia:** organizar os atores por nível de acesso já dá "os rabiscos iniciais do sistema para poder definir fluxos".
- **Todos são usuários:** "obrigatoriamente, em todo sistema eu tenho um usuário", e o usuário precisa de um atributo de perfil para o "acesso hierárquico". O comprador também é ator, mesmo "fora dos atores do sistema no quesito administrativo".

## Ressalvas

- Na modelagem de casos de uso (UML), ator é um **papel**, não uma pessoa, e pode ser um sistema externo (gateway de pagamento, emissor de nota fiscal) (alta).
- A hierarquia de atores vira [[wiki/concepts/rbac]]. `[skill: ux-ui-mentor]` A referência `ux-enterprise-b2b.md`: papel = conjunto de permissões, menor privilégio por padrão, permissões aditivas; na UI, esconder o que o usuário nunca poderá fazer ou desabilitar com explicação, e tela 403 com "solicitar acesso".

Relacionado: [[wiki/concepts/requisitos-funcionais-e-nao-funcionais]], [[wiki/concepts/crud]], [[wiki/concepts/autenticacao-e-autorizacao]].

## Os atores do DashClass

Na [[wiki/sources/frontpush-dashboards-levantamento-de-requisitos-dashclass|aula 06 do módulo de dashboards]]: aluno (assiste, interage, dá feedback, compra), funcionário e administrador (acesso "mais administrativo", "restrito a determinadas telas"). Dois fluxos: aluno e administrativo. "Cada ator que tem no sistema aumenta drasticamente a quantidade de telas." O instrutor aparece como atributo de curso, não como ator.

## Ator no SRP (Martin)

Em [[wiki/sources/arquitetura-limpa-otavio-lemos-aula-12-single-responsibility-principle]], "ator" é um grupo de usuários ou stakeholders com o mesmo interesse no sistema e a mesma fonte de pedidos de mudança (CFO, COO, CTO). É o critério do [[wiki/concepts/single-responsibility-principle|SRP]]: um módulo responde a um ator só. É o mesmo sentido de ator de casos de uso, aplicado ao desenho de módulos.

## Key Sources

- [[wiki/sources/frontpush-dashboards-principios-parte-2]]: atores em hierarquia; todos são usuários
- [[wiki/sources/frontpush-dashboards-levantamento-de-requisitos-dashclass]]: FrontPUSH, dashboards aula 06: aluno, funcionário, administrador
- [[wiki/sources/arquitetura-limpa-otavio-lemos-aula-12-single-responsibility-principle]]: aula 12: ator como critério do SRP
