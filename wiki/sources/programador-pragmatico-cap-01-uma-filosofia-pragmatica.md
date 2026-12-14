---
type: source
title: "O Programador Pragmático — Capítulo 1: Uma Filosofia Pragmática (tradução do usuário)"
aliases: ["pragmatic programmer capítulo 1", "a pragmatic philosophy", "uma filosofia pragmática", "it's your life", "the cat ate my source code", "software entropy pragmatic", "stone soup and boiled frogs", "good-enough software", "your knowledge portfolio", "communicate!"]
date_created: 2026-12-14
date_updated: 2026-12-14
source_file: /home/gabriel-martins/Documentos/dev-brain/raw/programador-pragmatico-cap-01-00-uma-filosofia-pragmatica.md
source_files:
  - /home/gabriel-martins/Documentos/dev-brain/raw/programador-pragmatico-cap-01-00-uma-filosofia-pragmatica.md
  - /home/gabriel-martins/Documentos/dev-brain/raw/programador-pragmatico-cap-01-01-e-a-sua-vida.md
  - /home/gabriel-martins/Documentos/dev-brain/raw/programador-pragmatico-cap-01-02-o-gato-comeu-meu-codigo-fonte.md
  - /home/gabriel-martins/Documentos/dev-brain/raw/programador-pragmatico-cap-01-03-entropia-de-software.md
  - /home/gabriel-martins/Documentos/dev-brain/raw/programador-pragmatico-cap-01-04-sopa-de-pedra-e-sapos-fervidos.md
  - /home/gabriel-martins/Documentos/dev-brain/raw/programador-pragmatico-cap-01-05-software-bom-o-bastante.md
  - /home/gabriel-martins/Documentos/dev-brain/raw/programador-pragmatico-cap-01-06-seu-portfolio-de-conhecimento.md
  - /home/gabriel-martins/Documentos/dev-brain/raw/programador-pragmatico-cap-01-07-comunique-se.md
source_url: ""
author: "Andy Hunt e Dave Thomas (tradução do usuário)"
date_published: "2019 (2ª ed., 20th Anniversary Edition; copyright Pearson 2020 no rodapé)"
date_ingested: 2026-12-14
source_count: 0
tags: [pragmatic-programmer, carreira, ownership, entropia-de-software, janelas-quebradas, gestao-de-mudanca, good-enough-engineering, aprendizado-continuo, pensamento-critico, comunicacao-tecnica, documentacao, traducao]
skill: tech-mentor-leadership
status: stable
---

## TL;DR

Tradução do usuário, em oito arquivos, do Capítulo 1 de *The Pragmatic Programmer* ([[wiki/entities/the-pragmatic-programmer]]), de [[wiki/entities/andy-hunt]] e [[wiki/entities/dave-thomas]]. O capítulo monta a "filosofia" que sustenta o resto do livro em sete tópicos e onze dicas (Dicas 3 a 13):

1. **É a Sua Vida** — Dica 3, *Você Tem Autonomia*: se o emprego é ruim, tente mudar a organização ou mude de organização.
2. **O Gato Comeu Meu Código-Fonte** — Dica 4, *Ofereça Opções, Não Dê Desculpas Esfarrapadas*: responsabilidade assumida e confiança da equipe ([[wiki/concepts/extreme-ownership]]).
3. **Entropia de Software** — Dica 5, *Não Conviva com Janelas Quebradas* ([[wiki/concepts/janelas-quebradas]], [[wiki/concepts/entropia-de-software]]).
4. **Sopa de Pedra e Sapos Fervidos** — Dica 6, *Seja um Catalisador de Mudanças* ([[wiki/concepts/sopa-de-pedra]]), e Dica 7, *Lembre-se do Quadro Geral* ([[wiki/concepts/sapo-fervido]]).
5. **Software Bom o Bastante** — Dica 8, *Faça da Qualidade uma Questão de Requisitos* ([[wiki/concepts/good-enough-engineering]]).
6. **Seu Portfólio de Conhecimento** — Dica 9, *Invista Regularmente no Seu Portfólio de Conhecimento* ([[wiki/concepts/portfolio-de-conhecimento]]), e Dica 10, *Analise Criticamente o Que Você Lê e Ouve* ([[wiki/concepts/pensamento-critico]]).
7. **Comunique-se!** — Dica 11, *O Inglês é Apenas Mais Uma Linguagem de Programação*; Dica 12, *É Tanto o Que Você Diz Quanto a Forma Como Você Diz*; Dica 13, *Embuta a Documentação, Não a Anexe Depois* ([[wiki/concepts/comunicacao-tecnica]], [[wiki/concepts/living-documentation]]).

