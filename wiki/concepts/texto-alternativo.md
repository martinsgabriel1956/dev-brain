---
type: concept
title: "Texto alternativo (alt text)"
aliases: ["alt text", "atributo alt", "alt", "texto alternativo de imagem", "descrição de imagem"]
date_created: 2026-11-13
date_updated: 2026-12-04
source_count: 7
tags: [acessibilidade, a11y, alt-text, imagens, ilustracoes, html, leitor-de-tela, wcag]
skill: ux-ui-mentor
status: stub
---

# Texto alternativo

Descrição textual de uma imagem, lida por leitores de tela e exibida quando a imagem não carrega. "Seja acessível, ou seja, sempre coloque um texto alternativo para poder descrever a sua imagem", diz [[wiki/entities/nasser|Násser]], citando as diretrizes do [[wiki/entities/material-design]] ([[wiki/sources/imagens-e-ilustracoes-ilustracoes-mascotes-consistencia-svg]]).

## Informativa x decorativa

O "sempre" precisa de uma ressalva:

- **Imagem informativa** (gráfico, foto de produto, ilustração que explica um passo): `alt` descreve o que ela comunica, não o que ela é.
- **Imagem decorativa** (só ambienta): `alt=""`, vazio mas presente. `[external]` Omitir o atributo não é opção: alguns leitores de tela leem o nome do arquivo. Se possível, use background de CSS (W3C WAI, https://www.w3.org/WAI/tutorials/images/decorative/).

`[skill: ux-ui-mentor]` Quem decide o que é decorativo é o designer, no handoff: "Imagem informativa: alt="Gráfico mostrando crescimento de 40% em março"; Imagem decorativa: alt="" (vazio, não omitido)". Checklist: "Imagens informativas têm descrição documentada para alt text".

## Ligações

- [[wiki/concepts/imagens-em-interfaces]]: "peso é acessibilidade" é a outra face da acessibilidade de imagens na série.
- [[wiki/concepts/ilustracoes-em-interfaces]]: ilustração de onboarding que só preenche a tela tende a ser decorativa.
- [[wiki/concepts/contraste]]: o outro critério de acessibilidade visto nas aulas.

## Textos invisíveis e text-to-speech

Em [[wiki/sources/acessibilidade-wcag-contraste-textos-invisiveis-kiss-patterns]], o slide diz: "Coloque textos e descrições em imagens: 'textos invisíveis'". Isso "ajuda quem tem deficiência visual a utilizar os recursos text-to-speech" dos celulares. É uma das quatro recomendações de [[wiki/concepts/acessibilidade]]; o critério correspondente é o 1.1.1 do [[wiki/concepts/wcag]] (nível A). A aula não faz a ressalva da imagem decorativa (`alt=""`) vista acima.

## Na NLW #2, dia 1 (Mayk Brito)

Em [[wiki/sources/nlw-2-dia-1-programacao-web-html-css-proffy]], o `alt` é "uma alternativa ao source que não existe": com o `src` quebrado aparece "maçã". E serve a leitores de tela: "já que ele não está conseguindo enxergar uma maçã, ele vai ler maçã". O logo do Proffy fica com `alt="logo"`.

## No PageSpeed (FrontPUSH, otimização aula 05)

Em [[wiki/sources/frontpush-google-pagespeed-core-web-vitals-acessibilidade-meta-tags]], o `alt` ("out" na legenda) é a descrição para quem "não consegue enxergar a imagem". Falta o caso da imagem decorativa, com `alt=""`.

## Decorativa, logo e foto de perfil (Rocketseat, aulas 02 e 03)

O critério 1.1.1 lista as exceções: inputs, fundo e decoração, arte sensorial e testes cuja descrição entregaria a resposta ([[wiki/sources/rocketseat-acessibilidade-01-anexo-documento-acessibilidade]]). Na aula 02, um círculo decorativo leva "uma alt vazia para a imagem para que ela seja completamente ignorada"; descrevê-lo "pode confundir a pessoa que usa tecnologias assistivas" ([[wiki/sources/rocketseat-acessibilidade-02-guidelines-de-acessibilidade]]).

A aula 03 ([[wiki/sources/rocketseat-acessibilidade-03-funcionalidades-da-web-acessivel]]) traz três casos:

- **Logo:** o rótulo é o que está escrito nela ("W3C", "Rocketseat"), sem "logo" ou "imagem de", porque o leitor já anuncia que é imagem.
- **Foto enviada pelo usuário:** o nome da pessoa não descreve a foto ("imagina se ele tivesse colocado uma foto de cachorrinho"). O Facebook usa `alt` gerado por IA ("pode ser uma imagem de uma pessoa").
- **Ressalva:** a aula oferece `alt` vazio para foto de conteúdo desconhecido. Isso só serve se a informação já estiver no texto ao lado; foto informativa sem descrição perde conteúdo.

## Key Sources

- [[wiki/sources/imagens-e-ilustracoes-ilustracoes-mascotes-consistencia-svg]] — "sempre coloque um texto alternativo"
- [[wiki/sources/acessibilidade-wcag-contraste-textos-invisiveis-kiss-patterns]] — "textos invisíveis" para o text-to-speech
- [[wiki/sources/nlw-2-dia-1-programacao-web-html-css-proffy]]: NLW #2, dia 1: alt como alternativa e para leitor de tela
- [[wiki/sources/frontpush-google-pagespeed-core-web-vitals-acessibilidade-meta-tags]]: FrontPUSH, otimização aula 05: `alt` no relatório
- [[wiki/sources/rocketseat-acessibilidade-01-anexo-documento-acessibilidade]]: Rocketseat, documento do Notion: 1.1.1 e suas exceções
- [[wiki/sources/rocketseat-acessibilidade-02-guidelines-de-acessibilidade]]: Rocketseat, aula 02: `alt` vazio em imagem decorativa
- [[wiki/sources/rocketseat-acessibilidade-03-funcionalidades-da-web-acessivel]]: Rocketseat, aula 03: logo sem redundância; `alt` por IA no Facebook
