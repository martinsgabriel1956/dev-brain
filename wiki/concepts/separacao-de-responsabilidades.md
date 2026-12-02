---
type: concept
title: "Separação de Responsabilidades"
aliases: ["separation of concerns", "SoC", "cada parte cuida de uma coisa só"]
date_created: 2026-05-13
date_updated: 2026-12-02
source_count: 3
tags: [separacao-de-responsabilidades, arquitetura, fundamentos, cs-fundamentals]
skill: cs-fundamentals
status: draft
---

# Separação de Responsabilidades

Princípio de design onde cada módulo, função ou componente do sistema cuida de **uma coisa só**. Módulos diferentes não precisam conhecer os detalhes internos uns dos outros.

## Por que importa

- Facilita testar cada parte isoladamente
- Reduz o impacto de mudanças (alterar autenticação não quebra verificação de saldo)
- Torna o sistema mais fácil de entender e manter

## Exemplo concreto

No caixa eletrônico, o módulo de autenticação não precisa saber nada sobre saldo. O módulo de validação do saque não precisa saber nada sobre como a autenticação funciona. Cada um tem uma fronteira clara.

## Relação com outros conceitos

- É o resultado natural de uma boa [[decomposicao-de-problemas]]
- Aparece em escalas diferentes: funções, módulos, serviços, microsserviços
- Base do princípio Single Responsibility (SOLID)

Em [[wiki/sources/nlw-1-diego-fernandes-dia-1-ecoleta-api-rest-typescript-react-native]], a divisão é entre camadas: o back-end fica com regras de negócio e banco, o front-end com interface, CSS e interação.

## No JavaScript Ninja, semana 25, vídeo 01 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-scripts-e-eventos-inline]], o argumento contra `javascript:` no `href` e `onclick` no HTML: "uma boa prática é você criar um arquivo externo, usar o script com o src [...] para que você consiga fazer a separação de responsabilidades". Assim o HTML não depende de JavaScript, e o controle do comportamento fica no código ([[wiki/concepts/eventos-inline-html]]).

## Key sources

- [[wiki/sources/logica-de-programacao-quatro-passos]]
- [[wiki/sources/nlw-1-diego-fernandes-dia-1-ecoleta-api-rest-typescript-react-native]]: back-end x front-end no par API + SPA
- [[wiki/sources/javascript-ninja-scripts-e-eventos-inline]]: JavaScript Ninja, semana 25, vídeo 01: script externo contra eventos inline
