---
type: concept
title: "Single Responsibility Principle (SRP)"
aliases: ["SRP", "single responsibility", "responsabilidade única"]
date_created: 2026-05-01
date_updated: 2026-12-10
source_count: 11
tags: [solid, oop, architecture]
skill: tech-mentor-backend
status: stub
---

## Definição

Uma classe deve ter apenas uma razão para mudar — ou seja, uma única responsabilidade.

## Relação com Proxy

No exemplo do [[proxy-pattern]]: o Controller não deve carregar lógica de cache (sua responsabilidade é orquestrar a requisição HTTP). A classe `ReportGenerator` não deve carregar lógica de cache (sua responsabilidade é gerar relatórios). O proxy assume a responsabilidade de cache isoladamente.

## "Razão para mudar" vs. "faz só uma coisa"

Via [[wiki/sources/design-pattern-facade-renato-augusto]]: SRP é frequentemente mal interpretado como "cada trecho de código deve fazer literalmente uma única ação". A formulação correta é sobre **motivo único de mudança**. Uma [[facade-pattern|Facade]] que orquestra pagamento, notificação e estoque num pedido não fere SRP se o único motivo dela mudar for o *processo de pedido* mudar — mesmo orquestrando múltiplas chamadas, ela opera num nível de abstração diferente das classes que chama, cada uma delas com SRP estrito.

## Posição contrária: nem toda orquestração escapa do SRP

[[wiki/sources/design-pattern-facade-codigo-fonte-tv]] discorda diretamente do parágrafo acima: para essa fonte, um método de [[facade-pattern|Facade]] que coordena avatar, documentos e histórico de acesso "faz muito mais coisa do que deveria estar fazendo" — SRP quebrado, na opinião do autor, mesmo reconhecendo que a orquestração em si não conhece os detalhes de implementação de cada serviço. Ver a comparação completa das duas posições em [[wiki/questions/facade-fere-srp-video-comparison]].

## Analogia da Máquina de Lavar

Via [[wiki/sources/principios-solid-ilustrados]]: numa máquina de lavar, basta uma meia vermelha para manchar todas as roupas claras. Em software acoplado, basta um componente no lugar errado para "manchar" o comportamento de todos os outros — ex.: cadastro e login numa mesma entidade "usuário", onde mudar o fluxo de cadastro quebra o login de quem já está cadastrado. Dica prática para achar o limite de uma responsabilidade: tente nomear a função/componente com tudo que ele faz — se o nome fica bizarro (`registrationAndImagingConfirmationAndAuthentication`), a entidade provavelmente acumulou responsabilidade demais.

## Definição Formal (Fonte Primária)

Via [[wiki/sources/solid-principles-in-pictures-ugonna-thelma]]: "uma classe deve ter uma única responsabilidade" — quando uma classe acumula responsabilidades, o risco de bug aumenta porque uma mudança numa delas pode afetar as outras sem querer.

## Estudo de Caso: de ~10 Responsabilidades a 4 num Componente de Tela

[[wiki/sources/clean-architecture-frontend-vue-diagrama-camadas-login]] dá um exemplo end-to-end de SRP aplicado a um componente de UI (login, Vue.js), não a uma classe de backend. O componente inicial acumula: validação de campo, gravação em cache/local storage, navegação, regra de negócio (autenticação), comunicação com API, tratamento de resposta/erro, renderização de UI e controle de estado — cerca de dez responsabilidades. Extraindo cada uma para sua própria camada (Domínio, Data, Infraestrutura, Validation), sobram só quatro no componente: renderizar UI, controlar estado, navegação e (deliberadamente, por ora) acesso ao local storage. É um exemplo raro na wiki de SRP sendo aplicado camada-a-camada num componente de frontend inteiro, em vez de uma classe isolada.

## Ousterhout: uma coisa, por completo

