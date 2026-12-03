---
type: source
title: "A Filosofia do Design de Software — Cap. 16: Modificando Código Existente"
aliases: ["philosophy of software design cap 16", "ousterhout capítulo 16", "modifying existing code", "modificando código existente", "stay strategic", "mantenha-se estratégico", "maintaining comments", "mantendo os comentários"]
date_created: 2026-12-02
date_updated: 2026-12-03
source_file: /home/gabriel-martins/Documentos/dev-brain/raw/filosofia-do-design-de-software-cap-16-modificando-codigo-existente.md
source_url: ""
author: "John Ousterhout (tradução do usuário)"
date_published: "2018 (1ª ed.), 2021 (2ª ed.)"
date_ingested: 2026-12-02
source_count: 0
tags: [design, ousterhout, traducao, refatoracao, comentarios, documentacao, manutencao, tech-debt, controle-de-versao, duplicacao]
skill: tech-mentor-backend
status: stable
---

## TL;DR

Tradução do usuário do capítulo 16 de *A Philosophy of Software Design*, de [[wiki/entities/john-ousterhout]]. O design de um sistema maduro vem mais das mudanças feitas ao longo da evolução do que da concepção inicial; o capítulo trata de não deixar a complexidade entrar nessas mudanças. Duas partes. **16.1, mantenha-se estratégico:** a pergunta "qual a menor alteração que resolve?" é [[wiki/concepts/programacao-tatica-vs-estrategica|programação tática]]; o ideal é que, ao fim de cada alteração, o sistema tenha a estrutura que teria se tivesse sido projetado desde o início com ela em mente. "Se você não está melhorando o design, provavelmente o está piorando." **16.2 a 16.6, mantendo os comentários:** comentário perto do código que descreve (no arquivo de código, não no `.h`; espalhado pelo escopo mais restrito); informação útil no futuro vai no código, não na mensagem de commit; cada decisão documentada uma única vez, com referências curtas nos outros lugares (inclusive para documentação externa); revisar o diff antes do commit; comentários de alto nível sobrevivem melhor a mudanças. Ver [[wiki/concepts/refatoracao]] e [[wiki/concepts/comentarios-como-ferramenta-de-design]].

## Key Claims

**Claim:** Não dá para conceber o design correto de um sistema desde o início. O design de um sistema maduro é determinado mais pelas mudanças feitas durante a evolução do que pela concepção inicial; por isso, evitar complexidade nas modificações importa tanto quanto no design inicial.
**Evidence:** Introdução do capítulo, que retoma o cap. 1 (desenvolvimento iterativo e incremental; [[wiki/concepts/modelo-cascata-vs-desenvolvimento-incremental]]).
**Confidence:** alta quanto ao argumento; sem dado.

**Claim:** Ao mexer em código existente, a mentalidade típica é "qual a menor alteração possível que resolve o meu problema?", às vezes justificada pelo medo de que mudanças maiores tragam bugs. Isso é programação tática: cada alteração mínima introduz casos especiais, dependências ou outras formas de complexidade, e os problemas se acumulam a cada passo.
**Evidence:** 16.1, segundo parágrafo. É a [[wiki/concepts/complexidade-incremental]] do cap. 2 aplicada à manutenção.
**Confidence:** alta quanto ao argumento; o motivo "medo de bugs" é observação do autor.

**Claim:** "Idealmente, quando você terminar cada alteração, o sistema deverá ter a estrutura que teria se você o tivesse projetado desde o início com essa alteração em mente." Para isso, resistir à correção rápida, perguntar se o design atual ainda é o melhor dada a mudança e, se não for, refatorar.
**Evidence:** 16.1, terceiro parágrafo (em negrito no texto). Confere com o resumo em [[wiki/sources/filosofia-do-design-de-software-livro-completo]] e com [[wiki/concepts/refatoracao]].
**Confidence:** alta.

**Claim:** É a mentalidade de investimento (cap. 3, "página 15" no original): tempo extra para refatorar deixa o sistema mais limpo, acelera o desenvolvimento e paga o esforço. Mesmo quando a alteração não exige refatoração, vale corrigir imperfeições de design encontradas no caminho. "Se você não está melhorando o design, provavelmente o está piorando."
**Evidence:** 16.1, quarto e quinto parágrafos. É o investimento reativo da 3.2 ([[wiki/sources/filosofia-do-design-de-software-cap-03-codigo-funcional-nao-e-suficiente]]) e a mesma disciplina da [[wiki/concepts/boy-scout-rule]], com uma afirmação mais forte: não existe mudança neutra.
**Confidence:** alta quanto ao texto; o "provavelmente piorando" é opinião sem medição.

