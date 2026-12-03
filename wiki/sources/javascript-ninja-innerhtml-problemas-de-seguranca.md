---
type: source
title: "innerHTML: problemas de segurança (JavaScript Ninja, semana 31, vídeo 02)"
aliases: ["JS Ninja innerHTML segurança", "02 - DOM - innerHTML - Problemas de segurança (semana 31)", "JS Ninja img onerror"]
date_created: 2026-12-03
date_updated: 2026-12-03
source_count: 0
tags: [javascript, dom, innerhtml, xss, seguranca, validacao-de-entrada, es5, tech-mentor-frontend, tech-mentor-security]
skill: lang-dynamic
status: draft
source_file: "/home/nemomartins/Documentos/new/dev-study/raw/javascript-ninja-innerhtml-problemas-de-seguranca.md"
source_url: ""
author: "Fernando Daciuk"
date_published: ""
date_ingested: 2026-12-03
---

# innerHTML: problemas de segurança (JavaScript Ninja, semana 31, vídeo 02)

## TL;DR

Segundo vídeo da semana 31 do [[wiki/entities/javascript-ninja|JavaScript Ninja]] (cerca de 13 min), de [[wiki/entities/fernando-daciuk|Fernando Daciuk]]. Demonstra por que pôr a entrada do usuário direto no [[wiki/concepts/innerhtml|innerHTML]] é [[wiki/concepts/xss|XSS]].

- **Montagem:** um `form` com `textarea` (10 linhas, 50 colunas) e botão Enviar. No `submit`, o padrão é cancelado e o `value` do textarea vai para o `innerHTML` de uma área ao lado (`float: left`, 50%).
- **Todo HTML digitado é renderizado:** título, parágrafo, imagem com `width`.
- **`<img src="x" onerror="...">`:** a imagem dá 404 e o `onerror` roda o código: um `alert`, depois `document.body.innerHTML = ''` apagando a página.
- **`<script>` não executa** quando entra pelo `innerHTML`; "o próprio browser vai bloquear". O atributo de evento passa.
- **O risco real:** Ajax em segundo plano, keylogger, propaganda; e o caso armazenado: o script salvo no banco roda para quem abrir a página depois.
- **Regra:** trate a entrada no front e no back-end; "você nunca deve confiar no que o usuário vai entrar no seu site" ([[wiki/concepts/validacao-de-entrada]], [[wiki/concepts/confiar-no-frontend]]).

## Key Claims

### A demonstração

- O usuário "tem um input", e o código pega "todo o conteúdo value [...] aqui do textarea, e vou colocar como conteúdo" no `submit`, depois de impedir "que a ação de submit padrão submeta o formulário" ([[wiki/concepts/eventos-de-formulario-e-teclado]]).
- "Você percebe que todo HTML [é] renderizado", inclusive uma imagem com `width` 100 e depois 300.

### onerror numa imagem quebrada

- "Vou colocar uma imagem [in]válida [...] Ele vai gerar um erro, porque a imagem não foi encontrada [...] Um 404."
- "Você lembra lá que [...] a gente consegue trabalhar com eventos aqui dentro da tag [...] um evento, por exemplo, chamado onerror [...] eu posso dar um alerta aqui" ([[wiki/concepts/eventos-inline-html]]).
- "Se você aguardar a entrada de um usuário e você pegar essa entrada de usuário e colocar direto na tela [...] sem tratar, o usuário vai poder fazer qualquer tipo disso."
- `document.body.innerHTML` vazio no `onerror` limpa a página: "Aí funcionou."

### script × atributo de evento

- Com `<script>` no texto: "Ele colocou o script, mas ele não executou [...] Tem algumas coisas que [...] ele não vai fazer por questões de segurança [...] que o próprio browser vai bloquear."
- "Só que você percebeu que, no caso da imagem, quando você coloca uma imagem com erro e trata o erro direto aqui na imagem, você consegue, então, fazer as besteiras que [...] quiser."

### O que um atacante faz e como tratar

- "Eu poderia usar, fazer uma requisição Ajax para alguma coisa, eu poderia deixar isso em segundo plano pra ficar ouvindo o que você está digitando [...] destruir o teu site, ou colocar propaganda nele."
- Caso armazenado: "você vai pegar esse valor e salvar na tua base de dados. E quando você for acessar esse valor [...] o código script que está aí, ele vai ser executado".
- "Ainda que você trate, não somente no front-end [...] trate no back-end também, verifique se não tem script, se não tem algum evento colocado."
- "Toda a entrada do usuário deve ser validado. Você nunca deve confiar no que o usuário vai entrar no seu site."
- O `innerHTML` continua recomendado quando quem escreve o HTML é o próprio dev: "deixe que a entrada seja você". Fecho: "para [...] você não sofra um ataque de XSS".

