---
type: concept
title: "Herança vs. Composição"
aliases: ["composição sobre herança", "acoplamento por herança"]
date_created: 2026-10-05
date_updated: 2026-12-02
source_count: 4
tags: [heranca, composicao, oop, acoplamento, testes]
skill: tech-mentor-testing
status: draft
---

# Herança vs. Composição

Segundo [[wiki/sources/tres-tipos-de-acoplamento-que-impedem-teste-unitario-andre-casciotti]], herdar de uma `BaseService` só para reaproveitar `ChamarApi` (HTTP) é um **acoplamento por herança**: todo filho depende do que o pai faz e o teste não consegue trocar o método herdado, então o `HttpClient` real é chamado. Parece elegante (sem duplicação), mas mistura contexto de negócio com tecnologia.

**Alternativa:** uma classe de infraestrutura (outra camada) com interface, **injetada** na service — composição + [[wiki/concepts/dependency-injection]]; no teste usa-se mock.

Não é proibir herança: usar **dentro do mesmo contexto** (negócio com negócio). O autor atribui o excesso ao legado cultural do .NET (herança "superestimada" após ASP/VB6) e diz que atinge também devs novos. O mesmo risco existe para qualquer herança que carregue I/O.

Ver [[wiki/concepts/acoplamento-que-impede-teste-unitario]], [[wiki/concepts/go-oop-composicao]] (composição em Go) e [[wiki/concepts/acoplamento]].

## Herança na história da POO

[[wiki/sources/onde-foi-parar-programacao-orientada-a-objetos-bernardo-lobato]] trata a herança como conceito que perdeu relevância com o amadurecimento do paradigma, citando a recomendação da [[wiki/entities/gang-of-four|Gang of Four]] de preferir composição. [external] [[wiki/entities/alan-kay|Alan Kay]] também a deixou de fora como recurso embutido, em [e-mail de 2003](https://userpage.fu-berlin.de/~ram/pub/pub_jf47ht81Ht/doc_kay_oop_en): a desconfiança é quase tão antiga quanto o termo.

## No JavaScript Ninja, semana 12, vídeo 02 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-object-create]], herança no estilo do JavaScript: sem classe, `Object.create(pai)` liga um objeto a outro, e mudar o pai muda o que os filhos leem. É o acoplamento da herança em escala de objeto ([[wiki/concepts/prototipos-javascript]]).

## Key sources

- [[wiki/sources/tres-tipos-de-acoplamento-que-impedem-teste-unitario-andre-casciotti]]
- [[wiki/sources/onde-foi-parar-programacao-orientada-a-objetos-bernardo-lobato]] — herança como conceito que perdeu relevância com o amadurecimento da POO
- [[wiki/sources/javascript-ninja-object-create]]: JavaScript Ninja, semana 12, vídeo 02: herança prototípica com Object.create
- [[wiki/sources/arquitetura-limpa-otavio-lemos-aula-9-programacao-orientada-a-objetos]]: herança em C por cast (NamedPoint superconjunto de Point), o mesmo truque do C++
