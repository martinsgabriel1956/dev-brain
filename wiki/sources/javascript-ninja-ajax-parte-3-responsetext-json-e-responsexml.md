---
type: source
title: "Ajax, parte 3: responseText, JSON.parse e responseXML (JavaScript Ninja, semana 28, vídeo 03)"
aliases: ["JS Ninja responseText", "JS Ninja responseXML", "isRequestOk", "03 - Ajax - Parte 3 (semana 28)"]
date_created: 2026-12-02
date_updated: 2026-12-02
source_count: 0
tags: [javascript, ajax, xmlhttprequest, xhr, responsetext, responsexml, json, json-parse, xml, es5]
skill: lang-dynamic
status: draft
source_file: "/home/nemomartins/Documentos/new/dev-study/raw/javascript-ninja-ajax-parte-3-responsetext-json-e-responsexml.md"
source_url: ""
author: "Fernando Daciuk"
date_published: ""
date_ingested: 2026-12-02
---

# Ajax, parte 3: responseText, JSON.parse e responseXML (JavaScript Ninja, semana 28, vídeo 03)

## TL;DR

Terceiro vídeo da semana 28 do [[wiki/entities/javascript-ninja|JavaScript Ninja]] (cerca de 11 min), de [[wiki/entities/fernando-daciuk|Fernando Daciuk]]. Como ler a resposta do [[wiki/concepts/xmlhttprequest|XHR]] quando ela termina bem.

- **`isRequestOk()`:** `ajax.readyState === 4 && ajax.status === 200`. Enquanto não, `console.log('carregando')`.
- **`responseText`** traz a resposta como texto. Com um `data/data.json` (`{"message": "ok"}`), `ajax.responseText.message` dá `undefined`: é string.
- **`JSON.parse(ajax.responseText)`** transforma o texto em objeto, e `.message` funciona ([[wiki/concepts/json]]). JSON exige aspas duplas na propriedade e no valor.
- **`responseXML`** devolve a resposta já convertida em documento, mas só quando ela é XML; com o JSON vem `null`. Com um `data/data.xml`, vem um `document` que se manipula "mais ou menos como você manipula o HTML" ([[wiki/concepts/xml-extensible-markup-language]]).
- **`JSON.parse` no XML quebra**, gancho para o vídeo 04 ([[wiki/sources/javascript-ninja-ajax-parte-4-tratamento-de-erros-throw-e-try-catch]]). "Normalmente, você vai utilizar Ajax para manipular dados de JSON."

## Key Claims

### Quando a requisição está OK

- "Quando a nossa requisição termina, ajax.readyState é igual a 4, e o ajax.status é igual a 200. Quando [...] está tudo OK."
- Código, reconstruído pela fala:

```javascript
ajax.onreadystatechange = function () {
  if (isRequestOk()) {
    console.log('Requisição OK', ajax.responseText);
  }
  else {
    console.log('carregando');
  }
};

function isRequestOk() {
  return ajax.readyState === 4 && ajax.status === 200;
}
```

- "Talvez a gente nem precise desse else aqui, só esperar mesmo." "Esse é o momento em que a nossa requisição está OK [...] pronta para ser manipulada."

### responseText e JSON.parse

- "Vamos chamar o ajax.responseText. Isso aqui vai me trazer a resposta da requisição." Na raiz, "como um documento HTML. Eu posso manipular ele como eu quiser."
- Exemplo de "um servidor que responde como JSON": `data/data.json` com a mensagem `ok`. "Eu preciso utilizar aspas, aspas duplas aqui. Por padrão, esse é o formato do JSON."
- "Como eu disse, ele é basicamente um objeto JavaScript. Eu posso utilizar o ajax.responseText [...] ele diz que é undefined."
- "Antes de manipular isso aqui, a gente precisa parsear esses dados [...] JSON.parse, para parsear esse JSON aqui, que essa string no formato [...] do objeto JavaScript [...] eu consigo [...] manipular ele com um objeto JavaScript mesmo."
- Na Net, o `data.json` veio "como application/json".

### responseXML

- "A gente tem [...] outra forma de manipular, que seria responseXML [...] ele converte a resposta que vem de um documento XML em um documento."
- Com o JSON: "ele vai trazer [null], porque o Request não é um XML."
- Cria `data/data.xml` com "o cabeçalho do XML" e uma tag: "Ele trouxe XML aqui como um documento já baixado. Não precisei fazer nada."
- No objeto `ajax`: "Tem esse responseText, ou response também, que é o mesmo do responseText. E aqui o responseXML como document."
- "Sempre que você tiver [uma resposta] como XML, ele vai trazer pra você já parseado como documento [...] você pode manipular mais ou menos como você manipula o HTML."
- "Normalmente, você vai utilizar Ajax para manipular dados de JSON. Dificilmente você vai utilizar para manipular especificamente XML."
- O `JSON.parse` que ficou no código quebra com o XML: "o JSON.parse [está] tentando parsear um responseText que, na verdade, está vindo como XML."

