---
type: concept
title: "Atributos × propriedades no DOM (getAttribute, setAttribute, className)"
aliases: ["getAttribute", "setAttribute", "hasAttribute", "hasAttributes", "removeAttribute", "className", "atributo HTML", "propriedade DOM", "attribute vs property", "reflexão de atributos", "defaultValue"]
date_created: 2026-12-02
date_updated: 2026-12-03
source_count: 3
tags: [javascript, dom, atributos, getattribute, setattribute, classname, getter, setter, es5]
skill: lang-dynamic
status: stub
---

# Atributos × propriedades no DOM

O **atributo** está na marcação (`<input value="padrao">`) e é sempre string. A **propriedade** está no objeto JavaScript do elemento (`input.value`) e pode ter outro tipo e outro valor. Para a maioria dos atributos padrão, a propriedade *reflete* o atributo: ler uma lê o outro, escrever uma escreve o outro. `[external]` https://developer.mozilla.org/en-US/docs/Web/API/Element/getAttribute

## Métodos de atributo

| Método | Devolve |
|---|---|
| `el.getAttribute(nome)` | string, ou `null` se não existe |
| `el.setAttribute(nome, valor)` | nada; cria ou sobrescreve, convertendo o valor para string |
| `el.hasAttribute(nome)` | booleano |
| `el.hasAttributes()` | booleano: tem algum atributo |
| `el.removeAttribute(nome)` | nada |

Servem para qualquer atributo, inclusive os inventados e os [[wiki/concepts/atributos-data-html|data-*]], e usam o nome como no HTML (`'class'`, `'for'`).

## Onde propriedade e atributo divergem

- **Nomes:** `class` → `className` (ou [[wiki/concepts/classlist-javascript|classList]]); `for` → `htmlFor`. Vêm do tempo em que palavra reservada não podia ser nome de propriedade (ES3).
- **Estado atual × valor inicial:** depois de digitar, `input.value` muda e `getAttribute('value')` não; o atributo fica em `input.defaultValue`. O mesmo vale para `checked` × `defaultChecked`.
- **Valor normalizado:** `a.href` é a URL absoluta; `getAttribute('href')` é o texto escrito.
- **Tipo:** propriedades booleanas (`disabled`, `checked`) são `true`/`false`; o atributo é presença ou ausência.

Verificado no Chrome 156: `input.value` `"digitado"` × `getAttribute('value')` `"padrao"`; `a.href` `http://127.0.0.1:8765/x` × `getAttribute('href')` `/x`; `getAttribute` de atributo ausente `null`; `setAttribute('data-number', 1)` lido como `"1"` ([[wiki/sources/javascript-ninja-dom-atributos]]).

## Getter e setter

As propriedades refletidas são [[wiki/concepts/getter-e-setter-javascript|getters e setters]] no protótipo do elemento: `main.className = 'ross'` passa pelo setter e reescreve o atributo `class` inteiro.

## String sempre

O que sai de `getAttribute` (e de `dataset`) é string: `'1' + '2'` concatena. Converter antes de somar, com `+valor`, `Number(valor)`, `parseFloat(valor)` ou `parseInt(valor, 10)` ([[wiki/concepts/operadores-unarios-javascript]]).

## No JavaScript Ninja, semana 26 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-dom-atributos]]: atributos padrão como propriedades, `className` "porque a palavra-chave class é [...] reservado", getters e setters, `getAttribute('data-js')` "retorna sempre string", soma com `parseFloat` e `parseInt(_, 10)`, e `setAttribute` criando `data-js2`. Em [[wiki/sources/javascript-ninja-dom-propriedades-de-no-parte-2]], `hasAttribute('class')` e `hasAttributes()`, com o prefixo `has` como convenção de nome de booleano.

## No JavaScript Ninja, semana 30 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-closure-e-manipulacao-de-css]], `div.setAttribute('style', 'width: 100px; ...')` é a alternativa a `div.style.width`: "vai aceitar essa string aqui como estilo". `[external]` O atributo `style` e a propriedade `style` são a mesma coisa vista de dois lados: setar o atributo substitui todas as declarações inline; a propriedade mexe numa só.

## Key sources

- [[wiki/sources/javascript-ninja-dom-atributos]]: JavaScript Ninja, semana 26, vídeo 06: className, getAttribute, setAttribute, conversão de string
- [[wiki/sources/javascript-ninja-dom-propriedades-de-no-parte-2]]: JavaScript Ninja, semana 26, vídeo 03: hasAttribute e hasAttributes
- [[wiki/sources/javascript-ninja-closure-e-manipulacao-de-css]]: JavaScript Ninja, semana 30, vídeo 01: setAttribute('style') × element.style
