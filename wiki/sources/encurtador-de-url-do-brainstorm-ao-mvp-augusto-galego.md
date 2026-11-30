---
type: source
title: "Fazendo um encurtador de URL: do brainstorm ao MVP (Augusto Galego)"
aliases: ["encurtador de url augusto galego", "url shortener mvp express mongo", "hashmap persistido encurtador"]
date_created: 2026-11-30
date_updated: 2026-11-30
source_file: /home/gabriel-martins/Documentos/dev-brain/raw/encurtador-de-url-do-brainstorm-ao-mvp-augusto-galego.md
source_url: ""
author: "Augusto Galego"
date_published: ""
date_ingested: 2026-11-30
source_count: 0
tags: [system-design, encurtador-de-url, mvp, chave-valor, hashmap, nosql, mongodb, dynamodb, serverless, aws-lambda, express, mongoose, javascript, typescript, ia-como-revisora, abacus-ai, live-coding]
skill: tech-mentor-system-design
status: stable
---

## TL;DR

[[wiki/entities/augusto-galego|Augusto Galego]] constrói ao vivo um [[wiki/concepts/encurtador-de-url|encurtador de URL]] para mostrar o processo, não o produto final.

**As decisões:**
1. **Ações e escopo:** duas ações (criar a URL curta, redirecionar a curta para a longa). Fora do escopo: autenticação, monetização e escala. O MVP é só a lógica de negócio.
2. **Estrutura de dados:** a intuição ("Sistema 1" de Kahneman) grita [[wiki/concepts/hashmap|hashmap]] por causa da busca O(1). Como hashmap em memória perde tudo no restart, a resposta é uma [[wiki/concepts/chave-valor|chave-valor]] persistida, num banco [[wiki/concepts/nosql|NoSQL]]. Ele lista MongoDB, Redis e [[wiki/concepts/dynamodb|DynamoDB]] e escolhe MongoDB pela simplicidade, embora prefira DynamoDB num projeto sério.
3. **Checagem com IA:** confere o raciocínio com o GPT-4.1 na Abacus (patrocinadora), que sugere Postgres, NoSQL ou arquivo JSON.
4. **Como escalaria:** [[wiki/concepts/aws-lambda|Lambda]] + DynamoDB + SPA num S3/CDN, com WAF, rate limit, captcha e API Gateway na frente.
5. **Código:** monorepo, Mongo no Docker, Express + Mongoose em JavaScript puro ("usem TypeScript"), `POST /api/shorten` e `GET /:shortUrl` com redirect ou 404. O front-end é aceito do agente sem revisão.

O MVP só funciona depois de uma "dor de cabeça estúpida": um schema antigo ficou no mesmo container do Mongo.

## Key Claims

**Claim:** Todo projeto começa por um brainstorm das ações do usuário. No encurtador são duas: input de URL longa → output de URL curta, e acesso à URL curta → redirect para a longa. A parte variável da URL curta (`galego.com/1234`) é um ID único que aponta para a URL longa.
**Evidence:** Desenho no Excalidraw, com o domínio fixo e o ID variável.
**Confidence:** alta: são os dois requisitos funcionais do caso clássico. `[skill: tech-mentor-system-design]` A referência acrescenta expiração e analytics como opcionais e, nos não funcionais, disponibilidade alta e latência de redirect abaixo de 10 ms no p99. Ver [[wiki/concepts/encurtador-de-url]].

**Claim:** Um MVP é a lógica de negócio. Autenticação, escalabilidade, interface bonita e monetização são "embelezamento" e ficam de fora.
**Evidence:** Escopo declarado antes de qualquer decisão técnica.
**Confidence:** média-alta como recorte didático, coerente com [[wiki/concepts/mvp]]. A ressalva é que num encurtador real a validação e a proteção contra abuso não são embelezamento: links curtos são vetor conhecido de phishing e spam `[external, não verificado nesta sessão]`.

**Claim:** "Chave + valor + acesso rápido" leva a [[wiki/concepts/hashmap|hashmap]] (busca O(1), sem percorrer uma lista). Hashmap em memória perde tudo quando o servidor reinicia, então é preciso algo que "se assemelhe a um hashmap mas não seja in memory": um banco chave-valor.
**Evidence:** Ele cita *Thinking, Fast and Slow* (Daniel Kahneman): a intuição propõe a estrutura e o raciocínio deliberado corrige a falha de persistência.
**Confidence:** alta: é a ponte didática entre estrutura de dados e banco ([[wiki/concepts/dados-em-memoria-vs-persistencia]], [[wiki/concepts/dados-vs-intuicao]]).

**Claim:** Para busca chave-valor, a escolha é NoSQL: MongoDB, Redis ou DynamoDB. DynamoDB num projeto sério ("vai escalar melhor", e é onde ele tem mais experiência); MongoDB aqui pela simplicidade. Postgres "não é uma escolha ruim", mas a rigidez do schema não traz vantagem num projeto tão simples.
**Evidence:** A IA devolveu exatamente essas três famílias: relacional (com tabela de duas colunas e a vantagem de adicionar contagem de acessos e expiração), NoSQL (MongoDB, Redis) e arquivo JSON, que ele descarta por ser "até mais complexo do que um Mongo".
**Confidence:** média-alta. É a escolha comum, e o acesso é puramente por chave. `[skill: tech-mentor-system-design]` A referência aceita PostgreSQL ou Cassandra como base, com Redis na frente resolvendo cerca de 95% dos redirects. Com leitura:escrita de 100:1, o cache pesa mais na latência do que a escolha do banco. Ver [[wiki/concepts/relational-vs-nosql]].

