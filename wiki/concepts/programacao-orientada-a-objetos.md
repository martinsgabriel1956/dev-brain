---
type: concept
title: "Programação Orientada a Objetos"
aliases: ["POO", "OOP", "object-oriented programming", "orientação a objetos"]
date_created: 2026-11-03
date_updated: 2026-12-17
source_count: 18
tags: [poo, oop, paradigma, historia-do-software, encapsulamento, polimorfismo, heranca, java]
skill: tech-mentor-backend
status: draft
---

# Programação Orientada a Objetos

## TL;DR

Paradigma que junta dados e o comportamento relacionado a eles numa mesma abstração. Segundo [[wiki/sources/onde-foi-parar-programacao-orientada-a-objetos-bernardo-lobato]], dominou a indústria nas décadas de 1990 e 2000 e hoje perdeu centralidade: continua boa para modelar domínio dentro de um serviço, mas não organiza mais o sistema inteiro.

## Origem

- **Simula** (Dahl e Nygaard, Norwegian Computing Center): introduziu classes, objetos e herança. [external] [Wikipedia](https://en.wikipedia.org/wiki/Simula)
- **[[wiki/entities/alan-kay|Alan Kay]] e Smalltalk** (Xerox, anos 70): objetos com estado próprio que se comunicam por mensagens.

As duas linhagens não coincidem. Kay define POO por mensagens, ocultação de estado e *late binding*, e deixou herança de fora como recurso embutido. [external] [e-mail de 2003](https://userpage.fu-berlin.de/~ram/pub/pub_jf47ht81Ht/doc_kay_oop_en) O ensino popular fixou outra lista: classes, objetos, herança, encapsulamento e polimorfismo.

## O que ela tentava resolver

Na leitura de [[wiki/sources/onde-foi-parar-programacao-orientada-a-objetos-bernardo-lobato]], a pressão vinha de sistemas corporativos maiores, com mais pessoas no mesmo código, e do custo crescente de mudar uma parte ligada a todas as outras ([[wiki/concepts/acoplamento]]). Os mecanismos:

| Mecanismo | Papel |
|---|---|
| [[wiki/concepts/encapsulamento]] | Esconder detalhes internos |
| [[wiki/concepts/abstracao]] | Expor os conceitos do domínio, não a implementação |
| [[wiki/concepts/polimorfismo]] | Desacoplar quem usa da implementação concreta |
| Composição | Montar estruturas complexas com partes menores |
| Herança | Reutilizar e especializar; papel depois questionado em [[wiki/concepts/heranca-vs-composicao]] |

## "Desceu um degrau"

Tese de [[wiki/entities/bernardo-lobato|Bernardo Lobato]], sem dados que a meçam: com [[wiki/concepts/arquitetura-distribuida]] e [[wiki/concepts/microsservicos]], as abstrações de topo passaram a ser serviços, contratos, eventos e filas. A POO fica dentro de cada serviço. Parte dela também foi absorvida por frameworks, como [[wiki/concepts/dependency-injection]] no Spring e no NestJS.

Onde segue fazendo sentido: estado, comportamento, invariantes, relações e responsabilidades dentro de um domínio, inclusive em [[wiki/concepts/ddd]] e na [[wiki/concepts/modelagem-orientada-a-objetos]].

Questionamentos abertos estão em [[wiki/sources/onde-foi-parar-programacao-orientada-a-objetos-bernardo-lobato]]: a visão de Kay lembra serviços que trocam mensagens, e o polimorfismo pode ter saído da conversa sem sair da prática.

Ver também [[wiki/concepts/programacao-procedural]], [[wiki/concepts/programacao-funcional]], [[wiki/concepts/design-patterns]] e [[wiki/concepts/objeto-vs-estrutura-de-dados]].

Em [[wiki/sources/frontpush-variaveis-tipos-de-dados-operadores-javascript]], um objeto JavaScript é "basicamente uma classe gigante, uma caixa muito grande" com variáveis e funções (`console` é a caixa, `.log` a função). Objeto é instância, conjunto de propriedades; classe é o molde, e em JS `class` é sintaxe sobre protótipos.

Em [[wiki/sources/frontpush-functions-e-arrow-functions-javascript]], a distinção sai certa: "console é um objeto em que quando eu aperto o ponto, eu tenho como acessar tanto os métodos, que são as funções, tanto as propriedades" (`log` é método, `memory` propriedade).

## No FrontPUSH, módulo de JavaScript, aula 05 (Násser)

Em [[wiki/sources/frontpush-objetos-javascript-atributos-metodos-this]], a orientação a objetos é apresentada como abstração do mundo real: a caneta tem características (cor, comprimento, ponta) e funções (rabiscar, traço fino ou grosso), que viram atributos e métodos. A aula fica em objetos literais; a pergunta "está muito fixo" é respondida com mutação, quando a resposta de OO seria um molde (`class` ou função fábrica) para criar vários retângulos ([[wiki/concepts/objetos-javascript]]).

Em [[wiki/sources/frontpush-ajax-xmlhttprequest-open-send-readystate]], a primeira classe do FrontPUSH: `new XMLHttpRequest()`. "Uma classe [...] tem um conceito muito parecido com um objeto [...] quando você instancia ela em alguma variável, automaticamente essa variável vira um objeto [...] que herda todas essas propriedades." Em JavaScript a herança é por protótipo, e `new` chama um construtor ([[wiki/concepts/xmlhttprequest]]).

Em [[wiki/sources/frontpush-promises-resolve-reject-then-catch]], `new Promise(...)` é a segunda "classe" do curso: "eu estou instanciando uma classe, porque eu tenho new". Ele insiste que entender objetos é chave para "uma função dentro da outra, com instanciamento de classes".

## No JavaScript Ninja, aula 01 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-variaveis-e-tipos-de-dados]], o objeto JavaScript é explicado pela OO: "se você já trabalhou com uma linguagem orientada a objetos, você sabe que um objeto, ele tem propriedades e métodos". O exemplo (`pessoa` com `altura` e `peso`) é objeto literal, sem classe.

## No JavaScript Ninja, semana 3, vídeo 01 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-tipos-de-dados-e-objetos]], JavaScript aparece como linguagem orientada a objetos em que "tudo [...] a gente vai fazer [...] em cima de objetos", comparados aos "da vida real". `[external]` A OO do JavaScript é por protótipo e convive com o estilo funcional; os objetos da aula são literais, sem classe.

## No JavaScript Ninja, semana 12, vídeo 01 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-criacao-de-objetos]], "herança" aparece pela primeira vez no curso, como encadeamento de protótipos: Array, RegExp e String herdam de `Object.prototype` ([[wiki/concepts/prototipos-javascript]]). `[external]` É delegação na leitura, não cópia de classe.

## No JavaScript Ninja, semana 12, vídeo 02 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-object-create]], a herança vira "objeto pai" e "objeto filho": o filho vê o que o pai tem e muda, sem afetá-lo. `[external]` Sem classe: herda-se direto de um objeto vivo, via [[wiki/concepts/prototipos-javascript|protótipo]].

## OO segundo Martin: controle de dependências

Em *Clean Architecture* (cap. 5), recontado em [[wiki/sources/arquitetura-limpa-otavio-lemos-aula-9-programacao-orientada-a-objetos]], nenhuma das definições usuais se sustenta como exclusiva: "dados mais funções" é mecanismo, "modelar o mundo real" é vago, e encapsulamento e herança já existiam em C. O que a OO trouxe foi o [[wiki/concepts/polimorfismo]] seguro, que permite inverter qualquer dependência de código-fonte por uma interface ([[wiki/concepts/dependency-inversion-principle]]) e transformar UI e banco em [[wiki/concepts/arquitetura-de-plugins|plugins]]. Isso responde, de outro ângulo, à tese de que a OO perdeu o papel de organizar o sistema: para Martin, esse papel é justamente o arquitetural.

## Ousterhout: os mecanismos não garantem o design (cap. 19)

A 19.1 de [[wiki/sources/filosofia-do-design-de-software-cap-19-tendencias-de-software]] reconhece classes, herança e membros privados como ideias importantes, que ajudam se usadas com cuidado: `private` impede dependências externas, herança de interface reaproveita conhecimento. Mas herança de implementação acopla a hierarquia ([[wiki/concepts/heranca-vs-composicao]]), e classes rasas, de interface complexa ou com estado acessível de fora continuam complexas com ou sem POO.

## Em Java (Nelio Alves, cap. 03)

Java foi revolução no mercado corporativo por ser "totalmente orientada a objetos"; a classe é "a unidade lógica básica de um programa orientado a objetos", e todo código fica dentro de classes ([[wiki/sources/curso-java-completo-cap-03-03-historico-e-edicoes-de-java]], [[wiki/sources/curso-java-completo-cap-03-05-estrutura-de-uma-aplicacao-java]]). Precisões: Java tem tipos primitivos e métodos `static`, por isso não é OO "pura" como Smalltalk; e desde o Java 25 um arquivo compacto dispensa a declaração de classe ([[wiki/concepts/metodo-main-java]]) `[external]`.

## O que fica de fora da OOP, para Yegor Bugayenko

[[wiki/entities/yegor-bugayenko]], apoiado em *Object Thinking* (David West), defende uma definição estrita: em [[wiki/sources/traits-e-mixins-nao-sao-oop-yegor-bugayenko]], traits e [[wiki/concepts/mixin-oop|mixins]] ficam de fora, junto com [[wiki/concepts/classe-utilitaria|classes utilitárias]], getters, DTOs e anotações. O critério é o objeto não ter seu interior lido nem seu comportamento espalhado. É uma posição minoritária e polêmica, útil como contraste à OOP de mercado.

## As sete virtudes (Yegor, 2014)

[[wiki/sources/sete-virtudes-de-um-bom-objeto-yegor-bugayenko]] é a versão afirmativa da seção acima: o que um bom objeto deve ser, em sete regras, com avaliação em [[wiki/concepts/objetos-elegantes]]. A primeira, "existe na vida real", é justamente a definição de OO que Martin descarta por vaga. O autor também rejeita a classe como molde: ela seria a criadora ativa dos objetos.

## Key sources

- [[wiki/sources/onde-foi-parar-programacao-orientada-a-objetos-bernardo-lobato]] — história do paradigma e tese de que ele mudou de lugar na arquitetura
- [[wiki/sources/frontpush-variaveis-tipos-de-dados-operadores-javascript]]: FrontPUSH, JavaScript aula 02: objeto como "classe gigante" (impreciso)
- [[wiki/sources/frontpush-functions-e-arrow-functions-javascript]]: FrontPUSH, JavaScript aula 04: método × propriedade no console
- [[wiki/sources/frontpush-objetos-javascript-atributos-metodos-this]]: FrontPUSH, JavaScript aula 05: caneta como objeto, atributos e métodos
- [[wiki/sources/frontpush-ajax-xmlhttprequest-open-send-readystate]]: FrontPUSH, JavaScript aula 14: classe e instância com XMLHttpRequest
- [[wiki/sources/frontpush-promises-resolve-reject-then-catch]]: FrontPUSH, JavaScript aula 15: Promise como classe instanciada
- [[wiki/sources/javascript-ninja-variaveis-e-tipos-de-dados]]: JavaScript Ninja, aula 01: objeto com propriedades e métodos, exemplo pessoa
- [[wiki/sources/javascript-ninja-tipos-de-dados-e-objetos]]: JavaScript Ninja, semana 3, vídeo 01: "tudo em cima de objetos", objetos da vida real
- [[wiki/sources/javascript-ninja-criacao-de-objetos]]: JavaScript Ninja, semana 12, vídeo 01: herança como encadeamento de protótipos
- [[wiki/sources/javascript-ninja-object-create]]: JavaScript Ninja, semana 12, vídeo 02: herança pai/filho entre objetos, sem classe
- [[wiki/sources/arquitetura-limpa-otavio-lemos-aula-5-breve-historia-da-computacao]]: Simula (Dahl e Nygaard) e Smalltalk (Alan Kay) na linha do tempo
- [[wiki/sources/arquitetura-limpa-otavio-lemos-aula-6-overview-dos-paradigmas-de-programacao]]: disciplina sobre o desvio de controle indireto
- [[wiki/sources/arquitetura-limpa-otavio-lemos-aula-9-programacao-orientada-a-objetos]]: três definições testadas e descartadas; o que sobra é polimorfismo seguro e inversão de dependência
- [[wiki/sources/filosofia-do-design-de-software-cap-19-tendencias-de-software]] — 19.1: POO ajuda mas não garante bom design; herança de implementação com cautela
- [[wiki/sources/curso-java-completo-cap-03-03-historico-e-edicoes-de-java]]: Java "totalmente orientada a objetos" (precisão)
- [[wiki/sources/curso-java-completo-cap-03-05-estrutura-de-uma-aplicacao-java]]: classe como unidade lógica básica
- [[wiki/sources/traits-e-mixins-nao-sao-oop-yegor-bugayenko]] — traits e mixins excluídos de uma definição estrita de OOP
- [[wiki/sources/sete-virtudes-de-um-bom-objeto-yegor-bugayenko]] — sete regras para um bom objeto; classe como criadora, não molde