O fio comum é o contexto: quem enxerga o quadro maior consegue fazer concessões (*trade-offs*) informadas, sabe quão bom o software precisa ser e percebe a degradação antes que ela vire norma.

## Arquivos

| Raw | Seção | Dicas |
|---|---|---|
| `programador-pragmatico-cap-01-00-uma-filosofia-pragmatica.md` | abertura do capítulo, mapa dos sete tópicos | — |
| `programador-pragmatico-cap-01-01-e-a-sua-vida.md` | Tópico 1 | 3 |
| `programador-pragmatico-cap-01-02-o-gato-comeu-meu-codigo-fonte.md` | Tópico 2 | 4 |
| `programador-pragmatico-cap-01-03-entropia-de-software.md` | Tópico 3 | 5 |
| `programador-pragmatico-cap-01-04-sopa-de-pedra-e-sapos-fervidos.md` | Tópico 4 | 6, 7 |
| `programador-pragmatico-cap-01-05-software-bom-o-bastante.md` | Tópico 5 | 8 |
| `programador-pragmatico-cap-01-06-seu-portfolio-de-conhecimento.md` | Tópico 6 | 9, 10 |
| `programador-pragmatico-cap-01-07-comunique-se.md` | Tópico 7, notas de rodapé [3]–[12] do capítulo | 11, 12, 13 |

Copiados de `~/Downloads/tmp/` sem alteração de texto (já estavam em pt-BR), só com nomes em kebab-case e o prefixo `programador-pragmatico-cap-01-`, seguindo o padrão do prefácio.

## Key Claims

### Tópico 1 — É a Sua Vida

**Claim:** Desenvolvimento de software está entre as carreiras em que se tem mais controle: alta demanda, conhecimento que cruza fronteiras, trabalho remoto, bons salários. Mesmo assim, devs resistem à mudança e esperam as coisas melhorarem.
**Evidence:** Texto do tópico, a partir de conversas dos autores com devs frustrados (estagnação, tecnologia passando, salário, equipe tóxica, vontade de mudar de país ou trabalhar de casa). A resposta deles é sempre "Por que você não pode mudar isso?".
**Confidence:** alta quanto ao texto; o "somos bem pagos e podemos trabalhar remotamente" é afirmação de 2019, sem dado, e depende do mercado.

**Claim:** **Dica 3: Você Tem Autonomia** (*You Have Agency*). Ambiente ruim: tente consertar, mas não para sempre. "Você pode mudar sua organização ou mudar de organização" ([[wiki/entities/martin-fowler]], via wiki C2, nota [3]). Tecnologia passando: estude no seu próprio tempo, porque é investimento em você. Quer remoto: peça; se disserem não, procure quem diga sim.
**Evidence:** Texto do tópico. Ver [[wiki/concepts/autonomia-responsabilidade]] e [[wiki/concepts/aprendizado-continuo]].
**Confidence:** alta quanto ao texto. "Estudar fora do expediente é mais do que razoável" é posição normativa dos autores.

### Tópico 2 — O Gato Comeu Meu Código-Fonte

**Claim:** Um pilar da filosofia pragmática é assumir a responsabilidade pela carreira, pelo aprendizado, pelo projeto e pelo trabalho diário, sem medo de admitir ignorância ou erro. Mesmo com testes, documentação e automação, coisas dão errado; a resposta profissional é honestidade e franqueza.
**Evidence:** Abertura do tópico, com a epígrafe de Bossuet ("A maior de todas as fraquezas é o medo de parecer fraco").
**Confidence:** alta.

**Claim:** A confiança na equipe é essencial para criatividade e colaboração. Sem ela, você não fala o que pensa nem conta com os outros; uma quebra de confiança é difícil de reparar.
**Evidence:** O livro cita uma metanálise (nota [4], *Trust and team performance*, doi 10.1037/apl0000110) e ilustra com a equipe ninja cujo laser ficou em casa porque o gato brincava com o ponto vermelho. Ver [[wiki/concepts/confianca-profissional-dev]].
**Confidence:** alta quanto ao texto; a metanálise não foi lida nesta ingest.