**Claim:** O investimento pode esbarrar na realidade comercial. Se refatorar "do jeito certo" levar três meses e a solução rápida e malfeita duas horas, talvez seja preciso ir pela rápida, sobretudo com prazo apertado; e uma refatoração que cria incompatibilidades para muitas pessoas e equipes pode não ser viável.
**Evidence:** 16.1, sexto parágrafo. A N.T. registra que *quick and dirty fix* virou "solução rápida e malfeita" e que no Brasil se diz "gambiarra"; *quick fix* virou "correção rápida".
**Confidence:** alta.

**Claim:** Mesmo assim, resista às concessões: pergunte "isso é o melhor que posso fazer para um design limpo, dadas as restrições?"; procure uma alternativa quase tão limpa que caiba em dias; se não der, peça tempo ao chefe para voltar ao assunto depois do prazo. Toda organização deveria reservar uma pequena fração do esforço total para limpeza e refatoração.
**Evidence:** 16.1, sétimo parágrafo. O livro não diz qual fração. Ver [[wiki/concepts/tech-debt-como-ferramenta]].
**Confidence:** alta quanto à recomendação; sem dado de retorno.

**Claim:** Comentários desatualizados frustram o leitor e, se forem muitos, fazem desconfiar de todos. Com disciplina e algumas regras, mantê-los atualizados não exige esforço gigantesco.
**Evidence:** 16.2, primeiro parágrafo. Responde à desculpa "comentários ficam desatualizados" da 12.3 ([[wiki/sources/filosofia-do-design-de-software-cap-12-por-que-escrever-comentarios]]), que já remetia a este capítulo.
**Confidence:** alta quanto ao argumento.

**Claim:** Quanto mais longe o comentário está do código que descreve, menor a chance de ser atualizado. O comentário de interface de um método fica no arquivo de código, ao lado do corpo, e não junto da declaração no `.h` de C/C++, que o desenvolvedor não vê ao alterar o corpo.
**Evidence:** 16.2, segundo e terceiro parágrafos.
**Confidence:** alta quanto ao argumento.

**Claim:** O argumento "comentário de interface no cabeçalho, para o usuário não ter de abrir o código" não vale: o usuário não deveria ler nem um nem outro, e sim a documentação gerada por Doxygen ou Javadoc, ou a que a IDE mostra ao digitar o nome do método. A documentação fica onde for mais conveniente para quem mantém o código.
**Evidence:** 16.2, terceiro parágrafo. Ver [[wiki/concepts/javadoc-api-reference]] (navegação via IDE).
**Confidence:** alta quanto ao argumento.

**Claim:** Comentários de implementação não vão todos no topo do método. Cada um fica no escopo mais restrito que inclui todo o código a que se refere: um método de três fases ganha um comentário por fase, logo acima da primeira linha de cada uma. Um comentário no topo com a estratégia geral (as três fases em uma linha cada) também ajuda.
**Evidence:** 16.2, quarto parágrafo, com o exemplo "Fase 1: Encontrar candidatos viáveis / Fase 2: Atribuir uma pontuação / Fase 3: Escolher o melhor, e removê-lo".
**Confidence:** alta.

**Claim:** Quanto mais distante do código, mais abstrato o comentário deve ser, porque assim é menos provável que mudanças no código o invalidem.
**Evidence:** 16.2, último parágrafo. A 16.6 generaliza a mesma ideia.
**Confidence:** alta quanto ao argumento.

**Claim:** Informação detalhada sobre uma alteração posta só na mensagem de commit raramente é achada: quem precisa dela dificilmente pensa em vasculhar o log, e achar a mensagem exata é tedioso. Se desenvolvedores vão precisar da informação no futuro, ela vai no código; uma cópia no commit é opcional.
**Evidence:** 16.3. Exemplo: o problema sutil que motivou uma mudança, se não estiver no código, deixa alguém desfazer a mudança e "recriar um bug". O princípio é pôr a documentação onde o desenvolvedor tem mais chance de vê-la. A N.T. mantém "log de commits". Ver [[wiki/concepts/atomic-commits]] e [[wiki/concepts/git]].
**Confidence:** alta quanto ao argumento; "improvável que pense em vasculhar" é observação sem dado.

**Claim:** Documente cada decisão de design exatamente uma vez. Se a decisão afeta vários lugares, escolha o mais óbvio; para um comportamento complexo de uma variável usada em vários pontos, o comentário da declaração da variável.
**Evidence:** 16.4, primeiro parágrafo. É [[wiki/concepts/dry]] aplicado à documentação.
**Confidence:** alta.

