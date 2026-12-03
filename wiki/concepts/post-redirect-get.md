---
type: concept
title: "Post/Redirect/Get (PRG)"
aliases: ["PRG pattern", "redirect after post", "303 see other"]
date_created: 2026-07-09
date_updated: 2026-12-03
source_count: 5
tags: [http, formularios, ux, double-submit]
skill: tech-mentor-backend
status: stub
---

# Post/Redirect/Get (PRG)

Padrão web onde, após um `POST` bem-sucedido, o servidor responde com um redirect (tipicamente `303 See Other`) para uma URL de `GET` em vez de renderizar a resposta diretamente.

```
POST /subscribe (email) → 303 See Other → GET /thank-you
```

Como o navegador não reenvia o `POST` original ao seguir o redirect, e o usuário sai da página do formulário, o padrão evita reenvio acidental de formulário (ex.: usuário aperta F5 na página de resposta, ou clica duas vezes no botão de submit) sem precisar de nenhuma lógica extra no servidor.

## Limitação

PRG só protege contra o usuário bem-intencionado navegando pelo browser. Não protege contra um cliente que reenvia o `POST` diretamente (script, `curl`, API client) ignorando o navegador — para isso é necessário [[wiki/concepts/idempotencia]] no servidor e/ou uma constraint de unicidade no banco.

## Quando é suficiente sozinho

Quando a duplicidade é inócua e facilmente identificável no banco (ex.: um cadastro em lista de e-mail, protegido por `email UNIQUE`), PRG combinado com uma unique constraint já resolve — não compensa a complexidade de uma Idempotency Key nesse cenário.

## Na NLW #1, dia 5 (Mayk Brito)

Em [[wiki/sources/nlw-1-dia-5-banco-de-dados-sqlite-cadastro-pesquisa-ecoleta]], o cadastro do Ecoleta faz `res.render(..., { saved: true })` direto na resposta do POST. Um Ctrl+R pede "resubmeter o formulário" e insere de novo, e [[wiki/entities/mayk-brito|Mayk Brito]] usa isso como atalho para testar. É o caso de manual para PRG: `res.redirect(303, '/create-point?saved=1')`.

## Na NLW #2, dia 4 (Mayk Brito)

Em [[wiki/sources/nlw-2-dia-4-back-end-node-express-nunjucks-proffy]], depois de adicionar o professor, o servidor faz `res.redirect("/study")` em vez de renderizar a página. O envio ainda é GET; o POST entra no dia 5.

## Na NLW #2, dia 5 (Mayk Brito)

Em [[wiki/sources/nlw-2-dia-5-banco-de-dados-sqlite-proffy]], o Proffy aplica o padrão: depois do `INSERT`, `res.redirect("/study" + queryString)` leva a uma página GET já filtrada pela primeira aula cadastrada. Recarregar depois disso não duplica o cadastro, ao contrário da NLW #1.

## No JavaScript Ninja, semana 32 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-ajax-post-cadastro-em-memoria]], o POST feito no carregamento da página cadastra um Roberto novo a cada atualização; a aula resolve no servidor, checando se o usuário existe antes do `push`. É o mesmo problema de reenvio que o PRG trata do lado do formulário.

## Key Sources

- [[wiki/sources/double-spend-double-submit]] — documento primário
- [[wiki/sources/nlw-1-dia-5-banco-de-dados-sqlite-cadastro-pesquisa-ecoleta]]: POST sem redirect no Ecoleta: reload duplica
- [[wiki/sources/nlw-2-dia-4-back-end-node-express-nunjucks-proffy]]: NLW #2, dia 4: redirect após cadastro, ainda via GET
- [[wiki/sources/nlw-2-dia-5-banco-de-dados-sqlite-proffy]]: NLW #2, dia 5: redirect com filtro após o POST
- [[wiki/sources/javascript-ninja-ajax-post-cadastro-em-memoria]]: JavaScript Ninja, semana 32, vídeo 06: users.push em memória, cadastro duplicado e desafio 32
