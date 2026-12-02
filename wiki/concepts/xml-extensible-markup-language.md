---
type: concept
title: "XML (Extensible Markup Language)"
aliases: ["Extensible Markup Language", "XML data format"]
date_created: 2026-08-04
date_updated: 2026-12-02
source_count: 6
tags: [xml, formato-de-dados, interoperabilidade, legado, serializacao]
skill: tech-mentor-backend
status: stub
---

# XML (Extensible Markup Language)

Formato de dados estruturado, validável e independente de plataforma, tornado recomendação oficial do [[wiki/entities/w3c]] em 1998, coordenado por Jon Bosak (Sun). Nasceu como alternativa mais simples ao SGML, preservando a capacidade de representar documentos estruturados sem toda a complexidade do padrão original. Resolvia o mesmo problema de fundo que motivou o [[wiki/concepts/soap|SOAP]]: sistemas de fornecedores diferentes precisavam trocar dados de forma padronizada e validável.

> Nota de desambiguação: esta página trata do formato de dados XML. Para a técnica de usar tags XML para estruturar prompts de IA, ver [[wiki/concepts/xml-markdown-prompts]] — mesma sintaxe, domínio de aplicação completamente diferente.

## Auge (fim dos anos 1990 – anos 2000)

XML virou a espinha dorsal de praticamente toda a tecnologia corporativa do período: formato de mensagem do [[wiki/concepts/soap]], `pom.xml` no Maven, `build.xml` no Ant, além de um ecossistema de manipulação e validação (JAXB, DOM, SAX, XSD, XSLT) e de padrões industriais de troca de dados.

## Declínio nas APIs web

Com o crescimento das aplicações web (Ajax) e mobile, JSON passou a dominar por ser mais compacto, mais fácil de manipular em JavaScript e mais barato de serializar/deserializar. Esse deslocamento afetou principalmente APIs públicas voltadas a aplicações web — não o uso corporativo/documental do formato.

## Onde continua essencial

Documentos do Microsoft Office, projetos Java, arquivos de configuração, nota fiscal eletrônica e diversos padrões internacionais de troca de dados. Continua sendo a escolha natural sempre que padronização, validação de schema e interoperabilidade entre sistemas heterogêneos são requisitos centrais — não apenas um detalhe de serialização.

Em [[wiki/sources/frontpush-json-parse-stringify-comunicacao-front-back]], o JSON é chamado de "linguagem de marcação, de objetos". A marcação é a do XML e do HTML (tags que anotam texto); o JSON é formato de dados. Na [[wiki/sources/frontpush-arrays-e-iteracoes-foreach-map-javascript|aula 07]] os dois apareciam como alternativas vindas do back-end.

## No JavaScript Ninja, semana 28 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-introducao-ao-ajax]], o XML do nome Ajax é histórico: "a ideia do Ajax se iniciou com o XML", mas a resposta pode ser qualquer formato. Em [[wiki/sources/javascript-ninja-ajax-parte-3-responsetext-json-e-responsexml]], um `data/data.xml` com declaração e uma tag volta pronto em `ajax.responseXML` como `document`, manipulável "mais ou menos como você manipula o HTML"; com JSON, `responseXML` é `null`. "Dificilmente você vai utilizar para manipular especificamente XML." `[external]` Quem decide é o `Content-Type` da resposta, não a declaração `<?xml ?>`.

## Key Sources

- [[wiki/sources/tecnologias-hype-passado-soap-xml-esb-jquery-cobol]]

## SVG é um documento XML (FrontPUSH, propriedades SVG aula 01)

Em [[wiki/sources/frontpush-propriedades-svg-introducao-o-que-e-por-que-usar]]: o SVG "é literalmente código, é um documento XML", e XML é "uma linguagem de marcação, assim como o PHP". Precisão: PHP não é de marcação; o par é o HTML (lapso ou ASR). Inline no HTML5, o SVG dispensa o prólogo `<?xml ?>` e o namespace é implícito.

## Key sources (adição 2026-10-14)
- [[wiki/sources/historia-do-front-end-akita-ep4]] — XML/XHTML e o abuso do XML como linguagem (ColdFusion, JSP)
- [[wiki/sources/frontpush-json-parse-stringify-comunicacao-front-back]]: FrontPUSH, JavaScript aula 11: JSON chamado de "marcação" (é formato de dados)
- [[wiki/sources/frontpush-propriedades-svg-introducao-o-que-e-por-que-usar]]: FrontPUSH, mini curso de CSS Animations, propriedades SVG aula 01: SVG como documento XML; "assim como o PHP" (lapso)
- [[wiki/sources/javascript-ninja-introducao-ao-ajax]]: JavaScript Ninja, semana 28, vídeo 01: Ajax, os três passos do XHR e a aba Network
- [[wiki/sources/javascript-ninja-ajax-parte-3-responsetext-json-e-responsexml]]: JavaScript Ninja, semana 28, vídeo 03: isRequestOk, responseText com JSON.parse e responseXML
