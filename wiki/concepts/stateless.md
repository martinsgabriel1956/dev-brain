---
type: concept
title: "Stateless"
aliases: ["servidor stateless", "sem estado", "stateless server", "stateless architecture"]
date_created: 2026-06-26
date_updated: 2026-12-18
source_count: 10
tags: [system-design, stateless, escalabilidade, load-balancer, sessao]
skill: tech-mentor-system-design
status: draft
---

# Stateless

Um servidor **stateless** não guarda nenhuma informação do usuário em memória local. Cada requisição chega com tudo que o servidor precisa para processá-la — sem depender de contexto armazenado localmente.

## Stateful vs Stateless

| | Stateful | Stateless |
|---|---|---|
| **Sessão** | Guardada em memória do servidor | Guardada em Redis/cache externo |
| **Arquivos** | Disco local | S3 / object storage |
| **Dados** | Em memória | Banco de dados |
| **Load Balancer** | Precisa de sticky sessions | Distribui livremente para qualquer servidor |
| **Tolerância a falhas** | Servidor cai → sessões perdidas | Servidor cai → outro assume sem perda |
| **Escalabilidade** | Difícil — precisa sincronizar estado | Simples — sobe quantas instâncias quiser |

## Por que stateless é pré-requisito da escalabilidade horizontal

Se o servidor guarda sessão em memória, o [[wiki/concepts/load-balancer]] precisa mandar o mesmo usuário sempre para o mesmo servidor ([[sticky-session]]). Isso:

- Cria desequilíbrio de carga (um servidor sobrecarregado, outros ociosos)
- Perde as sessões se o servidor cair
- Impede que novas instâncias assumas a carga de servidores caídos

Com servidores stateless, qualquer instância atende qualquer requisição — o Load Balancer distribui livremente.

## Como tornar um servidor stateless

```
Sessão de usuário    → Redis (TTL configurado)
Upload de arquivo    → S3 / objeto storage
Estado de jobs       → Banco de dados ou fila
Cache local          → Redis / Memcached compartilhado
```

## A regra de ouro

> "Se você quer escalar horizontalmente, seu servidor **precisa** ser stateless."

Fazer a aplicação stateless desde o início é muito mais fácil do que migrar depois — o estado local tende a proliferar.

## Access Token Stateless vs. Refresh Token Stateful

O mesmo trade-off aparece na dupla access token / refresh token: manter o access token stateless evita validação central a cada requisição (essencial em alto volume — 1000 req/s significaria 1000 validações no banco por segundo se fosse stateful), enquanto o refresh token compensa isso sendo stateful (verificável e revogável no authorization server), pois é usado com frequência muito menor. Ver [[wiki/concepts/refresh-token-rotation]].

## Relação com outros conceitos

- [[escalabilidade-horizontal]] — stateless é o pré-requisito arquitetural
- [[wiki/concepts/load-balancer]] — distribui livremente quando os servidores são stateless
- [[sticky-session]] — solução paliativa que adia o problema de estado; antônimo da solução correta
- [[redis]] — destino natural para sessões e dados temporários
- [[wiki/concepts/jwt]] — access token stateless vs. refresh token stateful como aplicação do mesmo trade-off em autenticação

## Auth Stateful por Escolha

O [[wiki/entities/better-auth|Better Auth]] usa sessão stateful por padrão e oferece JWT como opção. O autor cita CSRF como custo. O ganho, que ele não cita, é a revogação imediata. Ver [[wiki/sources/better-auth-no-front-end-com-react-diego-fernandes]].

## Stateless Como Requisito do Serverless

No FaaS, o contêiner é stateless e efêmero, e a página da Red Hat diz que serverless serve melhor a apps assíncronos e stateless que iniciam na hora ([[wiki/sources/o-que-e-serverless-red-hat]]). Estado precisa ir para banco, cache ou storage externo, pelo mesmo motivo do load balancer e do auto scaling registrado aqui.

## Key sources

- [[wiki/sources/escalabilidade-vertical-horizontal-system-design]]
- [[wiki/sources/10-conceitos-fundamentais-backend]] — mesmo argumento com exemplo de sessão e job em andamento: "uma sessão que existia na máquina A não vai existir na máquina B"
- [[wiki/sources/escalar-para-um-milhao-de-usuarios]] — se o login fica num servidor e o próximo request cai em outro, o usuário aparece deslogado; sessões e preferências vão para um NoSQL externo, que não pode viver dentro de nenhum servidor web
- [[wiki/sources/refresh-token-pattern-access-token-de-curta-duracao]] — access token stateless vs. refresh token stateful como o mesmo trade-off aplicado à autenticação

## Key sources (adição 2026-10-06)

- [[wiki/sources/estado-global-stateless-side-effects-reprodutibilidade-galego]] — estado global no servidor (cache in-process, variável de módulo, config mutável) torna o servidor stateful sem querer: uma requisição contamina a outra e a ordem das chamadas muda o resultado. Ver [[wiki/concepts/estado-global-em-servidor]].

## Key sources (adição 2026-10-06)

- [[wiki/sources/introducao-arquitetura-de-software-conceitos-decisoes-kiper-academy]] — analogia do crachá: token apresentado a cada requisição; stateless permite 100 instâncias e substituição sem perda; stateful faz sentido em multiplayer em tempo real.
- [[wiki/sources/load-balancer-como-funciona-algoritmos-health-check-nginx-haproxy]] — sessão em memória do servidor quebra ao escalar atrás de um LB (segunda requisição cai em outro servidor e perde o dado da primeira)

## Arquivos Também São Estado

Upload salvo no disco local torna o servidor stateful: o load balancer manda o download para outra instância e o arquivo não está lá. Solução: [[wiki/concepts/object-storage]] + [[wiki/concepts/presigned-url]]. Ver [[wiki/sources/upload-download-arquivos-gigantes-presigned-url-multipart-tier-s]].

## Key sources (adição 2026-10-30)

- [[wiki/sources/upload-download-arquivos-gigantes-presigned-url-multipart-tier-s]] — upload no disco local quebra com load balancer e auto scaling
- [[wiki/sources/better-auth-no-front-end-com-react-diego-fernandes]]: Better Auth: sessão stateful por padrão
- [[wiki/sources/o-que-e-serverless-red-hat]] — contêiner de FaaS stateless e efêmero; serverless pede app stateless