**Claim:** Sem lugar óbvio, crie um arquivo `designNotes` (13.7) ou escolha o melhor lugar disponível, e ponha referências curtas nos outros pontos: "Veja o comentário em xyz". Uma referência obsoleta se denuncia, porque o comentário não está onde ela aponta e o histórico de versão mostra o que aconteceu; uma cópia duplicada e desatualizada não dá sinal nenhum.
**Evidence:** 16.4, segundo parágrafo. O cap. 16 retoma o `designNotes` remetendo à 13.7, mas não traz o exemplo dos zumbis do RAMCloud, que é só da 13.7 ([[wiki/concepts/documentacao-intermodular]]).
**Confidence:** alta.

**Claim:** Não documente as decisões de um módulo em outro: nada de comentário antes de uma chamada explicando o que o método chamado faz. Quem quiser saber lê o comentário de interface, que boas ferramentas mostram ao selecionar o nome ou passar o mouse.
**Evidence:** 16.4, terceiro parágrafo.
**Confidence:** alta.

**Claim:** Informação já documentada fora do programa não se repete dentro dele; referencia-se. Uma classe que implementa HTTP leva um comentário curto com a URL da especificação; métodos que implementam comandos descritos no manual do usuário levam "Implementa o comando Foo; veja o manual do usuário para mais detalhes". O leitor precisa achar toda a documentação, mas você não precisa escrever toda ela.
**Evidence:** 16.4, últimos parágrafos.
**Confidence:** alta.

**Claim:** Antes de cada commit, reserve alguns minutos para revisar todas as mudanças e conferir se cada uma está refletida na documentação. A revisão também pega código de depuração esquecido e TODOs não resolvidos.
**Evidence:** 16.5, parágrafo único. Ver [[wiki/concepts/code-review]]: é uma autorrevisão antes da revisão dos outros.
**Confidence:** alta quanto à recomendação.

**Claim:** Comentários mais abstratos que o código são mais fáceis de manter: não refletem detalhes, então pequenas alterações não os afetam, só mudanças no comportamento geral. Alguns comentários precisam ser detalhados e precisos (cap. 13), mas em geral os mais úteis, os que não repetem o código, também são os mais fáceis de manter.
**Evidence:** 16.6, parágrafo único. Liga-se à distinção precisão × intuição da 13.3/13.4 ([[wiki/sources/filosofia-do-design-de-software-cap-13-comentarios-devem-descrever-o-que-nao-e-obvio]]).
**Confidence:** alta quanto ao argumento.

## Contradições e nuances com a wiki

- **`designNotes` e o cap. 16, resolvido.** O ingest do cap. 13 registrou que [[wiki/concepts/refatoracao]] e [[wiki/concepts/comentarios-como-ferramenta-de-design]] punham o `designNotes` e os zumbis do RAMCloud entre as regras do cap. 16, e deixou em aberto se o 16 o retoma. Retoma, mas só de passagem: a 16.4 manda criar um `designNotes` "conforme descrito na Seção 13.7" quando não há lugar óbvio. Os zumbis não aparecem no cap. 16. O resumo em [[wiki/sources/filosofia-do-design-de-software-livro-completo]] fica meio certo: `designNotes` sim, zumbis não.
- **Mais forte que a Boy Scout Rule.** A [[wiki/concepts/boy-scout-rule]] pede deixar o código melhor do que encontrou. A 16.1 diz que não melhorar "provavelmente" é piorar, e mira o design do sistema, não só o trecho tocado. A skill lista a regra como estratégia de pagamento de dívida, ao lado de *Debt Sprint* e da proibição de "refactoring project de 6 meses com feature freeze" ([skill: tech-mentor-backend, `references/software-craftsmanship.md`]). O exemplo dos três meses da 16.1 vai no mesmo sentido: não parar tudo, buscar a alternativa de dias e agendar o resto. A "fração do esforço" da 16.1 lembra o Debt Sprint, mas Ousterhout não diz como alocar.
- **Prazo como justificativa.** [[wiki/sources/por-que-code-bases-degradam-estrategias-code-rot]] diz que prazo apertado não justifica gambiarra e só aceita o hotfix como exceção ([[wiki/concepts/boy-scout-rule]]). A 16.1 é mais tolerante: aceita a solução rápida quando o jeito certo custa meses e o prazo aperta. As duas convergem em exigir que a exceção seja rara e que o pagamento seja planejado.
- **Mensagem de commit × atomic commits.** [[wiki/concepts/atomic-commits]] e a skill (Conventional Commits; descrever a mudança no PR como "rubber duck") valorizam a mensagem de commit. A 16.3 não diz que ela é inútil: diz que não é o lugar da informação de que o mantenedor futuro precisa. São leitores diferentes: revisor e changelog de um lado, quem vai mexer no código de outro. Leitura da wiki.
- **`git blame` e ferramentas atuais.** A 16.3 supõe que achar o commit certo é tedioso. Hoje, `git blame` e extensões de IDE mostram o commit (e o PR) linha a linha, o que aproxima o log do código. Isso enfraquece o "ninguém vai procurar", mas não o caso do bug recriado: quem apaga a linha não vê o blame dela. Inferência da wiki, sem fonte.
- **Referência externa × ID de rastreador (cap. 13).** A pergunta aberta do cap. 13 ("citar o ID do rastreador contradiz 'documentação no código'?") tem resposta parcial: a 16.4 manda referenciar documentação externa em vez de copiá-la, então citar o rastreador é coerente. O argumento de que a referência obsoleta "se denuncia" vale para referências internas; um link externo que morre (migração de rastreador, URL quebrada) não tem histórico de versão para consultar. Leitura da wiki.
- **Mudança pequena de comportamento (cap. 12).** A pergunta aberta do cap. 12 (trocar `end` exclusivo por inclusivo invalida o comentário de interface) também fica meio respondida: a 16.6 diz que comentários abstratos só mudam com mudanças de comportamento, e esse caso é mudança de comportamento na interface. O comentário preciso do cap. 13 tem de mudar; nenhuma regra do cap. 16 evita isso, só a 16.5 (revisar o diff) ajuda a pegar.
- **Perto do código × `designNotes`.** A 16.2 diz que a distância mata o comentário; a 16.4 aceita o `designNotes`, que está longe. O próprio autor já tinha dado esse custo na 13.7. O cap. 16 trata o arquivo como último recurso, e a referência curta no código é o que o mantém visível.
- **Docs junto do código.** A skill lista "wiki que ninguém atualiza — documentação separada do código" como anti-padrão e "docs no repositório, mesma PR que o código" como prática ([skill: tech-mentor-backend, `references/software-craftsmanship.md`]). É a 16.2 numa escala maior. Ver [[wiki/concepts/living-documentation]].
- **Sem dados.** O medo de bugs como motivo, "se não melhora, piora", a fração de esforço para limpeza e "é improvável que procurem no log" são opinião ou observação do autor.

