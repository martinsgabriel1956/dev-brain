---
type: concept
title: "Query string"
aliases: ["query string", "query strings", "parâmetros de URL", "req.query", "URLSearchParams"]
date_created: 2026-11-16
date_updated: 2026-12-03
source_count: 16
tags: [http, url, formulario, backend, web]
skill: lang-dynamic
status: stub
---

# Query string

É a parte da [[wiki/concepts/url|URL]] depois do `?`: pares `chave=valor` separados por `&`, com codificação percentual (espaço vira `+` ou `%20`, vírgula vira `%2C`).

É onde um formulário com `method="get"` põe os campos, usando o `name` de cada input. No navegador, `URLSearchParams` lê esses pares; no [[wiki/entities/express]], eles chegam em `req.query`. Servem para busca, filtros e paginação.

Não são lugar para dado sensível: a URL fica no histórico, em logs e no cabeçalho `Referer`. Para cadastros, usa-se POST com o dado no corpo. Ver [[wiki/concepts/metodos-http]].

## Na NLW #1, dia 5 (Mayk Brito)

Em [[wiki/sources/nlw-1-dia-5-banco-de-dados-sqlite-cadastro-pesquisa-ecoleta]], [[wiki/entities/mayk-brito|Mayk Brito]] lê em voz alta a URL do cadastro enviado por GET (`?name=...&image=...&uf=15&state=Pará...`): "o nome disso aqui é query strings". Mostra `req.query` no terminal.

Depois muda o formulário para POST, porque "não é assim que a gente faz, que a gente envia formulários pela internet". A busca por cidade continua em GET: `req.query.search`.

Em [[wiki/sources/nlw-1-diego-fernandes-dia-2-back-end-express-knex-sqlite-ecoleta]]: `?search=on` filtra uma lista e `?city=Rio do Sul&uf=SC&items=1,2` filtra os pontos. Query params são "opcionais, para filtros, paginação" e podem se repetir e virar array. Ver [[wiki/concepts/parametros-de-requisicao]].

Em [[wiki/sources/nlw-1-diego-fernandes-dia-4-mobile-react-native-expo-ecoleta]], `api.get('points', { params: { city, uf, items } })` vira `items[]=1&items[]=2`, e o filtro do back-end só funciona porque o `qs` do Express 4 o converte em array.

## Na NLW #2, dia 2 (Mayk Brito)

Em [[wiki/sources/nlw-2-dia-2-landing-page-grid-pagina-de-estudo-proffy]], o formulário sem `action` envia para a própria página; por ser `get` por padrão, os campos aparecem na URL: "ele adicionou isso daqui".

## Na NLW #2, dia 4 (Mayk Brito)

Em [[wiki/sources/nlw-2-dia-4-back-end-node-express-nunjucks-proffy]], os filtros da página study chegam como `?subject=1&weekday=0&time=08%3A00` ("%3A é a substituição [...] dos dois pontinhos") e o Express os entrega em `req.query`, um objeto vazio quando não há filtro. O cadastro de give-classes também vai pela query string, o que Mayk diz ser "ruim deixar dados expostos assim".

## Na NLW #2, dia 5 (Mayk Brito)

Em [[wiki/sources/nlw-2-dia-5-banco-de-dados-sqlite-proffy]], o redirect monta `?subject=...&weekday=...&time=...` concatenando `req.body` à mão; os valores são números e horas, mas texto livre pediria `URLSearchParams` ou `encodeURIComponent`. A busca lê os mesmos nomes em `req.query`.

## No JStack, aula 02

Em [[wiki/sources/jstack-http-e-apis-rest]], query params são "parâmetros adicionais" na URL: `?page=3&orderBy=name` pede "os produtos da página 3 e ordenados pelo nome". Ver [[wiki/concepts/cursor-pagination]] para paginação além de `page`.

## Na NLW #2, dia 2 (Diego Fernandes)

`GET /classes?week_day=1&subject=Matemática&time=9:00`; o Insomnia monta a query pela aba Query. O valor chega como string (daí `Number(week_day)`) e pode chegar como array. Ver [[wiki/sources/nlw-2-diego-fernandes-dia-2-api-rest-node-express-knex-proffy]].

## Na NLW #2, dia 3 (Diego Fernandes)

No Axios, os filtros do GET vão em `{ params: { subject, week_day, time } }`, porque o segundo argumento direto só vale para POST/PUT. Ver [[wiki/sources/nlw-2-diego-fernandes-dia-3-formulario-estado-axios-proffy]].

## No JStack, aula 05

Em [[wiki/sources/jstack-criando-a-primeira-rota-da-api]], a rota compara `request.url === '/users'`. No Node, `request.url` traz a query string junto, então `/users?page=2` não casa e cai no 404. Separar com `new URL(request.url, 'http://localhost')`: `pathname` para a rota, `searchParams` para os parâmetros.

