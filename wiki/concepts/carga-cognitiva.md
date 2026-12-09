---
type: concept
title: "Carga Cognitiva"
aliases: []
date_created: 2026-09-22
date_updated: 2026-12-09
source_count: 20
tags: [carga-cognitiva]
skill: tech-mentor-leadership
status: stub
---

# Carga Cognitiva

Stub criado durante sweep de lint (links quebrados) a partir de referências em 1 página(s) da wiki — conteúdo completo pendente de ingest dedicado.

## Contexto das citações

- Em [[wiki/sources/por-que-devs-nao-terminam-projetos]]: **Cognitive load sem sistema**: sem roadmap e tracking, a memória de trabalho satura e gera burnout — ciência é chamada de Cognitive Load Theory. → [[wiki/concepts/carga-cognitiva]]

## Em interfaces

[[wiki/sources/principios-do-design-eixo-simetria-consistencia-simplicidade]] parte da mesma ideia: o ser humano tem um ponto focal e "consome pouca coisa" de cada vez, então a UI deve apresentar a informação aos poucos ([[wiki/concepts/simplicidade-visual]]). O contraexemplo é o ERP que mostra tudo numa tela e "não conduz para nada". `[skill: ux-ui-mentor]` A meta do designer é eliminar a carga extrínseca (ruído da interface), reduzir a intrínseca e potencializar a germane.

## Pendências

Página não nasceu de um ingest próprio; TL;DR acima é reconstruído apenas a partir do texto das páginas que a citam. Precisa de fonte dedicada para virar `draft`/`stable`.

## Ícones

Ícone simples reduz a carga cognitiva: a engrenagem é reconhecida sem leitura porque é um pattern aprendido, e tópicos com ícone ao lado são mais fáceis de ler que um bloco de texto. A metáfora complexa (duas pessoas e um coração para "amor"; computadores ligados para "internet") comunica, "porém ele não é simples" ([[wiki/sources/icones-parte-1-conceito-comunicacao-identidade-visual-familias]]). Ver [[wiki/concepts/icones-em-interfaces]].

## Ícone como resumo

Em [[wiki/sources/icones-parte-3-icones-do-frontpush-formas-geometricas-referencias]], a grade densa do curso vira cards com um ícone por módulo, "uma redução cognitiva"; e o ícone mostra só o objeto ("só o chapéuzinho") "para poder reduzir o máximo a carga cognitiva".

## Patterns como acessibilidade

Em [[wiki/sources/acessibilidade-wcag-contraste-textos-invisiveis-kiss-patterns]]: usar UX/UI patterns consagrados "reduz a carga cognitiva do usuário", porque algo "totalmente novo" obriga o usuário a "gastar tempo para poder aprender como é que utiliza a sua interface". `[skill: ux-ui-mentor]` A acessibilidade cognitiva (progressive disclosure, chunking, linguagem simples) beneficia todos em algum momento. Ver [[wiki/concepts/acessibilidade]].

## Parágrafo em tópicos

"Se o parágrafo está muito grande, procure deixar o parágrafo em tópicos": as vantagens do cartão do [[wiki/entities/nubank]] viram três itens curtos, porque "se você colocar só texto e estiver muito carregado na interface é capaz que ele não leia" ([[wiki/sources/wireframes-pratica-1-hero-page-map-frankenstein-referencias]]).

## Padrões que poupam o usuário e o designer

Na [[wiki/sources/frontpush-monetizacao-freelancer-como-ganhar-dinheiro-erros-e-principais-pontos|aula 02 do módulo Monetização e Freelancer]], [[wiki/entities/nasser|Násser]] explica por que e-commerces se parecem: "eu sempre preciso procurar soluções que diminuam a carga cognitiva do usuário", "que o usuário não pense mais". Reduzir a carga está "muito ligado a pattern", e todo padrão vira componente reaproveitável, o que também aumenta a produtividade de quem faz ([[wiki/concepts/padroes-de-interface]]).

## No portfólio

Na [[wiki/sources/frontpush-monetizacao-freelancer-como-construir-um-portfolio|aula 05 do módulo Monetização e Freelancer]], [[wiki/entities/nasser|Násser]] aplica a ideia ao portfólio: "muitas dobras, muita coisa" tiram a clareza; o portfólio deve "reduzir a carga cognitiva do usuário" e mostrar só o mais importante ([[wiki/concepts/estrutura-de-portfolio]]).

## Uma ação por tela