## Precisões e tensões com a wiki

`⚠️` Sem arquivo de referência para XHR na skill lang-dynamic; `JSON.parse` aparece só de passagem em `nodejs-security.md` (prototype pollution). Precisões `[external]` pela especificação XMLHttpRequest do WHATWG (https://xhr.spec.whatwg.org/#the-responsexml-attribute) e pela MDN, de memória; o `JSON.parse` foi verificado no Node 22.

1. **200 exato é estreito.** 201, 204 e o resto da família 2xx também são sucesso; o teste comum é `status >= 200 && status < 300` ([[wiki/concepts/http-status-code]]). Um 304 do cache costuma chegar ao script como 200.
2. **`responseText.message` é `undefined`, não erro.** Strings têm propriedades (`length`), só não essa. Verificado no Node 22: `JSON.parse('"ok"').message` também é `undefined`.
3. **Parse automático.** Com `ajax.responseType = 'json'`, `ajax.response` já chega como objeto (ou `null` se o JSON for inválido, sem lançar). Na [[wiki/concepts/fetch-api]], `response.json()`.
4. **`response` é igual a `responseText` só com `responseType` vazio ou `'text'`.** Com `'json'`, `'blob'` ou `'document'`, `response` muda de tipo e `responseText` passa a lançar `InvalidStateError`.
5. **Quem decide o `responseXML` é o `Content-Type`.** O XHR só monta o documento quando o tipo é XML (`text/xml`, `application/xml`, `+xml`), ou HTML com `responseType = 'document'`. A declaração `<?xml ...?>` no arquivo é opcional e não muda o header; foi o servidor estático que mandou o `.xml` com tipo XML. `overrideMimeType('text/xml')` força. XML malformado também dá `null`.
6. **Aspas duplas.** Certo para JSON: `JSON.parse('{message: "ok"}')` lança "Expected property name or '}'" (Node 22). No objeto literal JavaScript as aspas são opcionais ([[wiki/concepts/json]]).
7. **Legenda.** Trocas principais: "Inquisição"/"aquisição"/"edição" (no sentido de requisição)→requisição; "Jack Swift"/"existente"/"se estende"→readyState; "estados"→status; "hífen"→if; "dizia Ok"/"eles conhece Ok"→isRequestOk/Request OK; "Fotolog"/"todo ano"→console.log; "OCE"→else; "esse post"/"supondo que ele fosse Tex"/"se expôs Tex"→responseText; "direi"/"dia e só"/"de ação"/"edição" (no sentido de JSON)→JSON; "data do dia e só"/"data contribuição"→data.json; "marca"/"Bardi"→barra; "imensas"/"mercês"→message; "diferente"→undefined; "bilhete escrito"→objeto JavaScript; "um ponto baixo"/"passear"/"passe"→JSON.parse/parsear/parse; "estilingue"→string; "Application divisão"→application/json; "responde XML"/"ao povo XML"→responseXML; "o menu"→null; "apreciado"→parseado. Lista completa no [[wiki/log]].

## Entities

- [[wiki/entities/fernando-daciuk]]: instrutor.
- [[wiki/entities/javascript-ninja]]: o curso.
- [[wiki/entities/javascript]]: assunto.

## Concepts

- [[wiki/concepts/xmlhttprequest]]
- [[wiki/concepts/ajax]]
- [[wiki/concepts/json]]
- [[wiki/concepts/xml-extensible-markup-language]]
- [[wiki/concepts/http-status-code]]
- [[wiki/concepts/fetch-api]]
- [[wiki/concepts/try-catch-javascript]]

## Open Questions

- **"Então, basicamente, vamos chamar o ajax.responseText"**: o `console.log` exato não é visível; o código acima é reconstrução.
- **"vou colocar que o meu 'ok' com o meu JSON"** e **"message: ok"** (legenda: "mais ali ok"): a chave `message` é confirmada pelo `.message` do vídeo 04.
- **"1074"** (o que aparece "aqui" no objeto `ajax`), **"mais de 100 ml"** (o conteúdo do cabeçalho XML), **"Comecei a estudar"**, **"quer um default"**, **"o comecinho pra elite"**, **"Isso tinha imitando o formato"**, **"garanti-la"**, **"o recorte de uma Application, um ponto de Application, o dinheiro"**, **"Ele mandou esse recado [...] que ele diz eu"**, **"esse enredo"**, **"mais exposta"**, **"Dá pra ser obediente, e vai continuar havendo"**: literais.

## Raw quotes

- "Antes de manipular isso aqui, a gente precisa parsear esses dados."
- "Sempre que você tiver [uma resposta] como XML, ele vai trazer pra você já parseado como documento."
- "Normalmente, você vai utilizar Ajax para manipular dados de JSON."