[[wiki/sources/filosofia-do-design-de-software-cap-09-melhor-juntos-ou-melhor-separados]] (9.7) diz "Cada método deve fazer uma coisa e fazê-la por completo" e recusa o tamanho como critério para dividir, contra *Clean Code* (9.8). Não briga com o SRP como "uma razão para mudar" [skill: tech-mentor-backend, `references/architecture-evolutionary.md`]: o SRP diz onde cortar, Ousterhout diz para não cortar abaixo do ponto em que a peça se entende sozinha. A leitura que Ousterhout ataca é a de "faz só uma ação", a mesma que a seção "Razão para mudar vs. faz só uma coisa" acima já chama de má interpretação. Leitura da wiki. Ver [[wiki/concepts/juntar-ou-separar]].

## Lei de Conway e uma equipe por módulo (aula 11 de Otávio Lemos)

Em [[wiki/sources/arquitetura-limpa-otavio-lemos-aula-11-solid]], o SRP começa como "uma única responsabilidade" e chega à versão de Martin pela [[wiki/concepts/lei-de-conway]]: o sistema segue a estrutura das equipes, então cada módulo deve responder a uma equipe só e ter uma razão para mudar. A primeira frase é a leitura que o próprio Martin rejeita; ver [[wiki/concepts/single-responsibility]].

## Ator, e o exemplo `Employee` (aula 12 de Otávio Lemos)

Em [[wiki/sources/arquitetura-limpa-otavio-lemos-aula-12-single-responsibility-principle]], a definição chega à forma final do cap. 7 de Martin: "um módulo deve ser responsável por um, e somente um, ator". "Fazer só uma coisa" fica para funções. `Employee` com `calculatePay` (CFO), `reportHours` (COO) e `save` (CTO) viola o princípio. O `regularHours` compartilhado quebra os relatórios do RH quando o CFO pede mudança ([[wiki/concepts/duplicacao-acidental]]), e equipes diferentes geram merges no mesmo arquivo. Solução: classes separadas sobre `EmployeeData`, com um [[wiki/concepts/facade-pattern|Facade]] para instanciar e delegar. Isso corrige a frase de abertura da aula 11 e a seção "Definição" desta página, que ainda diz "uma única responsabilidade".

## SRP como primeiro passo do OCP (aula 13)

Em [[wiki/sources/arquitetura-limpa-otavio-lemos-aula-13-open-closed-principle]], o SRP separa o cálculo dos dados financeiros da apresentação (web e impressa) antes de qualquer decisão sobre dependências; o DIP vem depois e o OCP é o resultado.

## Key Sources

- [[wiki/sources/design-pattern-proxy]]
- [[wiki/sources/design-pattern-facade-renato-augusto]]
- [[wiki/sources/principios-solid-ilustrados]]
- [[wiki/sources/solid-principles-in-pictures-ugonna-thelma]]
- [[wiki/sources/design-pattern-facade-codigo-fonte-tv]] — posição contrária: Facade que orquestra múltiplos serviços fere SRP, mesmo sem lógica de negócio própria
- [[wiki/sources/clean-architecture-frontend-vue-diagrama-camadas-login]] — componente de login (Vue.js) reduzido de ~10 para 4 responsabilidades via separação em camadas de Clean Architecture
- [[wiki/sources/filosofia-do-design-de-software-cap-09-melhor-juntos-ou-melhor-separados]] — 9.7: "uma coisa por completo" ao lado do SRP; tamanho não é critério
- [[wiki/sources/arquitetura-limpa-otavio-lemos-aula-1-os-4-sintomas-de-um-sistema-podre]] — aula 1 do curso de Otávio Lemos liga coesão (cada módulo responsável por uma coisa) ao SRP, anunciado para mais adiante no curso
- [[wiki/sources/arquitetura-limpa-otavio-lemos-aula-11-solid]]: aula 11: SRP pela lei de Conway, uma equipe por módulo
- [[wiki/sources/arquitetura-limpa-otavio-lemos-aula-12-single-responsibility-principle]]: aula 12: definição por ator, exemplo Employee, duplicação acidental e merges
- [[wiki/sources/arquitetura-limpa-otavio-lemos-aula-13-open-closed-principle]]: aula 13: SRP como primeiro passo para o OCP