Na [[wiki/sources/frontpush-dashboards-principios-parte-1|aula 04 do módulo de dashboards]], uma tela com várias ações de pesos parecidos "já confundiu o usuário"; isolar cada fluxo numa ação central dá foco. Ver [[wiki/concepts/fluxos-bem-definidos]].

## Em código (Ousterhout)

Em design de software, [[wiki/entities/john-ousterhout]] define carga cognitiva como quanto o desenvolvedor precisa saber para concluir uma tarefa, e a trata como um dos três [[wiki/concepts/sintomas-de-complexidade-ousterhout|sintomas de complexidade]]. Exemplo: uma função em C que aloca memória e deixa a liberação para quem chama; esquecer gera *memory leak*. Fontes típicas: APIs com muitos métodos, variáveis globais, inconsistências e dependências entre módulos. Ele avisa que linhas de código não medem a carga: "às vezes, uma abordagem que exige mais linhas de código é, na verdade, mais simples" ([[wiki/sources/filosofia-do-design-de-software-cap-02-natureza-da-complexidade]]). É o mesmo princípio das seções de UX acima, aplicado a quem lê código em vez de quem usa a interface.

## Ocultamento de informação como redução de carga (Ousterhout, cap. 5)

O primeiro ganho do [[wiki/concepts/ocultamento-de-informacao]] é a interface mais simples, que "diminui a carga cognitiva dos desenvolvedores" que usam o módulo: quem usa uma árvore B não pensa no *fanout* nem no balanceamento. O red flag da superexposição é o oposto: a API de um recurso comum obriga a aprender recursos raros ([[wiki/sources/filosofia-do-design-de-software-cap-05-ocultacao-de-informacao-e-vazamento]]).

## Muitos métodos rasos contra poucos gerais (Ousterhout, cap. 6)

[[wiki/sources/filosofia-do-design-de-software-cap-06-modulos-de-proposito-geral-sao-mais-profundos]] mostra a carga cognitiva de uma API especializada: a classe de texto do editor ganhou um método por operação da UI, muitos chamados num lugar só, e quem trabalhava na UI tinha de aprender todos. A versão geral tem poucos métodos simples, reaproveitados para vários fins (6.2 e 6.4). Ver [[wiki/concepts/modulo-de-proposito-geral]].

## Mesma interface, menos carga (Ousterhout, cap. 7)

[[wiki/sources/filosofia-do-design-de-software-cap-07-camada-diferente-abstracao-diferente]] (7.2): várias implementações da mesma interface, como drivers de disco, reduzem a carga cognitiva, porque quem trabalhou com uma não precisa aprender outra interface. Duplicar assinatura só é problema entre camadas que se chamam e não agregam função ([[wiki/concepts/metodo-de-repasse]]).

## Quem paga a complexidade (cap. 8)

[[wiki/sources/filosofia-do-design-de-software-cap-08-puxe-a-complexidade-para-baixo]] conta a carga cognitiva por usuário: cada exceção ou [[wiki/concepts/parametro-de-configuracao]] empurrado para cima é mais uma coisa que cada chamador e cada administrador aprende. Absorvida no módulo, é aprendida uma vez por quem o desenvolve. Ver [[wiki/concepts/puxar-complexidade-para-baixo]].

## Dividir também custa (cap. 9)

[[wiki/sources/filosofia-do-design-de-software-cap-09-melhor-juntos-ou-melhor-separados]] conta o custo cognitivo de subdividir: mais componentes para acompanhar, mais interfaces e partes dependentes longe umas das outras, o que obriga a alternar entre elas. Métodos que só se entendem juntos são [[wiki/concepts/metodos-siameses]]. Ver [[wiki/concepts/juntar-ou-separar]].

## Nomes consistentes (cap. 14)

Na 14.4 de [[wiki/sources/filosofia-do-design-de-software-cap-14-escolhendo-nomes]], nomenclatura consistente reduz a carga cognitiva como reutilizar uma classe comum: depois de ver `fileBlock` num contexto, o leitor supõe na hora o que ele é em outro. A suposição só é segura se o nome nunca for usado para outra coisa; o bug do `block` no Sprite é o custo de quebrar isso.

## Alavancagem cognitiva (cap. 17)

[[wiki/sources/filosofia-do-design-de-software-cap-17-consistencia]] generaliza a 14.4: consistência cria "alavancagem cognitiva", porque o que se aprende num lugar explica os outros que usam a mesma abordagem. Sem ela, cada situação é aprendida em separado. A 17.3 é o limite: a alavancagem só existe se "algo que se parece com um x realmente é um x"; caso contrário, a suposição tirada do familiar vira erro ([[wiki/concepts/consistencia-no-design-de-software]]).