**Claim:** Mesmo sabendo o que está fazendo, não faz sentido implementar sem pesquisar. Em 2025, "o mínimo" é checar o raciocínio com uma IA, e ele faz isso em todos os projetos.
**Evidence:** Prompt ao GPT-4.1 pedindo três opções de persistência e debate da resposta.
**Confidence:** média: é prática pessoal. Note que a IA aqui funcionou como confirmação de um raciocínio já feito, não como fonte da decisão. A sequência do vídeo é intuição → raciocínio → checagem.

**Claim:** Num projeto sério, o back-end seria Lambda/serverless, porque a operação é computacionalmente leve e barata por request. O front-end seria um `index.html` no S3 ou no Cloudflare Pages, sem framework. Para escalar a "1 trilhão de usuários", basta trocar Mongo por DynamoDB e pôr rate limit, WAF e API Gateway na frente.
**Evidence:** "Você pode servir 1 milhão de requests em 15 segundos" com Lambda.
**Confidence:** média: a arquitetura é razoável, mas o número não. `[external, não verificado nesta sessão]` 1M de requests em 15 s dá cerca de 66 mil req/s, o que exige aumentar as cotas de concorrência do Lambda (o padrão é da ordem de 1.000 execuções simultâneas por região). `[skill: tech-mentor-system-design]` O que realmente segura o redirect em escala é cache (Redis ou CDN). O vídeo não fala de cache nem da escolha entre [[wiki/concepts/http-redirect-301-302|301 e 302]] (o `res.redirect` do Express usa 302 por padrão).

**Claim:** A geração do ID curto com `Math.random` "não tá boa" porque pode dar conflito. As alternativas citadas são ID incremental, UUID ou a biblioteca shortid. Ele escolhe shortid, aceitando a chance de conflito, e volta para `Math.random` quando a lib parece falhar.
**Evidence:** O problema real não era a lib: o container do Mongo tinha um schema antigo (`shortCode` em vez de `shortUrl`) de um teste anterior.
**Confidence:** alta como relato. `[skill: tech-mentor-system-design]` As opções de escala são ID sequencial + Base62 (previsível e enumerável), sequencial embaralhado + Base62, ou [[wiki/concepts/snowflake-id|Snowflake]] + Base62. 7 caracteres em Base62 dão cerca de 3,5 trilhões de combinações. O `unique` no `shortUrl` é a proteção mínima contra colisão, mas sem retry na inserção a colisão vira erro para o usuário.

**Claim:** Projetos reais teriam TypeScript, validação com Zod e um middleware de tratamento de erro. O bug "Failed to shorten" veio de typos e de uma barra faltando, que a tipagem teria pegado: "Meu erro aqui foi usar JavaScript, não TypeScript."
**Evidence:** Ele mesmo lista os atalhos (JS puro, `require`, sem validação, port hardcoded, front-end gerado e aceito sem revisão) e os chama de exceção do vídeo, não de prática.
**Confidence:** alta: ver [[wiki/concepts/validacao-de-entrada]] e [[wiki/entities/typescript]].

**Claim:** Aceitar o código do agente sem revisar "não é algo que eu faço na vida real", porque "provavelmente vai estar cheio de porcaria". Ele aponta, por exemplo, a URL da API hardcoded que o agente gerou.
**Evidence:** Front-end inteiro gerado pelo agente do editor da Abacus (baseado no VS Code).
**Confidence:** alta como posição. Converge com o restante do corpus de Galego sobre revisão de código gerado (ver [[wiki/entities/augusto-galego]]).

## Entities & Concepts Touched

- [[wiki/entities/augusto-galego]]: autor; domínio de exemplo `galego.com`.
- [[wiki/entities/abacus-ai]]: patrocinadora; GPT-4.1 no chat, DeepAgent (busca de voos num browser isolado) e editor baseado no VS Code.
- [[wiki/entities/express]]: servidor do MVP.
- [[wiki/entities/typescript]]: a falta dele como causa do bug.
- [[wiki/concepts/encurtador-de-url]] (novo hub)
- [[wiki/concepts/hashmap]]
- [[wiki/concepts/chave-valor]]
- [[wiki/concepts/dados-em-memoria-vs-persistencia]]
- [[wiki/concepts/nosql]]
- [[wiki/concepts/relational-vs-nosql]]
- [[wiki/concepts/dynamodb]]
- [[wiki/concepts/aws-lambda]]
- [[wiki/concepts/amazon-s3]]
- [[wiki/concepts/mvp]]
- [[wiki/concepts/validacao-de-entrada]]
- [[wiki/concepts/snowflake-id]]
- [[wiki/concepts/dados-vs-intuicao]]

## Open Questions

- **Data:** "a gente tá em 2025", e o GPT-4.1 "acabou de lançar", o que sugere abril ou maio de 2025.
- **Por que o shortid falhou de verdade?** Ele atribui a falha ao schema antigo, mas a primeira tentativa com shortid também acusou `unique` em URL repetida. A transcrição não esclarece se o problema era da lib ou só do schema.
- **"FI do Python":** ficou literal no raw. Talvez FastAPI.
- **Comparação com o resto da wiki:** este vídeo é o lado "mão no código" do mesmo caso tratado em [[wiki/sources/como-projetar-sistemas-encurtador-de-urls-passo-a-passo]] (o processo) e [[wiki/sources/case-url-shortener]] (as decisões de escala). Os três não se contradizem; diferem no nível.

## Raw Quotes

> "Hashmap é interessante, porque a busca vai ser em O(1) (...) Agora, o problema do hashmap é que isso daqui é in memory."

> "Qualquer tipo de projeto que você vai iniciar, por mais simples que seja, você vai ter alguma dor de cabeça estúpida, que nem eu tive."