## Entities & Concepts Touched

- [[wiki/entities/john-ousterhout]]
- [[wiki/sources/filosofia-do-design-de-software-livro-completo]]
- [[wiki/sources/filosofia-do-design-de-software-cap-03-codigo-funcional-nao-e-suficiente]]
- [[wiki/sources/filosofia-do-design-de-software-cap-12-por-que-escrever-comentarios]]
- [[wiki/sources/filosofia-do-design-de-software-cap-13-comentarios-devem-descrever-o-que-nao-e-obvio]]
- [[wiki/concepts/refatoracao]]
- [[wiki/concepts/programacao-tatica-vs-estrategica]]
- [[wiki/concepts/boy-scout-rule]]
- [[wiki/concepts/tech-debt-como-ferramenta]]
- [[wiki/concepts/complexidade-incremental]]
- [[wiki/concepts/modelo-cascata-vs-desenvolvimento-incremental]]
- [[wiki/concepts/comentarios-como-ferramenta-de-design]]
- [[wiki/concepts/documentacao-intermodular]]
- [[wiki/concepts/dry]]
- [[wiki/concepts/atomic-commits]]
- [[wiki/concepts/git]]
- [[wiki/concepts/code-review]]
- [[wiki/concepts/javadoc-api-reference]]
- [[wiki/concepts/living-documentation]]

## Próximo capítulo

[[wiki/sources/filosofia-do-design-de-software-cap-17-consistencia]]: o cap. 17 trata de consistência. Põe um freio na 16.1: melhorar o design não inclui "melhorar" convenções existentes, que só se trocam com informação nova e atualização de todos os usos. E repete a ideia da 16.5 numa escala maior: o script pre-commit que barra *carriage returns* é uma revisão antes do commit feita por máquina.

## Open Questions

- A 16.1 pede que cada mudança deixe o sistema como se tivesse sido projetado com ela desde o início. Como saber, num code review, se uma mudança cumpriu isso, sem virar debate de gosto?
- Com `git blame` e PRs ligados a cada linha na IDE, a mensagem de commit ainda é "o lugar onde o desenvolvedor raramente olha" (16.3)?
- Referências externas (URL da especificação, ID de rastreador) apodrecem sem histórico de versão. Vale guardar uma cópia do trecho essencial, contra a regra da 16.4, ou basta aceitar o risco?
- Assistentes de código costumam escrever o comentário antes da chamada explicando o que o método chamado faz, justamente o que a 16.4 proíbe. Revisar o diff (16.5) é suficiente para pegar isso? (pergunta da wiki, sem fonte)

## Raw Quotes

> "Idealmente, quando você terminar cada alteração, o sistema deverá ter a estrutura que teria se você o tivesse projetado desde o início com essa alteração em mente."

> "Se você não está melhorando o design, provavelmente o está piorando."

> "o log de commits raramente é esse lugar."