```javascript
// a demo, reconstruída pela fala
form.addEventListener('submit', function (e) {
  e.preventDefault();
  div.innerHTML = textarea.value;   // vulnerável
}, false);
// texto digitado: <img src="x" onerror="document.body.innerHTML = ''">
```

## Precisões e tensões com a wiki

`⚠️` A skill lang-dynamic não cobre a API do DOM; a parte de segurança seria de tech-mentor-security (secundário nas tags). Da skill, `references/nodejs-integrations-api.md` (Input Sanitization) separa validar de sanitizar e usa `sanitize-html` para texto livre com HTML [skill: lang-dynamic]. Verificado no navegador embutido (Chrome 156, página em 127.0.0.1): `<script>` posto por `innerHTML` não executou; `<img src="x" onerror="...">` executou; `Element.prototype.setHTML` existe e, com `<h2 onclick><img onerror><script>`, deixou só `<h2>oi</h2>`.

1. **Por que o `<script>` não roda:** o HTML Standard marca scripts inseridos por `innerHTML` como "already started"; não é bloqueio de segurança do navegador, é regra do parser de fragmento `[external]`. Atributos de evento (`onerror`, `onload`), `<iframe srcdoc>` e `<svg onload>` não têm essa trava.
2. **"Validar" não basta, e o tratamento certo depende do destino.** Para mostrar texto, o certo é não interpretar: `textContent` ou `createTextNode` ([[wiki/concepts/criacao-de-elementos-dom]]). Para aceitar HTML, sanitizar com allowlist (DOMPurify; `setHTML` da Sanitizer API, presente no Chrome 156) em vez de procurar "script" e "evento", que é blocklist e cai por variações ([[wiki/concepts/xss]], seção do DVWA).
3. **Defesa em profundidade:** CSP sem `'unsafe-inline'` bloqueia o `onerror` inline mesmo se o HTML passar; Trusted Types força `innerHTML` a só aceitar valores tipados `[external]`.
4. **Classificação:** a demo é DOM-based (o dado vai do `textarea` ao `innerHTML` sem servidor); o caso do banco é stored XSS. A aula não nomeia os tipos.
5. **Sem contradição com a wiki.** Reforça [[wiki/concepts/confiar-no-frontend]]: o filtro no navegador é contornável, o do back-end é obrigatório.

## Entities

- [[wiki/entities/fernando-daciuk]]: instrutor.
- [[wiki/entities/javascript-ninja]]: o curso.
- [[wiki/entities/javascript]]: assunto.

## Concepts

- [[wiki/concepts/xss]]
- [[wiki/concepts/innerhtml]]
- [[wiki/concepts/validacao-de-entrada]]
- [[wiki/concepts/confiar-no-frontend]]
- [[wiki/concepts/eventos-inline-html]]
- [[wiki/concepts/eventos-de-formulario-e-teclado]]
- [[wiki/concepts/csp]]

## Open Questions

- **"um input e marginal"**, **"um data de até 5 de arquivo"** (o `textarea`?), **"Queria um pouco tipo texto [...] o local da JSD ele [...] aqui na Vivo, ou colocado"**, **"desse muitos bonitos"**: a montagem do HTML; literais.
- **"o tempo de Mitchel é removido daqui também, pois o limite"**, **"Like Show aqui uma foto ou outra como gatos"**: literais.
- **"vou colocar em teste, não, vou colocar um teste"**, **"vou votar aqui lá igual"**, **"um botão 10 fixo [...] como mudar a telas"**, **"na minha mente"**: literais.
- **"vou colocar a data de outra forma aqui no subtítulo. Formam uma pilha"**, **"foi pegadinha, peguei até que chego, então não sou demitido forma"**, **"o ponto em que Li se submete"** (o `addEventListener('submit')`?), **"antes de fotos"** (o `preventDefault`?): literais.
- **"colocar um chip no Barradão"**, **"Um veículo que deu aqui [...] isso de Farid"**, **"o técnico do moto textarea"**, **"de Fórmula, float left. Colocar de forma leve 50 por cento"**: literais.
- **"título um termo"**, **"se eu botar o fora"**, **"o guarda a Temer como o Raul"**, **"tal estilo HTML"**, **"exceto se eu colocar bem mais que uma imagem"**, **"imagens máquina"**, **"sem ficar com 100 pixels [...] era só trezentos"**: literais.
- **"Vai dar uma falta"**, **"não havendo um erro"** (havendo?), **"qualquer tipo disso. Clique aqui"**, **"um ministrinho"**, **"um i7 de algo escrito"**, **"lhe dar alguns exemplos"**: literais.
- **"o endereço simplesmente com um código HTML"**, **"quando eu era só ele não"**, **"não diminui"** (na div?), **"ele não fique"**: literais.
- **"deixe que a entrada seja você"**, **"Do próximo vídeo nós usei"**: literais.

## Raw quotes

- "Você nunca deve confiar no que o usuário vai entrar no seu site."
- "Ainda que você trate, não somente no front-end [...] trate no back-end também."