## O irrelevante exposto aumenta a carga (cap. 21)

A 21.4 de [[wiki/sources/filosofia-do-design-de-software-cap-21-decida-o-que-importa]] põe a carga cognitiva no primeiro dos dois erros de [[wiki/concepts/decidir-o-que-importa]]: quando coisas demais são tratadas como importantes, o irrelevante polui o design (argumentos que quase ninguém usa, a distinção entre E/S com e sem buffer no Java). O remédio da 21.2 é fazer o mínimo de coisas importar.

## Menos dependências por consumidor (Uber)

A [[wiki/concepts/doma-domain-oriented-microservice-architecture|DOMA]] ataca a carga cognitiva pelo número de dependências: o time de produto chama um gateway em vez de vários serviços. Relato: onboarding de feature 25-50% menor ([[wiki/sources/introduzindo-doma-microsservicos-orientados-a-dominio-uber]]).

## Key sources

- [[wiki/sources/frontpush-monetizacao-freelancer-como-ganhar-dinheiro-erros-e-principais-pontos]]: reduzir carga cognitiva liga a patterns e a componentes reaproveitáveis
- [[wiki/sources/por-que-devs-nao-terminam-projetos]]
- [[wiki/sources/principios-do-design-eixo-simetria-consistencia-simplicidade]] — simplicidade: apresentar a informação aos poucos
- [[wiki/sources/icones-parte-1-conceito-comunicacao-identidade-visual-familias]] — ícones simples e patterns aprendidos reduzem a carga cognitiva
- [[wiki/sources/icones-parte-3-icones-do-frontpush-formas-geometricas-referencias]] — ícone por módulo como "redução cognitiva"; só o objeto
- [[wiki/sources/acessibilidade-wcag-contraste-textos-invisiveis-kiss-patterns]] — patterns reduzem a carga cognitiva; não reinventar a roda
- [[wiki/sources/wireframes-pratica-1-hero-page-map-frankenstein-referencias]] — parágrafo longo vira tópicos para o usuário de fato ler
- [[wiki/sources/frontpush-monetizacao-freelancer-como-construir-um-portfolio]]: portfólio sem dobras demais
- [[wiki/sources/frontpush-dashboards-principios-parte-1]]: FrontPUSH, dashboards aula 04: várias ações confundem; isolar dá foco
- [[wiki/sources/filosofia-do-design-de-software-cap-02-natureza-da-complexidade]] — carga cognitiva como sintoma de complexidade de código (Ousterhout, cap. 2.2)
- [[wiki/sources/filosofia-do-design-de-software-cap-05-ocultacao-de-informacao-e-vazamento]] — ocultamento reduz a carga cognitiva; superexposição a aumenta (cap. 5)
- [[wiki/sources/filosofia-do-design-de-software-cap-06-modulos-de-proposito-geral-sao-mais-profundos]] — muitos métodos especializados aumentam a carga; poucos gerais a reduzem (cap. 6)
- [[wiki/sources/filosofia-do-design-de-software-cap-07-camada-diferente-abstracao-diferente]] — várias implementações da mesma interface reduzem a carga (7.2)
- [[wiki/sources/filosofia-do-design-de-software-cap-08-puxe-a-complexidade-para-baixo]] — cap. 8: complexidade empurrada para cima multiplica a carga por usuário
- [[wiki/sources/filosofia-do-design-de-software-cap-09-melhor-juntos-ou-melhor-separados]] — cap. 9: subdividir cria interfaces e distância entre partes dependentes
- [[wiki/sources/filosofia-do-design-de-software-cap-14-escolhendo-nomes]] — 14.4: nome consistente como reutilização de conhecimento do leitor
- [[wiki/sources/filosofia-do-design-de-software-cap-17-consistencia]] — cap. 17: consistência como alavancagem cognitiva; o limite da 17.3
- [[wiki/sources/filosofia-do-design-de-software-cap-21-decida-o-que-importa]] — 21.4: tratar coisas demais como importantes aumenta a carga cognitiva
- [[wiki/sources/desconstruindo-o-monolito-shopify]] — contexto demais num monolito sem fronteiras como causa de curva de aprendizado íngreme (Shopify)
- [[wiki/sources/introduzindo-doma-microsservicos-orientados-a-dominio-uber]] — Uber: um gateway em vez de N serviços; onboarding 25-50% menor
