---
type: concept
title: "Herança vs. Composição"
aliases: ["composição sobre herança", "acoplamento por herança"]
date_created: 2026-10-05
date_updated: 2026-12-17
source_count: 8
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

## Herança de interface × herança de implementação (Ousterhout, cap. 19)

A 19.1 de [[wiki/sources/filosofia-do-design-de-software-cap-19-tendencias-de-software]] separa as duas. **Herança de interface** (o pai só define assinaturas) é alavanca: a mesma interface serve a vários problemas, e quanto mais implementações, mais profunda ela fica ([[wiki/concepts/modulo-profundo]]). **Herança de implementação** (o pai também implementa) evita duplicação e reduz a amplificação de mudanças, mas as variáveis de instância compartilhadas vazam informação pela hierarquia: quem muda o pai olha as filhas, quem sobrescreve olha o pai. Remédio, em ordem: composição com pequenas classes auxiliares; se não der, variáveis do pai geridas só por métodos do pai, com as filhas lendo ou chamando esses métodos ([[wiki/concepts/ocultamento-de-informacao]] dentro da hierarquia). `[external]` É o problema da classe base frágil; o GoF já recomendava favorecer composição (1994).

## Quadrado não é retângulo em OO (Martin, cap. 9)

Em [[wiki/sources/arquitetura-limpa-otavio-lemos-aula-14-liskov-substitution-principle]]: na matemática, um quadrado é um retângulo; em OO, `Square extends Rectangle` viola o [[wiki/concepts/liskov-substitution-principle|LSP]], porque altura e largura do retângulo mudam de forma independente e as do quadrado não. "É um" taxonômico não garante subtipo comportamental.

## Mixin como herança disfarçada (Yegor Bugayenko)

[[wiki/concepts/mixin-oop|Mixins]] parecem composição (montar a classe com módulos), mas o mecanismo é herança de implementação: o módulo entra na cadeia de ancestrais, sobrescreve métodos e chama `super`. [[wiki/sources/traits-e-mixins-nao-sao-oop-yegor-bugayenko]] propõe trocar por [[wiki/concepts/decorator-pattern|decoradores]], composição de fato, em que cada objeto só usa a interface do outro. A leitura de que mixin é herança é desta wiki, não do post, que fala só em encapsulamento.

## Final ou abstrata (Yegor, 2014)

[[wiki/sources/sete-virtudes-de-um-bom-objeto-yegor-bugayenko]] leva a preferência por composição para a declaração da classe: ou `final`, e só se estende por [[wiki/concepts/decorator-pattern|decorador]], ou `abstract`, com os pontos de extensão marcados. O argumento é o da classe base frágil citada acima: sobrescrever um método muda todos os métodos do pai que o chamam. Detalhes, com Bloch, Fowler, Kotlin e `sealed`, em [[wiki/concepts/classe-final-ou-abstrata]].

## Key sources

- [[wiki/sources/tres-tipos-de-acoplamento-que-impedem-teste-unitario-andre-casciotti]]
- [[wiki/sources/onde-foi-parar-programacao-orientada-a-objetos-bernardo-lobato]] — herança como conceito que perdeu relevância com o amadurecimento da POO
- [[wiki/sources/javascript-ninja-object-create]]: JavaScript Ninja, semana 12, vídeo 02: herança prototípica com Object.create
- [[wiki/sources/arquitetura-limpa-otavio-lemos-aula-9-programacao-orientada-a-objetos]]: herança em C por cast (NamedPoint superconjunto de Point), o mesmo truque do C++
- [[wiki/sources/filosofia-do-design-de-software-cap-19-tendencias-de-software]] — 19.1: herança de interface como alavanca, herança de implementação como vazamento, composição com classes auxiliares
- [[wiki/sources/arquitetura-limpa-otavio-lemos-aula-14-liskov-substitution-principle]]: aula 14: quadrado e retângulo como herança que viola o LSP
- [[wiki/sources/traits-e-mixins-nao-sao-oop-yegor-bugayenko]] — mixins vs. decoradores componíveis
- [[wiki/sources/sete-virtudes-de-um-bom-objeto-yegor-bugayenko]] — sobrescrever injeta código no pai; final + decorador