Em [[wiki/sources/frontpush-json-parse-stringify-comunicacao-front-back]], a URL do e-commerce "passa um monte de informações", como "o ID do produto [...] o serial number", para o back-end buscar aquele produto. Na URL vão path e query string; o JSON vem na resposta.

## No JavaScript Ninja, semana 18, vídeo 03 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-regex-repetidores]], a query de uma página de busca (`?s=...&b=...&c=...`) é lida com `[?&](\w+)=(\w+)` e uma função no `replace`: "se a chave for igual a s, aí eu sei que eu estou na busca". `[external]` Com `.+` no valor o guloso engole o resto da query; `URLSearchParams` faz o trabalho e decodifica (`'?s=a%20b+c'` → `'a b c'`), verificado no Node 22.

## No JavaScript Ninja, semana 20, vídeo 04 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-js-no-browser-formularios-e-eventos]], o form com `method="get"` manda os campos na URL, "um formato chamado query string": interrogação, `username=valor`, "e comercial para o próximo parâmetro", `pass=valor`. `[external]` Verificado no navegador: `new URLSearchParams(new FormData(form))` dá `username=Fernando+Daciuk&pass=minha+senha` (espaço vira `+`). Senha na query string fica no histórico e nos logs.

## No JavaScript Ninja, semana 32 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-ajax-sincrono-abort-e-post]], o corpo do POST vai "no formato de query string" (`chave=valor&chave2=valor2`, o `&` como separador), com `Content-Type: application/x-www-form-urlencoded`; falta o encoding dos valores (`encodeURIComponent` ou `URLSearchParams`). Em [[wiki/sources/javascript-ninja-ajax-post-na-pratica-e-body-parser]], o `body-parser` transforma esse texto em `req.body`; os valores chegam como string (`age: '32'`).

## Key sources

- [[wiki/sources/nlw-1-dia-5-banco-de-dados-sqlite-cadastro-pesquisa-ecoleta]]: req.query no Express; GET x POST no formulário do Ecoleta
- [[wiki/sources/nlw-1-diego-fernandes-dia-2-back-end-express-knex-sqlite-ecoleta]]: filtros e paginação; repetição vira array
- [[wiki/sources/nlw-1-diego-fernandes-dia-4-mobile-react-native-expo-ecoleta]]: arrays em query string por acaso compatíveis
- [[wiki/sources/nlw-2-dia-2-landing-page-grid-pagina-de-estudo-proffy]]: NLW #2, dia 2: form sem action manda os campos na URL
- [[wiki/sources/nlw-2-dia-4-back-end-node-express-nunjucks-proffy]]: NLW #2, dia 4: req.query nos filtros e no cadastro
- [[wiki/sources/nlw-2-dia-5-banco-de-dados-sqlite-proffy]]: NLW #2, dia 5: query string montada para o redirect
- [[wiki/sources/jstack-http-e-apis-rest]]: paginação e ordenação via `?page=3&orderBy=name`
- [[wiki/sources/nlw-2-diego-fernandes-dia-2-api-rest-node-express-knex-proffy]]: NLW #2, Diego, dia 2: filtros de aulas na query
- [[wiki/sources/nlw-2-diego-fernandes-dia-3-formulario-estado-axios-proffy]]: NLW #2, Diego, dia 3: params do Axios
- [[wiki/sources/jstack-criando-a-primeira-rota-da-api]]: request.url inclui a query; usar new URL
- [[wiki/sources/frontpush-json-parse-stringify-comunicacao-front-back]]: FrontPUSH, JavaScript aula 11: ID do produto na URL do e-commerce
- [[wiki/sources/frontpush-spa-metodos-tradicional-vs-spa-json-api-multiplos-clientes]]: FrontPUSH, React aula 04: `?codigo=` na URL da KaBuM chamado de "método GET"
- [[wiki/sources/javascript-ninja-regex-repetidores]]: JavaScript Ninja, semana 18, vídeo 03: chave e valor por regex; URLSearchParams
- [[wiki/sources/javascript-ninja-js-no-browser-formularios-e-eventos]]: JavaScript Ninja, semana 20, vídeo 04: form GET gera ?username=...&pass=...
- [[wiki/sources/javascript-ninja-ajax-sincrono-abort-e-post]]: JavaScript Ninja, semana 32, vídeo 04: XHR síncrono, abort e POST com setRequestHeader
- [[wiki/sources/javascript-ninja-ajax-post-na-pratica-e-body-parser]]: JavaScript Ninja, semana 32, vídeo 05: app.post, body-parser e some/filter
