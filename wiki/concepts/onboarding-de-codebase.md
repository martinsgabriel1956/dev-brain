---
type: concept
title: "Onboarding de Codebase"
aliases: ["aprender nova codebase", "entrar em projeto existente", "ramp-up técnico"]
date_created: 2026-06-20
date_updated: 2026-12-09
source_count: 4
tags: [onboarding, aprendizado, codebase, carreira]
skill: tech-mentor-leadership
status: stable
---

# Onboarding de Codebase

Processo estruturado de absorção de uma codebase existente — seja como novo dev no time, desenvolvedor mudando de equipe ou contribuidor open source. Distinto de [[wiki/concepts/onboarding]] de empresa: o foco é exclusivamente no código, na arquitetura e no domínio do produto.

## Método iterativo (10 etapas)

1. **Leia a documentação** como primer cognitivo — não para entender tudo, mas para ter uma primeira impressão que acelera os "aha moments" depois
2. **Use o software como usuário final** — contexto de uso torna o código mais legível
3. **Explore com intenção** ([[wiki/concepts/exploracao-com-intencao]]) — siga o fio de uma feature real, não browse aleatoriamente
4. **Complete tarefas que toquem o core** ([[wiki/concepts/good-first-issue]]) — contribuição real enquanto aprende
5. **Escreva testes** ([[wiki/concepts/testes-como-aprendizado]]) — forçar compreensão do comportamento esperado
6. **Pair programming** ([[wiki/concepts/pair-programming]]) — observe antes de participar
7. **Anote e ensine** ([[wiki/concepts/aprender-ensinando]]) — expõe gaps de compreensão
8. **Entenda o domínio** ([[wiki/concepts/entendimento-de-dominio]]) — conecta decisões técnicas ao negócio
9. **Repita o ciclo** ([[wiki/concepts/ciclo-de-revisita]]) — cada volta traz mais profundidade
10. **Contribua com a documentação** — facilita o próximo dev no mesmo caminho

## Por que múltiplas impressões

Cada exposição ao mesmo conceito no código aprofunda a compreensão. Ver a documentação, usar o app, ler o código e escrever testes sobre o mesmo fluxo é [[wiki/concepts/aprendizado-por-impressoes]] em ação — não redundância, mas consolidação.

## Estado-alvo

Quando você usa o app e consegue visualizar mentalmente qual código está rodando por baixo, o onboarding está completo no nível prático. O entendimento arquitetural mais profundo continua se acumulando por meses.

## Em Roma, faça como os romanos (Ousterhout, cap. 17)

A 17.2 de [[wiki/sources/filosofia-do-design-de-software-cap-17-consistencia]] vê o problema do lado do projeto: novatos não conhecem as regras, violam convenções e criam outras conflitantes. As respostas: um documento de convenções que o novato lê ao entrar, um verificador automático que o treina, e a regra "Em Roma, faça como os romanos": olhar como o arquivo está estruturado antes de escrever e procurar no projeto uma decisão semelhante antes de tomar uma nova ([[wiki/concepts/consistencia-no-design-de-software]]).

## Onboarding de feature na Uber

Com gateways e extensões, menos pontos de contato por integração; a Uber relata queda de 25-50% no tempo de onboarding de feature nova ([[wiki/sources/introduzindo-doma-microsservicos-orientados-a-dominio-uber]]). Número sem método divulgado.

## Key sources

- [[wiki/sources/como-aprender-novas-codebases]]
- [[wiki/sources/filosofia-do-design-de-software-cap-17-consistencia]] — 17.2: novatos e convenções; "Em Roma, faça como os romanos"
- [[wiki/sources/desconstruindo-o-monolito-shopify]] — monolito acoplado obrigava o novato do time de frete a entender pedidos e pagamentos antes da primeira feature; fronteiras por domínio reduzem o contexto necessário
- [[wiki/sources/introduzindo-doma-microsservicos-orientados-a-dominio-uber]] — onboarding de feature 25-50% menor com DOMA
