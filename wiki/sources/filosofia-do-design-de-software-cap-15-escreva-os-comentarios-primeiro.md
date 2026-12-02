---
type: source
title: "A Filosofia do Design de Software — Cap. 15: Escreva os Comentários Primeiro"
aliases: ["philosophy of software design cap 15", "ousterhout capítulo 15", "write the comments first", "escreva os comentários primeiro", "comments first", "difícil de descrever", "hard to describe"]
date_created: 2026-12-02
date_updated: 2026-12-02
source_file: /home/gabriel-martins/Documentos/dev-brain/raw/filosofia-do-design-de-software-cap-15-escreva-os-comentarios-primeiro.md
source_url: ""
author: "John Ousterhout (tradução do usuário)"
date_published: "2018 (1ª ed.), 2021 (2ª ed.)"
date_ingested: 2026-12-02
source_count: 0
tags: [design, ousterhout, traducao, comentarios, documentacao, abstracao, interface, red-flag, modulo-profundo]
skill: tech-mentor-backend
status: stable
---

## TL;DR

Tradução do usuário do capítulo 15 de *A Philosophy of Software Design*, de [[wiki/entities/john-ousterhout]]. Comentários escritos no fim saem ruins ou não saem (15.1): o código "ainda está mudando", depois há código demais, a cabeça já está no próximo projeto e o comentário acaba repetindo o código. A alternativa (15.2) é escrever os comentários **antes** do código: comentário da classe, depois comentários de interface e assinaturas dos métodos públicos com corpo vazio, algumas iterações, variáveis de instância comentadas e só então os corpos. Três benefícios: comentários melhores (15.2); design melhor, porque o comentário é o "canário na mina de carvão da complexidade" (15.3, quadro **Difícil de Descrever**); e comentar fica divertido para quem programa de forma estratégica (15.4). Na 15.5, um cálculo de padaria: digitar código e comentários juntos não passa de ~10% do tempo, os comentários ~5%, e adiá-los poupa só uma fração disso. Ver [[wiki/concepts/comentarios-como-ferramenta-de-design]].

## Key Claims

**Claim:** Deixar a documentação para o fim, depois de codificar e testar, é "uma das maneiras mais garantidas" de produzir documentação de baixa qualidade. Escrever os comentários primeiro faz da documentação parte do design, melhora o design e torna a escrita mais agradável.
**Evidence:** Introdução do capítulo. As três promessas são os três benefícios desenvolvidos em 15.2, 15.3 e 15.4.
**Confidence:** alta quanto ao texto; sem medição.

**Claim:** Quase todo desenvolvedor adia os comentários. A desculpa é que o código ainda muda e os comentários teriam de ser reescritos; o autor suspeita de outro motivo: veem a documentação como trabalho maçante.
**Evidence:** 15.1, primeiro parágrafo. O motivo "maçante" é suspeita declarada ("suspeito que também haja outro motivo"), não dado.
**Confidence:** média (observação pessoal).

**Claim:** Adiar costuma virar nunca. Cada adiamento justifica o próximo ("o código estará ainda mais estável em algumas semanas"); quando o código estabiliza, há tanto dele que documentar virou tarefa enorme, e nunca há hora para parar alguns dias, porque corrigir bugs ou fazer a próxima funcionalidade parece melhor para o projeto. Isso gera ainda mais código não documentado.
**Evidence:** 15.1, segundo parágrafo. É o mecanismo da 12.2 ("se a documentação puder perder prioridade, nunca será escrita", [[wiki/sources/filosofia-do-design-de-software-cap-12-por-que-escrever-comentarios]]) e da [[wiki/concepts/complexidade-incremental]]: cada adiamento é pequeno, a soma não.
**Confidence:** alta quanto ao argumento; sem dado.

**Claim:** Mesmo quem volta para comentar (e "você provavelmente não" tem essa autodisciplina) escreve comentários ruins: já se desconectou do código, quer acabar logo, lembra mal do design e escreve olhando o código, então o comentário repete o código. Faltam justamente as ideias de design que não são óbvias no código.
**Evidence:** 15.1, terceiro parágrafo. O resultado é o quadro **Comentário Repete o Código** da 13.2 ([[wiki/sources/filosofia-do-design-de-software-cap-13-comentarios-devem-descrever-o-que-nao-e-obvio]], [[wiki/concepts/red-flags-de-design]]).
**Confidence:** alta quanto ao argumento.

