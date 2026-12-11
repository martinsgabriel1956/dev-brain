---
title: "Cross-site request forgery (CSRF)"
author: "MDN Web Docs (contribuidores; página criada por wbamberg)"
source_url: "https://developer.mozilla.org/en-US/docs/Web/Security/Attacks/CSRF"
date_published: 2025-03-21
date_ingested: 2026-12-11
note: "Tradução para PT-BR do guia de CSRF da seção Security da MDN. Texto obtido do markdown-fonte no repositório mdn/content (files/en-us/web/security/attacks/csrf/index.md); datas tiradas do histórico de commits (criação em 2025-03-21, última alteração em 2026-09-29). Macros da MDN convertidas em links absolutos; blocos de código mantidos em inglês. Para o texto exato em inglês, consultar a source_url."
---

# Cross-site request forgery (CSRF)

Num ataque de cross-site request forgery (CSRF), um atacante engana o usuário ou o navegador para que ele faça, a partir de um site malicioso, uma requisição HTTP ao site-alvo. A requisição inclui as credenciais do usuário e faz o servidor executar alguma ação danosa, achando que o usuário teve a intenção de fazê-la.

## Visão geral

Um site normalmente executa ações especiais em nome de um usuário (comprar um produto ou marcar um horário, por exemplo) ao receber uma requisição HTTP do navegador desse usuário, muitas vezes com parâmetros que detalham a ação a executar. Para garantir que a requisição vem mesmo do usuário em questão, o servidor espera que a requisição inclua [credenciais](https://developer.mozilla.org/en-US/docs/Glossary/Credential) do usuário: por exemplo, um cookie contendo o ID de sessão do usuário.

No exemplo abaixo, o usuário já entrou na conta do banco, e o navegador guardou um cookie de sessão para ele. A página contém um elemento [`<form>`](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/form), que permite ao usuário transferir fundos para outra pessoa. Quando o usuário envia o formulário, o navegador manda uma requisição [`POST`](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Methods/POST) ao servidor, incluindo os dados do formulário. Se o usuário estiver logado, a requisição inclui o cookie do usuário. O servidor valida o cookie e executa a ação especial — neste caso, transferir dinheiro:

![Diagrama mostrando um usuário enviando um formulário no navegador, o navegador fazendo uma requisição POST ao servidor e o servidor validando a requisição.](https://developer.mozilla.org/en-US/docs/Web/Security/Attacks/CSRF/form-post.svg)

Neste guia, vamos chamar uma requisição como essa, que executa alguma ação especial, de _requisição que altera estado_ (_state-changing request_).

Num ataque CSRF, o atacante cria um site contendo um formulário. O [atributo `action`](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/form#action) do formulário aponta para o site do banco, e o formulário contém campos de input ocultos que imitam os campos do banco:

```html
<form action="https://my-bank.example.org/transfer" method="POST">
  <input type="hidden" name="recipient" value="attacker" />
  <input type="hidden" name="amount" value="1000" />
</form>
```

A página também contém JavaScript que envia o formulário quando a página carrega:

```js
const form = document.querySelector("form");
form.submit();
```

Quando o usuário visita a página, o navegador envia o formulário ao site do banco. Como o usuário está logado no banco, a requisição pode incluir o cookie real do usuário, então o servidor do banco valida a requisição com sucesso e transfere os fundos:

![Diagrama mostrando um ataque CSRF em que uma página isca envia uma requisição POST ao site do banco do usuário.](https://developer.mozilla.org/en-US/docs/Web/Security/Attacks/CSRF/csrf-form-post.svg)

Há outras formas de o atacante emitir uma cross-site request forgery. Por exemplo, se o site usa uma requisição [`GET`](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Methods/GET) para executar a ação, o atacante nem precisa usar um formulário, e pode executar o ataque mandando ao usuário um link para uma página que contém uma marcação como esta:

```html
<img
  src="https://my-bank.example.org/transfer?recipient=attacker&amount=1000" />
```

Quando o usuário carrega a página, o navegador tenta buscar o recurso de imagem, que na verdade é a requisição da transação.

Em geral, um ataque CSRF é possível se o seu site:

- Usa requisições HTTP para alterar algum estado no servidor.
- Usa apenas cookies para validar que a requisição veio de um usuário autenticado.
- Usa na requisição apenas parâmetros que um atacante consegue prever.

## Defesas contra CSRF

Nesta seção vamos apresentar três defesas alternativas contra CSRF e uma quarta prática, que pode ser usada para dar defesa em profundidade a qualquer uma das outras.

- A primeira defesa principal é [usar _tokens CSRF_](#tokens-csrf) embutidos na página. É o método mais comum se você emite as requisições que alteram estado a partir de elementos de formulário, como no nosso exemplo acima.

- A segunda é [usar os headers HTTP de _Fetch metadata_](#fetch-metadata) para verificar se a requisição que altera estado está sendo emitida entre sites (cross-site) ou não.

- A terceira é garantir que as requisições que alteram estado [não sejam _requisições simples_](#evitando-requisições-simples), de modo que as requisições entre origens sejam bloqueadas por padrão. Esse método é adequado se você emite requisições que alteram estado a partir de APIs JavaScript como [`fetch()`](https://developer.mozilla.org/en-US/docs/Web/API/Window/fetch).

Por fim, vamos discutir [o atributo de cookie `SameSite`](#defesa-em-profundidade-cookies-samesite), que pode ser usado para dar defesa em profundidade junto com qualquer um dos métodos anteriores.

### Tokens CSRF

Nesta defesa, quando o servidor entrega uma página, ele embute nela um valor imprevisível, chamado token CSRF. Então, quando a página legítima envia a requisição que altera estado ao servidor, ela inclui o token CSRF na requisição HTTP. O servidor pode então conferir o valor do token e só executa a requisição se ele bater. Como o atacante não consegue adivinhar o valor do token, não consegue emitir uma falsificação bem-sucedida. Mesmo que o atacante descubra um token depois de ele ser usado, a requisição não pode ser repetida (replay) se o token mudar a cada vez.

Em envios de formulário, o token CSRF normalmente vai num campo oculto do formulário, para que, no envio, ele seja mandado de volta automaticamente ao servidor para conferência.

Para uma API JavaScript como `fetch()`, o token pode ser colocado num cookie ou embutido na página, e o JavaScript extrai o valor e o envia como um header extra.

Frameworks web modernos normalmente têm suporte embutido a tokens CSRF: por exemplo, o [Django](https://www.djangoproject.com/) permite proteger formulários usando a tag [`csrf_token`](https://docs.djangoproject.com/en/stable/ref/csrf/). Ela gera um campo oculto adicional no formulário contendo o token, que o framework depois confere no servidor.

Para aproveitar essa proteção, você precisa entender todos os lugares do seu site onde usa requisições HTTP que alteram estado, e garantir que está usando a defesa oferecida pelo framework escolhido.

### Fetch metadata

Fetch metadata é um conjunto de headers de requisição HTTP, adicionados pelo navegador, que dão informação extra sobre o contexto de uma requisição HTTP. O servidor pode usar esses headers para decidir se permite uma requisição ou não.

O mais relevante para CSRF é o header [`Sec-Fetch-Site`](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Sec-Fetch-Site), que diz ao servidor se a requisição é same-origin, same-site, cross-site ou iniciada diretamente pelo usuário. O servidor pode usar essa informação para permitir requisições entre origens, ou bloqueá-las como possíveis ataques CSRF.

Por exemplo, este código [Express](https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Server-side/Express_Nodejs) permite apenas requisições same-site e same-origin:

```js
app.post("/transfer", (req, res) => {
  const secFetchSite = req.headers["sec-fetch-site"];
  if (secFetchSite === "same-origin" || secFetchSite === "same-site") {
    console.log("allowed");
    // Update state
  } else {
    console.log("denied");
    // Don't update state
  }
});
```

Veja [Fetch metadata request header](https://developer.mozilla.org/en-US/docs/Glossary/Fetch_metadata_request_header) para a lista completa dos headers de Fetch metadata, e [Fetch metadata](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Fetch_metadata) para um guia de uso desse recurso.

### Evitando requisições simples

Os navegadores web distinguem dois tipos de requisição HTTP: [requisições _simples_](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/CORS#simple_requests) e as demais.

Requisições simples, que são o tipo de requisição que resulta do envio de um elemento `<form>`, podem ser feitas entre origens sem serem bloqueadas. Como os formulários conseguem fazer requisições entre origens desde os primórdios da web, é importante, por compatibilidade, que continuem conseguindo. É por isso que precisamos implementar outras estratégias para defender formulários contra CSRF, como usar um token CSRF.

No entanto, outras partes da plataforma web, em particular APIs JavaScript como [`fetch()`](https://developer.mozilla.org/en-US/docs/Web/API/Window/fetch), podem fazer outros tipos de requisição (por exemplo, requisições que definem headers customizados), e essas requisições, por padrão, não são permitidas entre origens, então um ataque CSRF não teria sucesso.

Assim, um site que usa `fetch()` ou `XMLHttpRequest` pode se defender contra CSRF garantindo que as requisições que alteram estado que ele emite nunca sejam requisições simples.

Por exemplo, definir o [`Content-Type`](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Type) da requisição como `"application/json"` impede que ela seja tratada como uma requisição simples:

```js
fetch("https://my-bank.example.org/transfer", {
  method: "POST",
  headers: {
    "Content-Type": "application/json",
  },
  body: JSON.stringify({ recipient: "joe", amount: "100" }),
});
```

Da mesma forma, definir um header customizado na requisição impede que ela seja tratada como uma requisição simples:

```js
fetch("https://my-bank.example.org/transfer", {
  method: "POST",
  headers: {
    "X-MY-BANK-ANTI-CSRF": 1,
  },
  body: JSON.stringify({ recipient: "joe", amount: "100" }),
});
```

O nome do header pode ser qualquer um, desde que não conflite com headers padrão.

O servidor pode então verificar a existência do header: se ele existir, o servidor sabe que a requisição não foi tratada como uma requisição simples.

#### Requisições não simples e CORS

Dissemos que requisições não simples, _por padrão_, não são enviadas entre origens. O problema é que o protocolo [Cross-Origin Resource Sharing (CORS)](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/CORS) permite a um site relaxar essa restrição.

Especificamente, seu site ficará vulnerável a um ataque CSRF a partir de uma determinada origem se a resposta dele a uma requisição que altera estado incluir:

- O header de resposta [`Access-Control-Allow-Origin`](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Access-Control-Allow-Origin), e o header listar a origem do remetente
- O header de resposta [`Access-Control-Allow-Credentials`](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Access-Control-Allow-Credentials).

### Defesa em profundidade: cookies SameSite

O atributo de cookie [`SameSite`](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Set-Cookie#samesitesamesite-value) dá alguma proteção contra ataques CSRF. Não é uma defesa completa, e é melhor considerá-lo um complemento a uma das outras defesas, dando algum grau de defesa em profundidade.

Esse atributo controla quando um navegador pode incluir o cookie numa requisição entre sites (cross-site). Ele tem três valores possíveis: `None`, `Lax` e `Strict`.

O valor `Strict` oferece a maior proteção: se esse atributo estiver definido, o navegador não incluirá o cookie em nenhuma requisição entre sites. Porém, isso cria um problema de usabilidade: se o usuário está logado no seu site e segue um link para o seu site a partir de outro site, seus cookies não serão incluídos, e o usuário não será reconhecido ao chegar ao seu site.

O valor `Lax` relaxa essa restrição: os cookies são incluídos em requisições entre sites se as duas condições a seguir valerem:

- A requisição foi uma navegação do contexto de navegação de nível superior (top-level browsing context).
- A requisição usou um método [seguro](https://developer.mozilla.org/en-US/docs/Glossary/Safe/HTTP): notadamente, [`GET`](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Methods/GET) é seguro, mas [`POST`](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Methods/POST) não é.

No entanto, `Lax` oferece uma proteção significativamente mais fraca que `Strict`:

- Um atacante consegue disparar uma navegação de nível superior. Por exemplo, no começo deste artigo mostramos um ataque CSRF em que o atacante envia um formulário ao alvo: isso é considerado uma navegação de nível superior. Se o formulário fosse enviado usando `GET`, a requisição ainda incluiria cookies com `SameSite=Lax`.
- Mesmo que o servidor verifique que a requisição não foi enviada com `GET`, alguns frameworks web suportam "method override": isso permite a um atacante enviar uma requisição usando `GET` mas fazê-la parecer, para o servidor, como se tivesse usado `POST`.

Como orientação geral, então, você deve tentar usar `Strict` para alguns cookies e `Lax` para outros:

- `Lax` para cookies que você vai usar para decidir se um usuário logado deve ver uma página
- `Strict` para cookies que você vai usar em requisições que alteram estado e que você não quer permitir entre sites.

Outro problema com o atributo `SameSite` é que ele te protege de requisições vindas de um [site](https://developer.mozilla.org/en-US/docs/Glossary/Site) diferente, não de uma [origem](https://developer.mozilla.org/en-US/docs/Glossary/Origin) diferente. Essa é uma proteção mais frouxa, porque (por exemplo) `https://foo.example.org` e `https://bar.example.org` são considerados o mesmo site, embora sejam origens diferentes. Na prática, se você depende da proteção same-site, precisa confiar em todos os subdomínios do seu site.

Veja [Bypassing SameSite cookie restrictions](https://portswigger.net/web-security/csrf/bypassing-samesite-restrictions) para mais detalhes sobre as limitações do `SameSite`.

## Checklist resumo das defesas

- Entenda em que pontos do seu site você implementa requisições que alteram estado e que usam cookies de sessão para verificar qual usuário emitiu a requisição.
- Implemente pelo menos uma das defesas principais descritas neste documento:
  - Se você usa elementos `<form>` para emitir essas requisições, garanta que está usando um framework web com suporte a tokens CSRF, e use-o.
  - Se você usa APIs JavaScript como `fetch()` ou `XMLHttpRequest` para emitir requisições que alteram estado, garanta que elas não sejam requisições simples.
  - Seja qual for o mecanismo usado para emitir requisições, considere usar Fetch metadata para barrar requisições entre sites.
- Evite usar o método `GET` para emitir requisições que alteram estado.
- Defina o atributo `SameSite` dos cookies de sessão como `Strict` se puder, ou `Lax` se precisar.

## Veja também

- [Local network access](https://developer.mozilla.org/en-US/docs/Web/Security/Defenses/Local_network_access)
- [Cross-Site Request Forgery Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Cross-Site_Request_Forgery_Prevention_Cheat_Sheet.html) em [owasp.org](https://owasp.org/)