**Claim:** Responsabilidade é algo que você aceita ativamente, mesmo sem controlar todos os aspectos. Você pode recusá-la diante de situação impossível, risco grande demais ou implicação ética duvidosa. Aceita, você é cobrado: admite o erro e oferece opções. Não culpa fornecedor, linguagem, gerência ou colegas. Sem plano de contingência para um fornecedor arriscado, ou sem backup quando o disco morre, a culpa é sua.
**Evidence:** Seção "Assuma a Responsabilidade". Ver [[wiki/concepts/extreme-ownership]].
**Confidence:** alta.

**Claim:** **Dica 4: Ofereça Opções, Não Dê Desculpas Esfarrapadas** (*Provide Options, Don't Make Lame Excuses*). Antes de dar a má notícia, ensaie a conversa (com o pato de borracha ou o gato), antecipe o "você já tentou...?" e leve opções: refatoração, protótipo, testes, automação, mais recursos, mais tempo com usuários, estudo. Pedir ajuda é aceitável.
**Evidence:** Texto da dica, com remissões aos Tópicos 13 (protótipos), 40 (refatoração) e 41 (testes). Desafio final: completar "Eu não sei" com "— mas eu vou descobrir".
**Confidence:** alta.

### Tópico 3 — Entropia de Software

**Claim:** Software é imune a quase todas as leis da física, menos ao aumento da entropia. Desordem crescente em software é "apodrecimento" (*software rot*); "dívida técnica" é o nome mais otimista, com a noção implícita de que um dia será paga. "Provavelmente não vão."
**Evidence:** Abertura do tópico. Ver [[wiki/concepts/entropia-de-software]] e [[wiki/concepts/tech-debt]].
**Confidence:** alta quanto ao texto. O ceticismo sobre pagar a dívida é opinião dos autores e entra em tensão com a visão de dívida deliberada e prudente (ver "Tensões").

**Claim:** O fator que mais contribui para o apodrecimento é a psicologia (ou cultura) do projeto, não a técnica. Uma única janela quebrada, deixada sem conserto, sinaliza abandono e dispara a degradação; a desesperança é contagiosa.
**Evidence:** O livro se apoia na teoria das janelas quebradas (nota [5], Wilson e Kelling 1982 [WH82]) e num estudo sobre depressão contagiosa (nota [6], Joiner 1994 [Joi94]), mais o experimento do carro abandonado intacto por uma semana e depenado em horas depois de uma janela quebrada. Ver [[wiki/concepts/janelas-quebradas]].
**Confidence:** alta quanto ao texto; média quanto à base empírica. `[external, não verificado nesta ingest]` A teoria das janelas quebradas é contestada na criminologia, e o experimento do carro (Zimbardo, 1969) tem desenho informal. A analogia vale como intuição de cultura de equipe, não como resultado demonstrado.

**Claim:** **Dica 5: Não Conviva com Janelas Quebradas.** Design ruim, decisão errada ou código mal escrito: conserte assim que descobrir. Sem tempo para consertar, "feche com tapumes": comente o trecho, exiba "Não Implementado", troque por dados fictícios. O objetivo é evitar dano maior e mostrar que alguém está no controle. A negligência acelera o apodrecimento mais que qualquer outro fator.
**Evidence:** Texto da dica e parágrafos seguintes.
**Confidence:** alta quanto ao texto; "mais que qualquer outro fator" é observação dos autores.

**Claim:** "Primeiro, não cause danos": os bombeiros que estenderam um tapete antes de entrar com as mangueiras numa casa em chamas. Mesmo em crise (prazo, lançamento, demo), não seja o primeiro a fazer bagunça num código limpo; num código já bagunçado, é fácil escorregar para "vou seguir a maré".
**Evidence:** Anedota de Andy sobre um conhecido rico, com a casa de antiguidades.
**Confidence:** alta quanto ao texto.

### Tópico 4 — Sopa de Pedra e Sapos Fervidos

**Claim:** **Dica 6: Seja um Catalisador de Mudanças.** Quando pedir o projeto inteiro gera comitês, orçamentos e "fadiga de inicialização", peça algo razoável, faça bem, mostre, e deixe as pessoas pedirem o resto. "As pessoas acham mais fácil se juntar a um sucesso contínuo."
**Evidence:** Fábula da sopa de pedra e a nota [7], com a frase atribuída a [[wiki/entities/grace-hopper]]: "É mais fácil pedir perdão do que pedir permissão". Ver [[wiki/concepts/sopa-de-pedra]].
**Confidence:** alta quanto ao texto.

**Claim:** **Dica 7: Lembre-se do Quadro Geral.** A maioria dos desastres de software começa pequena demais para ser notada; atrasos acontecem um dia de cada vez; sistemas se desviam da especificação recurso por recurso. O sapo que não percebe a água esquentando é diferente das janelas quebradas: lá as pessoas desistem porque ninguém se importa; aqui ninguém nota a mudança.
**Evidence:** Seção "O Lado dos Aldeões". Ver [[wiki/concepts/sapo-fervido]].
**Confidence:** alta quanto ao texto. `[external]` O comportamento do sapo é falso na biologia; os próprios autores dizem que "nunca tentaram" e o usam como fábula.

**Claim:** A mesma técnica pode ser sopa de pedra (todos ganham) ou sopa de sapo (você prejudica quem engana aos poucos). O livro deixa a pergunta aberta: a decisão é subjetiva ou objetiva?
**Evidence:** Desafio levantado por John Lakos ao revisar a 1ª edição. Fica como open question.
**Confidence:** alta quanto ao texto.

### Tópico 5 — Software Bom o Bastante

**Claim:** Software perfeito e sem bugs não existe; tempo, tecnologia e temperamento impedem. Dá para se disciplinar a escrever software bom o bastante para usuários, mantenedores e para a própria paz de espírito, e os programas podem sair melhores por causa do período de incubação menor.
**Evidence:** Texto do tópico, com a referência a Ed Yourdon, *When good-enough software is best* (IEEE Software, 1995, [You95]). Piada dos CIs japoneses com os dez defeituosos em caixa separada. Ver [[wiki/concepts/good-enough-engineering]].
**Confidence:** alta quanto ao texto.

**Claim:** "Bom o bastante" não é código desleixado. Todo sistema precisa atender aos requisitos dos usuários e a padrões básicos de desempenho, privacidade e segurança. A proposta é deixar o usuário participar da decisão sobre quando está bom o bastante.
**Evidence:** Parágrafo de qualificação. Marca-passo, piloto automático e biblioteca de baixo nível muito usada têm requisitos mais rígidos e menos escolha.
**Confidence:** alta.

**Claim:** **Dica 8: Faça da Qualidade uma Questão de Requisitos.** Escopo e qualidade entram nos requisitos. Muitos usuários preferem algo com arestas hoje a uma versão polida em um ano, e o feedback inicial leva a uma solução melhor. É antiprofissional ignorar prazos e caixa para polir mais uma vez, e igualmente antiprofissional prometer prazo impossível e cortar o básico de engenharia.
**Evidence:** Seção "Envolva Seus Usuários nas Concessões", com remissão ao Tópico 12 (balas traçantes). Ver [[wiki/concepts/triade-escopo-tempo-custo-qualidade]].
**Confidence:** alta.

**Claim:** Saiba a hora de parar: como numa pintura, camadas demais estragam o trabalho. Não estrague um programa bom com enfeites e refinamentos; ele nunca seria perfeito.
**Evidence:** Seção "Saiba a Hora de Parar". Ver [[wiki/concepts/perfeccionismo-em-devs]]. Os desafios tocam *feature bloat* e o efeito da modularização no tempo até a qualidade exigida.
**Confidence:** alta.

### Tópico 6 — Seu Portfólio de Conhecimento

**Claim:** Conhecimento e experiência são os ativos profissionais mais importantes e têm prazo de validade (*expiring assets*, nota [9]). A capacidade de aprender é o ativo estratégico.
**Evidence:** Abertura do tópico, com a epígrafe de Benjamin Franklin. Ver [[wiki/concepts/portfolio-de-conhecimento]].
**Confidence:** alta.

**Claim:** O portfólio de conhecimento se gerencia como uma carteira de investimentos: investir regularmente, diversificar, equilibrar risco, comprar na baixa e vender na alta (aprender tecnologia emergente antes de virar moda, como Java no começo), revisar e rebalancear. A diretriz mais importante é a mais simples: **Dica 9: Invista Regularmente no Seu Portfólio de Conhecimento.**
**Evidence:** Seções "Seu Portfólio de Conhecimento" e "Construindo Seu Portfólio".
**Confidence:** alta quanto ao texto. O exemplo do Java é escolhido em retrospecto, com viés de sobrevivente.

**Claim:** Metas sugeridas: uma linguagem nova por ano, um livro técnico por mês, livros não técnicos também, cursos, grupos de usuários e meetups (participando, não só ouvindo), ambientes diferentes (Windows/Linux, makefile/IDE), manter-se atualizado fora da stack atual. Não importa se a tecnologia nunca for usada: a polinização cruzada muda o jeito de pensar (OO muda o procedural; funcional muda o OO).
**Evidence:** Seção "Metas". Ver [[wiki/concepts/aprendizado-continuo]].
**Confidence:** alta quanto ao texto.

**Claim:** **Dica 10: Analise Criticamente o Que Você Lê e Ouve.** Cuidado com dogma, modismo de fornecedor e comercialismo (primeiro resultado de busca e livro em destaque podem ser pagos). Perguntas: os cinco porquês, quem se beneficia, qual o contexto ("melhor para quem?"), quando e onde funcionaria (raciocínio de segunda ordem), por que isso é um problema e qual o modelo subjacente.
**Evidence:** Seção "Pensamento Crítico". Ver [[wiki/concepts/pensamento-critico]] e [[wiki/concepts/causa-raiz]].
**Confidence:** alta.

### Tópico 7 — Comunique-se!

**Claim:** Uma boa ideia é órfã sem comunicação eficaz. Devs se comunicam em reuniões, com usuários, no código, em propostas e memorandos, e com a equipe. **Dica 11: O Inglês é Apenas Mais Uma Linguagem de Programação** — escrever em linguagem natural com os mesmos princípios do código (DRY, ETC, automação).
**Evidence:** Abertura do tópico, com epígrafe de Mae West. Ver [[wiki/concepts/comunicacao-tecnica]] e [[wiki/concepts/dry]].
**Confidence:** alta.

**Claim:** Lista prática: conheça seu público (o mesmo *message broker* vendido de quatro jeitos para usuários, marketing, gerência e devs), saiba o que quer dizer (planeje, rascunhe, refine), escolha o momento, escolha o estilo, capriche no visual, envolva o público com rascunhos, seja ouvinte, dê retorno às pessoas (mesmo que seja "te respondo depois"). **Dica 12: É Tanto o Que Você Diz Quanto a Forma Como Você Diz.**
**Evidence:** Seções do tópico e o resumo final. O livro cita um pressuposto da PNL ("o significado da sua comunicação é a resposta que você obtém") como heurística, não como ciência.
**Confidence:** alta quanto ao texto.

**Claim:** **Dica 13: Embuta a Documentação, Não a Anexe Depois.** Documentação faz parte do desenvolvimento e fica perto do código. Comente módulos e funções exportadas; fora da API, comente o porquê (propósito, trade-offs, alternativas descartadas), não o como, que o código já mostra. Comentar cada função mecanicamente cria duas coisas para atualizar e viola DRY.
**Evidence:** Seção "Documentação". Ver [[wiki/concepts/living-documentation]].
**Confidence:** alta.

**Claim:** Comunicação online segue as mesmas regras: revise antes de enviar, cite pouco e com atribuição, não comece *flame*, confira os destinatários. E-mails e posts são para sempre.
**Evidence:** Box "Comunicação Online".
**Confidence:** alta.

## Tensões com a wiki

- **Responsabilidade individual × cultura blameless.** "Se não tiver backup, a culpa é sua" fala da postura de quem aceitou a responsabilidade. A segurança psicológica e o [[wiki/concepts/blameless-post-mortem|post-mortem sem culpado]] (skill tech-mentor-leadership, `psychological-safety.md`) falam do que a organização faz depois do erro. Lidas assim, as duas convivem: o indivíduo assume, o time não caça culpado. O próprio livro liga responsabilidade à confiança da equipe, não à punição.
- **"Provavelmente não vão pagar a dívida"** contra [[wiki/concepts/tech-debt-como-ferramenta]] e o quadrante de Fowler (dívida prudente e deliberada como decisão legítima, com plano de pagamento). O livro descreve o caso comum; o quadrante descreve o caso bem gerido.
- **Base empírica das janelas quebradas.** A analogia vem de uma teoria criminológica contestada `[external, não verificado nesta ingest]`. A wiki registra a dica como heurística de cultura, ao lado de evidência mais forte em software: [[wiki/concepts/cruft]] crescendo onde há mais mudança ([[wiki/sources/technical-debt-martin-fowler]]) e a [[wiki/concepts/complexidade-incremental]] de Ousterhout.
- **Estudar no seu próprio tempo.** O Tópico 1 diz que fazer isso fora do expediente é "mais do que razoável". Outras fontes de carreira da wiki tratam aprendizado como parte do trabalho; aqui é investimento pessoal, coerente com a metáfora do portfólio.

## Notas sobre a tradução

- **Abertura do capítulo:** "é a sua carreira e, mais importante, Tópico 1, A Vida é Sua" junta duas frases do original e cita o tópico com um título diferente do usado no arquivo do Tópico 1 ("É a Sua Vida").
- **"Concessões"** para *trade-offs*: a N.T. explica a escolha; na wiki o termo segue como trade-off.
- **"Autonomia"** para *Agency* (Dica 3): a N.T. registra a alternativa "protagonismo". *Agency* é mais perto de capacidade de agir do que de autonomia concedida, então "protagonismo" talvez seja mais fiel `[inferência]`.
- **Dica 5:** na tradução o parágrafo explicativo foi para dentro do bloco da dica; no livro a dica costuma ser só o título `[external, não verificado]`.
- **Tópico 2:** "Tópico 41, Testar para Codar, e Testes Implacáveis e Contínuos" cita o segundo título sem número de tópico.
- **Mae West:** a epígrafe original brinca com *looked over* × *overlooked*; o jogo se perde em português.
- **"Revize... deppois... as veses á erros":** erros propositais, adaptando o *"After awl, their are spelling miss steaks"* do original. A N.T. explica.
- **"Mingau"** para *Tiddles*: adaptação de nome clichê de gato.
- As notas de rodapé [3]–[12] do capítulo todo ficaram no arquivo do Tópico 7.

## Entities & Concepts Touched

- [[wiki/entities/the-pragmatic-programmer]]
- [[wiki/entities/andy-hunt]]
- [[wiki/entities/dave-thomas]]
- [[wiki/entities/martin-fowler]]
- [[wiki/entities/grace-hopper]]
- [[wiki/concepts/programador-pragmatico]]
- [[wiki/concepts/janelas-quebradas]] (novo)
- [[wiki/concepts/sopa-de-pedra]] (novo)
- [[wiki/concepts/sapo-fervido]] (novo)
- [[wiki/concepts/portfolio-de-conhecimento]] (novo)
- [[wiki/concepts/good-enough-engineering]]
- [[wiki/concepts/entropia-de-software]]
- [[wiki/concepts/tech-debt]]
- [[wiki/concepts/extreme-ownership]]
- [[wiki/concepts/confianca-profissional-dev]]
- [[wiki/concepts/pensamento-critico]]
- [[wiki/concepts/causa-raiz]]
- [[wiki/concepts/aprendizado-continuo]]
- [[wiki/concepts/comunicacao-tecnica]]
- [[wiki/concepts/living-documentation]]
- [[wiki/concepts/dry]]
- [[wiki/concepts/perfeccionismo-em-devs]]
- [[wiki/concepts/triade-escopo-tempo-custo-qualidade]]
- [[wiki/concepts/autonomia-responsabilidade]]
- [[wiki/concepts/blameless-post-mortem]]

## Open Questions

- Sopa de pedra ou sopa de sapo: existe critério objetivo para saber se uma mudança catalisada aos poucos beneficia ou prejudica quem é convencido? (desafio de John Lakos)
- A jardinagem do código, que a wiki atribui ao livro só via vídeo ([[wiki/sources/refatoracao-pragmatic-programmer-martin-fowler-2a-edicao]]), não aparece no Tópico 3. Deve estar no Tópico 40 (Refatoração); segue sem conferência.
- A metanálise sobre confiança e desempenho de equipe (nota [4]) e os estudos das notas [5] e [6] não foram lidos. Vale conferir o tamanho de efeito antes de usar como argumento.
- As remissões do capítulo (Tópicos 10, 12, 13, 15, 18, 22, 38, 40, 41, 44, 45, 46, 49) apontam para partes do livro que a wiki ainda não tem em primeira mão.

## Raw Quotes

> "Você pode mudar sua organização ou mudar de organização." (Martin Fowler, citado no Tópico 1)

> "Não deixe a entropia vencer."

> "Um ótimo software hoje é muitas vezes preferível à fantasia do software perfeito amanhã."

> "Uma boa ideia é órfã sem uma comunicação eficaz."