**Claim:** O processo do autor para uma classe nova: (1) comentário de interface da classe; (2) comentários de interface e assinaturas dos métodos públicos mais importantes, corpos vazios; (3) algumas iterações sobre esses comentários até a estrutura básica parecer certa; (4) declarações e comentários das variáveis de instância mais importantes; (5) corpos dos métodos, com comentários de implementação quando preciso; (6) método novo descoberto no caminho ganha o comentário de interface antes do corpo, e variável nova ganha o comentário junto com a declaração.
**Evidence:** 15.2, lista. "Quando o código está finalizado, os comentários também estão. Nunca há um acúmulo de comentários não escritos." O passo (3), iterar sobre os comentários antes de ter código, não estava na descrição de [[wiki/concepts/comentarios-como-ferramenta-de-design]]; acrescentado.
**Confidence:** alta (relato do processo do próprio autor).

**Claim:** Primeiro benefício: comentários melhores. Durante o design, as questões principais estão frescas; o comentário de interface escrito antes do corpo foca na abstração sem a distração da implementação; e, na codificação e nos testes, problemas nos comentários aparecem e são corrigidos, então eles melhoram ao longo do desenvolvimento.
**Evidence:** 15.2, último parágrafo. Escrever a interface sem ver a implementação é o remédio para o vazamento da 13.5 (**Documentação de Implementação Contamina a Interface**) e para o comentário que repete o código. Ver [[wiki/concepts/interface-formal-e-informal]].
**Confidence:** alta quanto ao argumento.

**Claim:** Segundo benefício, "e mais importante": design melhor. Comentários são a única maneira de capturar totalmente as abstrações; escrevê-los primeiro permite revisá-las antes do código. Para escrever um bom comentário é preciso achar a essência da coisa; sem isso cedo, "você estará apenas escrevendo código no improviso".
**Evidence:** 15.3, primeiro parágrafo. Mesma tese da introdução do cap. 13 ("a única maneira de descrever uma abstração é por meio de comentários", [[wiki/concepts/abstracao]]). A N.T. explica que "no improviso" traduz *hacking code*: programar por tentativa e erro, sem planejamento. É o modo da [[wiki/concepts/programacao-tatica-vs-estrategica|programação tática]] (leitura da wiki).
**Confidence:** alta.

**Claim:** Comentários são um "canário na mina de carvão da complexidade". Comentário de interface curto, simples e completo indica interface simples; se não há como descrever o método sem um comentário longo e complicado, a interface é complexa. Se o comentário de interface precisa descrever todos os recursos principais da implementação, o método é raso. O mesmo vale para variáveis: comentário longo sugere decomposição errada.
**Evidence:** 15.3, segundo parágrafo, com remissão ao cap. 4 ("as classes devem ser profundas", [[wiki/concepts/modulo-profundo]]). Comparar comentário de interface com implementação é uma medida prática de profundidade; a 13.5 já dizia o mesmo da implementação no comentário. A metáfora do canário (aviso antecipado de gás tóxico em minas) está explicada na N.T.
**Confidence:** alta quanto ao argumento; sem medição.

**Claim:** Quadro **Difícil de Descrever** (*Hard to Describe*): o comentário de um método ou variável deve ser simples e completo; se é difícil escrevê-lo assim, pode haver problema no design daquilo que se descreve.
**Evidence:** 15.3, quadro "🚩 Sinal de Alerta: Difícil de Descrever 🚩". Confirma a atribuição ao cap. 15 em [[wiki/concepts/red-flags-de-design]] e a correção feita no ingest do cap. 13. É o par do **Dificuldade em Escolher o Nome** da 14.3 ([[wiki/sources/filosofia-do-design-de-software-cap-14-escolhendo-nomes]]): um para nomes, outro para comentários.
**Confidence:** alta.

