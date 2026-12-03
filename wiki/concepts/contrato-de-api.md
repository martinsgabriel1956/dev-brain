---
type: concept
title: "Contrato de API"
aliases: ["API contract", "contrato de interface", "interface contract"]
date_created: 2026-07-09
date_updated: 2026-12-03
source_count: 11
tags: [api, contrato, backend, arquitetura, desacoplamento]
skill: tech-mentor-backend
status: stub
---

# Contrato de API

A API é um contrato entre quem pede e quem responde. O consumidor (frontend, outro serviço) não precisa saber como a tabela do banco foi montada nem qual framework o servidor usa — só precisa saber qual rota chamar, quais dados mandar e qual resposta esperar.

## Por que importa

É o contrato estável que permite ao backend mudar por dentro sem quebrar quem consome:

- Trocar o banco de dados
- Dividir um serviço em vários
- Mudar a regra interna de processamento

Enquanto o contrato não muda, o cliente continua funcionando. Um contrato bem feito deixa claro **o que pode entrar**, **o que pode sair**, e **como o sistema se comporta quando algo dá errado**.

## Origem: "API" nasceu sem rede

O sentido de "API" como contrato entre dois sistemas via rede é o estágio mais recente de uma ideia mais antiga. Segundo [[wiki/sources/historia-e-evolucao-das-apis-bernardo-lobato]], nos anos 60-70 "API" significava uma coleção de rotinas e bibliotecas **locais**, expostas pelo sistema operacional de um [[wiki/concepts/mainframe]] ([[wiki/entities/ibm]] System/360) — o desenvolvedor chamava uma função do SO em vez de escrever na mão o acesso a disco. Nos anos 70, o [[wiki/concepts/unix]] consolidou a "chamada de sistema" como uma API padronizada entre programa e kernel — sem rede, sem internet, mas já com a essência do contrato: uma interface bem definida e do menor tamanho possível. Só nos anos 90-2000 (CORBA/RMI, depois [[wiki/concepts/soap]] e REST) o contrato de API passa a atravessar a rede.

## Contrato Levado ao Extremo Formal: WSDL no SOAP

[[wiki/concepts/soap]] representa o ponto mais rígido do espectro de formalidade de contrato: WSDL (Web Services Description Language) descreve operações, tipos e formato de mensagem de forma máquina-legível, permitindo gerar clientes e servidores automaticamente a partir do contrato. É o oposto do contrato informal e implícito comum em APIs REST simples — a rigidez existe porque setores como bancos e seguradoras precisam de garantias formais (segurança, transação distribuída) que um contrato JSON solto não oferece por padrão.

## Relação com outros conceitos

- [[wiki/concepts/requisicao-resposta]] — o contrato formaliza o formato dessas mensagens
- [[wiki/concepts/validacao-de-entrada]] — o contrato define o que é uma entrada válida; a validação garante em runtime
- [[wiki/concepts/entrevista-system-design]] — modelar endpoints, request/response e protocolo (HTTP vs. gRPC) é etapa avaliada em entrevista de arquitetura
- [[wiki/concepts/must-ignore-pattern]] — técnica de extensibilidade de schema para evoluir um contrato sem quebrar consumidores existentes
- [[wiki/concepts/contract-testing]] — como verificar automaticamente que um contrato continua sendo respeitado
- Ver também tratamento mais aprofundado de versionamento e breaking changes em `references/api-versioning-lifecycle.md` (tech-mentor-backend)
- [[wiki/sources/email-address]] — RFC 5322/5321 como exemplo de contrato de sintaxe formal entre sistemas fora do domínio de HTTP/REST: spec rígida (limites de octetos, LDH) coexistindo com desvios de implementação toleráveis (case-insensitivity de fato, apesar da RFC permitir case-sensitivity)
- [[wiki/sources/historia-e-evolucao-das-apis-bernardo-lobato]] — origem pré-rede do termo "API" (rotina local de sistema operacional, anos 60-70) até virar contrato de rede

Em [[wiki/sources/frontpush-api-e-protocolo-http-metodos-get-post-put-delete]], a API é acessada "por meio de regrinhas, por meio de documentos que têm uma padronização": a URL tem que estar "bem de acordo com a documentação daquela API". Isso é o contrato. A aula diz que ela "reflete o banco de dados"; o contrato deveria esconder o schema ([[wiki/concepts/api]]).

## No JavaScript Ninja, semana 32 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-ajax-post-cadastro-em-memoria]], "independente da linguagem de back-end [...] você consegue manter o mesmo front-end", desde que o back-end mantenha "esse modelo de sempre responder uma rota e sempre devolver um JSON". É o contrato (rotas, verbos, formato, status) que permite a troca.

## Key sources

- [[wiki/sources/10-conceitos-fundamentais-backend]]
- [[wiki/sources/5-dicas-entrevistas-lousa-branca-system-design]]
- [[wiki/sources/consumer-driven-contracts-martin-fowler]] — Must Ignore pattern e o modelo Provider/Consumer/Consumer-Driven Contract
- [[wiki/sources/anatomia-entrevista-system-design-bigtech]] — contraste entre API trivial (`POST /urls`) e API que exige multipart upload, autenticação e presigned URL (upload de vídeo) como demonstração de repertório real de design de API
- [[wiki/sources/system-design-entrevista-cinema-draw-io]] — endpoints nomeados sem detalhamento de request/response (`/search`, `GET assentos`, `POST commit assento`) como ponto de partida aceitável num rascunho de entrevista; APIs externas de domínio específico (seatmap, pagamentos) mantidas fora do contrato do sistema principal por conta própria
- [[wiki/sources/email-address]] — RFC 5322/5321 como contrato de sintaxe formal, análogo à ideia central deste conceito num domínio fora de HTTP/REST
- [[wiki/sources/tecnologias-hype-passado-soap-xml-esb-jquery-cobol]] — WSDL/SOAP como o extremo de formalidade e rigidez de contrato, em contraste com o contrato mais leve típico de REST
- [[wiki/sources/monolito-modular-transicao-mvp-empresa-madura]] — "contrato" como interface in-process entre módulos de um [[wiki/concepts/monolito-modular]] (analogia getters/setters), não HTTP — mesma ideia de expor input/output e esconder internals
- [[wiki/sources/frontpush-api-e-protocolo-http-metodos-get-post-put-delete]]: FrontPUSH, JavaScript aula 13: documentação como regra de acesso
- [[wiki/sources/frontpush-spa-metodos-tradicional-vs-spa-json-api-multiplos-clientes]]: FrontPUSH, React aula 04: o back-end "vai fornecer meio que uma documentação" dos endpoints
- [[wiki/sources/javascript-ninja-ajax-post-cadastro-em-memoria]]: JavaScript Ninja, semana 32, vídeo 06: users.push em memória, cadastro duplicado e desafio 32