**Claim:** O comentário só mede complexidade se for completo e claro. Um comentário de interface que não dá tudo o que é preciso para chamar o método, ou que é enigmático, não serve como medida de profundidade.
**Evidence:** 15.3, último parágrafo. É a ressalva que impede o atalho de "comentário curto, logo interface simples": o comentário curto e incompleto falseia o teste.
**Confidence:** alta.

**Claim:** Terceiro benefício: comentar fica divertido. A fase inicial de design de uma classe é, para o autor, das partes mais prazerosas; é nela que escreve a maior parte dos comentários, que registram e testam as decisões. Ele busca o design expressável de forma completa e clara com o menor número de palavras; comentário simples é motivo de orgulho. Para quem programa de forma estratégica, comentar é como se acham os melhores designs.
**Evidence:** 15.4. Liga-se ao cap. 3 ([[wiki/concepts/programacao-tatica-vs-estrategica]]). É relato pessoal: o prazer depende de já ter o objetivo de design, não de apenas fazer o código funcionar.
**Confidence:** média (preferência do autor).

**Claim:** Comentar cedo não sai caro. Digitar código e comentários, incluindo revisão, dificilmente passa de ~10% do tempo de desenvolvimento; mesmo com metade das linhas sendo comentário, comentar não passa de ~5%. Adiar para o fim poupa só uma fração disso.
**Evidence:** 15.5, primeiro parágrafo ("cálculo de padaria", N.T. para *back-of-the-envelope calculation*). Estimativa sem dado. Ver Contradições: a 12.2 faz a mesma conta com outra premissa e chega a ~10%.
**Confidence:** média (estimativa declarada do autor).

**Claim:** Escrever os comentários primeiro estabiliza as abstrações antes do código, o que poupa tempo de programação; escrever o código primeiro faz as abstrações evoluírem durante a codificação e exige mais revisões de código. Somando tudo, comentar primeiro pode ser mais rápido no geral.
**Evidence:** 15.5, segundo parágrafo. O próprio autor diz "é possível que", sem afirmar.
**Confidence:** baixa a média (hipótese do autor, sem medição).

**Claim:** Conclusão: experimente escrever os comentários primeiro, insista até se acostumar, reflita sobre o efeito nos comentários, no design e na satisfação, e diga ao autor se a experiência coincide com a dele.
**Evidence:** 15.6. O convite repete o da 1.1, onde o autor pede exemplos e sinais de alerta aos leitores ([[wiki/entities/john-ousterhout]], seção "Catálogo aberto por convite do autor").
**Confidence:** alta.

## Contradições e nuances com a wiki

- **~5% (cap. 15) vs. ~10% (cap. 12): os dois números estão no livro.** No ingest do cap. 12, a wiki trocou "~5%" por "~10%" em [[wiki/concepts/comentarios-como-ferramenta-de-design]] e registrou que "a origem dos 5% não foi achada". A origem é a 15.5. As contas usam premissas diferentes: na 12.2, só digitar **código** é ≤10% e comentar acrescenta outros ≤10%; na 15.5, digitar **código e comentários juntos** é ≤10% e os comentários, metade disso, ≤5%. O livro não concilia. Os dois são tetos estimados, sem dado; o argumento (custo pequeno) não muda. A frase "mesmo assumindo metade das linhas sendo comentário" que a página tinha é da 15.5. Registrado nas duas páginas.
- **Iteração antes do código.** A descrição do processo na wiki pulava o passo de iterar sobre os comentários e o de comentar métodos novos antes do corpo. É no passo da iteração que o processo encosta em [[wiki/concepts/projetar-duas-vezes]]: esboçar assinaturas e comentários de interface é a forma barata de comparar alternativas que o cap. 11 pede (leitura da wiki; o cap. 15 não cita o 11).
- **Comentários primeiro × TDD.** As duas práticas escrevem a especificação antes do corpo, mas apontam para lados opostos. No [[wiki/concepts/tdd]], o design emerge um teste de cada vez; no cap. 15, a abstração inteira é desenhada e iterada antes. O resumo do cap. 19 em [[wiki/sources/filosofia-do-design-de-software-livro-completo]] já chama TDD de tático por isso ("projete tudo de uma vez"). A comparação é da wiki; o cap. 15 não fala de testes além de "codificação e testes".
- **Resumo do livro completo confere.** [[wiki/sources/filosofia-do-design-de-software-livro-completo]] resume o cap. 15 corretamente (processo, comentário longo como sinal, adiar quase garante comentários ruins). Omite a iteração, a ressalva de que o comentário precisa ser completo para servir de medida e os ~5%.
- **"Comentário longo = abstração ruim" × cap. 2.3.** O cap. 2.3 diz que precisar de documentação extensa é alerta de design ([[wiki/sources/filosofia-do-design-de-software-cap-02-natureza-da-complexidade]]). A 15.3 dá a versão operacional: o comprimento do comentário de interface completo é o termômetro. Não contradiz a defesa dos comentários; a medida só vale se o comentário existir e estiver completo.
- **Docs junto do código.** A referência de craftsmanship da skill lista "docs no repositório, mesma PR que o código" e "'o código é a documentação' — código não explica o porquê" como práticas ([skill: tech-mentor-backend, `references/software-craftsmanship.md`]). Convergem com a 15.1 em outra escala (repositório, não método). Ver [[wiki/concepts/living-documentation]].
- **Tradução.** O quadro sai como "Sinal de Alerta" com título em `###` dentro da citação, formato diferente dos caps. 13 e 14 (título em negrito). Duas N.T. explicam expressões: "no improviso" (*hacking code*) e "cálculo de padaria" (*back-of-the-envelope*); a N.T. da introdução mantém "design" em inglês.
- **Sem dados.** O motivo "maçante", a falta de autodisciplina, o prazer de comentar, os ~5% e a hipótese de que comentar primeiro é mais rápido são opinião ou estimativa do autor.

## Entities & Concepts Touched

- [[wiki/entities/john-ousterhout]]
- [[wiki/sources/filosofia-do-design-de-software-livro-completo]]
- [[wiki/sources/filosofia-do-design-de-software-cap-12-por-que-escrever-comentarios]]
- [[wiki/sources/filosofia-do-design-de-software-cap-13-comentarios-devem-descrever-o-que-nao-e-obvio]]
- [[wiki/sources/filosofia-do-design-de-software-cap-14-escolhendo-nomes]]
- [[wiki/concepts/comentarios-como-ferramenta-de-design]]
- [[wiki/concepts/red-flags-de-design]]
- [[wiki/concepts/modulo-profundo]]
- [[wiki/concepts/abstracao]]
- [[wiki/concepts/interface-formal-e-informal]]
- [[wiki/concepts/programacao-tatica-vs-estrategica]]
- [[wiki/concepts/projetar-duas-vezes]]
- [[wiki/concepts/complexidade-incremental]]
- [[wiki/concepts/tdd]]
- [[wiki/concepts/living-documentation]]

## Open Questions

- A 15.3 usa o comprimento do comentário de interface completo como medida de profundidade. Dá para tornar isso um indicador num code review (palavras de comentário de interface por linha de implementação, por exemplo) sem que vire meta e estimule comentários incompletos, justamente o caso que a própria 15.3 exclui?
- As contas de custo da 12.2 (~10%) e da 15.5 (~5%) usam premissas diferentes. Alguma medição de tempo de digitação × tempo total de desenvolvimento sustenta qualquer uma das duas?
- Com assistentes de código que geram o corpo do método a partir de assinatura e comentário, escrever o comentário de interface primeiro vira também a especificação para a IA. Isso reforça o processo do cap. 15 ou só desloca o "improviso" para o prompt? (pergunta da wiki, sem fonte)

## Raw Quotes

> "Quando o código está finalizado, os comentários também estão. Nunca há um acúmulo de comentários não escritos."

> "Comentários funcionam como um canário na mina de carvão da complexidade."

> "se o comentário da interface precisa descrever todos os principais recursos da implementação, então o método é raso."

## Próximo capítulo

[[wiki/sources/filosofia-do-design-de-software-cap-16-modificando-codigo-existente]]: o cap. 16 sai do momento da escrita e vai para a manutenção. Se o cap. 15 diz quando escrever o comentário (antes do código), o 16 diz onde pô-lo para que continue certo: perto do código, uma vez só, e mais abstrato quanto mais longe estiver.
