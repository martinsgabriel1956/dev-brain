---
type: source
title: "A Filosofia do Design de Software — Cap. 14: Escolhendo Nomes"
aliases: ["philosophy of software design cap 14", "ousterhout capítulo 14", "choosing names", "escolhendo nomes", "bug do block sprite", "nomes precisos e consistentes"]
date_created: 2026-12-02
date_updated: 2026-12-03
source_file: /home/gabriel-martins/Documentos/dev-brain/raw/filosofia-do-design-de-software-cap-14-escolhendo-nomes.md
source_url: ""
author: "John Ousterhout (tradução do usuário)"
date_published: "2018 (1ª ed.), 2021 (2ª ed.)"
date_ingested: 2026-12-02
source_count: 0
tags: [design, ousterhout, traducao, naming, consistencia, abstracao, red-flag, go, complexidade]
skill: tech-mentor-backend
status: stable
---

## TL;DR

Tradução do usuário do capítulo 14 de *A Philosophy of Software Design*, de [[wiki/entities/john-ousterhout]]. Nomes são documentação e uma forma de [[wiki/concepts/abstracao]]: um bom nome cria na cabeça do leitor uma imagem do que a coisa é e do que ela não é (14.2). O capítulo abre com o bug mais difícil que o autor já corrigiu: no Sprite, `block` servia para bloco físico de disco e para bloco lógico de arquivo, e a troca zerou um bloco alheio; levou seis meses para achar (14.1). Bons nomes têm duas propriedades. **Precisão** (14.3): nada de `getCount`, `x`/`y`, `blinkStatus`, `result` num método sem retorno; booleanos são predicados (`cursorVisible`); `i`/`j` só em laços curtos; nome específico demais (`selection`) também erra. Dois sinais de alerta: **Nome Vago** e **Dificuldade em Escolher o Nome**. **Consistência** (14.4): um nome por propósito, só para ele, com propósito estreito o bastante. Palavras extras saem (14.5): `fileObject`, notação húngara, `fileBlock` dentro de `File`. A 14.6 discorda do estilo Go de nomes curtos e concorda com uma regra de Andrew Gerrand: quanto mais longe a declaração do uso, mais longo o nome. Ver [[wiki/concepts/naming]].

## Key Claims

**Claim:** A escolha de nomes é um caso de [[wiki/concepts/complexidade-incremental]]: um nome medíocre isolado quase não pesa, mas um sistema tem milhares de variáveis, e bons nomes em todas mudam a complexidade do conjunto.
**Evidence:** Introdução do capítulo. Nomes ruins "criam ambiguidades e mal-entendidos que podem resultar em bugs"; bons nomes reduzem a necessidade de outra documentação.
**Confidence:** alta quanto ao argumento; sem medição.

**Claim:** No Sprite (fim dos anos 1980), o sistema de arquivos usava `block` para número de bloco físico no disco e para número de bloco lógico dentro de um arquivo. Num ponto, uma variável com bloco lógico foi usada onde se esperava um físico, e um bloco não relacionado do disco foi sobrescrito com zeros. O autor levou seis meses para achar o bug.
**Evidence:** 14.1. Os alunos de pós-graduação desistiram; o autor chama bug não resolvido de "insulto pessoal intolerável". Só a instrumentação, que localizou a corrupção numa instrução, quebrou o "bloqueio mental criado pelo nome". Ver [[wiki/concepts/naming]].
**Confidence:** alta (relato em primeira pessoa).

**Claim:** Várias pessoas leram o código com defeito e não viram o erro: ao ver `block` usado como bloco físico, assumiam por reflexo que ele continha um bloco físico. Com `fileBlock` e `diskBlock`, o erro seria "improvável", porque o programador saberia que `fileBlock` não cabia ali. Melhor ainda: tipos distintos para os dois blocos, para que não pudessem ser trocados.
**Evidence:** 14.1, terceiro parágrafo. O texto separa as duas defesas: nomes tornam o erro improvável; tipos o tornam impossível. Ver [[wiki/concepts/sistema-de-tipos]] e [[wiki/concepts/primitive-obsession]].
**Confidence:** alta.

**Claim:** `block` não é um nome horrível; é "razoavelmente próximo" das duas coisas que nomeia. É esse o problema: desenvolvedores usam o primeiro nome que serve mais ou menos. Vale gastar tempo extra para nomes precisos, inequívocos e intuitivos, e com prática isso fica rápido.
**Evidence:** 14.1, último parágrafo; retomado na 14.7.
**Confidence:** alta quanto ao texto; "a atenção extra se pagará rapidamente" é opinião.

**Claim:** O objetivo de um nome é criar uma imagem na mente do leitor. Teste: quem vê o nome isolado, sem declaração, documentação ou uso, adivinha a que ele se refere? Há outro nome com imagem mais clara? Como nomes passam a ser pouco práticos acima de duas ou três palavras, o desafio é achar as poucas palavras que capturam o mais importante.
**Evidence:** 14.2, primeiro parágrafo.
**Confidence:** alta.

**Claim:** Nomes são uma forma de abstração: dão uma maneira simplificada de pensar numa entidade mais complexa, concentrando a atenção no importante e omitindo o resto.
**Evidence:** 14.2, segundo parágrafo. Liga o capítulo ao critério de abstração dos caps. 4 e 13 ([[wiki/concepts/abstracao]]).
**Confidence:** alta.

**Claim:** Bons nomes têm duas propriedades: precisão e consistência. O problema mais comum é o nome genérico ou vago demais. `IndexletManager::getCount` (contagem de quê?) fica melhor como `numActiveIndexlets`, que o leitor adivinha sem a documentação.
**Evidence:** 14.3, primeiro exemplo (C++). Sinal de alerta **Nome Vago**: um nome amplo o bastante para várias coisas transmite pouco e facilita o uso incorreto ([[wiki/concepts/red-flags-de-design]]).
**Confidence:** alta.

**Claim:** Exemplos de projetos de estudantes: `x`/`y` para posição de caractere no arquivo (lidos como pixels na tela; melhor `charIndex`/`lineIndex`); `blinkStatus` ("status" não diz o que `true` significa e "blink" não diz o que pisca; melhor `cursorVisible`); `VOTED_FOR_SENTINEL_VALUE` (diz que é especial, não o quê; melhor `NOT_YET_VOTED`); `result` num método sem retorno (falsa impressão de valor de retorno; melhor `mergedLine` ou `totalChars`).
**Evidence:** 14.3, lista. `result` é aceitável quando o método de fato retorna o valor. Regra geral: nomes de variáveis booleanas devem ser predicados.
**Confidence:** alta.

**Claim:** No kernel do Linux, `struct socket` e `struct sock` são parecidos demais para lembrar qual é qual; `struct sock` contém um `struct socket` como primeiro elemento e é na prática uma subclasse. Nomes como `struct sock_base` e `struct inet_sock` seriam fáceis de distinguir e mostrariam a relação.
**Evidence:** 14.3, último item da lista. `[external, não verificado nesta sessão]` No kernel atual, `struct socket` guarda um ponteiro `sk` para `struct sock`, e quem embute `struct sock` como primeiro membro é `struct inet_sock`, que já existe com esse nome (https://elixir.bootlin.com/linux/latest/source/include/linux/net.h, https://elixir.bootlin.com/linux/latest/source/include/net/inet_sock.h). A descrição do livro pode estar simplificada; o argumento sobre nomes parecidos não depende dela.
**Confidence:** alta quanto à crítica de nomes; média quanto à descrição da estrutura.

**Claim:** A regra da precisão tem exceções: `i` e `j` servem para laços de poucas linhas, porque quem vê todo o escopo da variável entende seu significado pelo código. Se o laço não cabe na tela, ou o significado é difícil de deduzir, o nome precisa ser mais descritivo.
**Evidence:** 14.3, exemplo `for (i = 0; i < numLines; i++)`. Mesma ideia da regra de Gerrand citada na 14.6.
**Confidence:** alta.

**Claim:** Um nome também pode ser específico demais. Em `void delete(Range selection)`, `selection` sugere o texto selecionado na interface, mas o método apaga qualquer intervalo; o argumento deveria se chamar `range`.
**Evidence:** 14.3. É o contrário do nome vago: a imagem criada é mais estreita que a coisa. Liga-se ao cap. 6 (métodos de uso geral, [[wiki/concepts/modulo-de-proposito-geral]]).
**Confidence:** alta.

**Claim:** Dificuldade em achar um nome preciso, intuitivo e curto é sinal de que a variável talvez não tenha definição ou propósito claro, por exemplo uma variável representando várias coisas. Separá-la pode simplificar cada parte. Escolher nomes melhora o design ao expor pontos fracos.
**Evidence:** 14.3, fim. Sinal de alerta **Dificuldade em Escolher o Nome** ([[wiki/concepts/red-flags-de-design]]). O próprio `block` era uma variável para duas coisas.
**Confidence:** alta.

**Claim:** Consistência: para cada uso recorrente (números de bloco num sistema de arquivos), escolha um nome e use-o em todo lugar. Reduz a [[wiki/concepts/carga-cognitiva]] como reutilizar uma classe comum: o leitor reaproveita o que aprendeu num contexto em outro.
**Evidence:** 14.4, primeiro parágrafo.
**Confidence:** alta.

**Claim:** Consistência tem três requisitos: sempre usar o nome comum para o propósito; nunca usá-lo para outra coisa; e o propósito ser estreito o bastante para que todas as variáveis com o nome se comportem igual. O bug do `block` violou o terceiro.
**Evidence:** 14.4, segundo parágrafo.
**Confidence:** alta.

**Claim:** Quando há várias variáveis do mesmo tipo geral, use o nome comum com um prefixo de distinção: `srcFileBlock` e `dstFileBlock`. Em laços, se usar `i` e `j`, sempre `i` no mais externo e `j` no aninhado.
**Evidence:** 14.4, terceiro e quarto parágrafos.
**Confidence:** alta.

**Claim:** Cada palavra do nome deve informar algo. Substantivos genéricos (`fileObject`: há arquivos que não são objetos?) só poluem e causam mais quebras de linha. Informação de tipo no nome (`filePtr`, notação húngara como `arru8NumberList`) o autor já usou e não recomenda mais: a IDE mostra o tipo.
**Evidence:** 14.5, primeiro e segundo parágrafos. A N.T. define notação húngara como prefixo que indica "intenção ou tipo". `[external]` Joel Spolsky distingue a "Apps Hungarian" original (prefixo de **tipo semântico**, como `us` para *string* insegura) da "Systems Hungarian" (prefixo de tipo da linguagem) e defende só a primeira (https://www.joelonsoftware.com/2005/05/11/making-wrong-code-look-wrong/). A crítica da 14.5 mira a segunda; `fileBlock`/`diskBlock` da 14.1 é, na prática, a primeira. Ver [[wiki/entities/microsoft]].
**Confidence:** alta quanto ao texto.

**Claim:** Variável de instância que repete o nome da classe (`fileBlock` na classe `File`) é palavra supérflua: chame de `block`, a menos que a classe tenha blocos de tipos diferentes.
**Evidence:** 14.5, último parágrafo. Ver Contradições: atrito com a regra de consistência da 14.4.
**Confidence:** alta.

**Claim:** Andrew Gerrand, da equipe do Go, defende nomes curtos, muitas vezes de uma letra ("nomes longos obscurecem o que o código faz"), com o exemplo de `RuneCount` (`b`, `i`, `n`). O autor não acha a versão longa (`buffer`, `index`, `count`) mais difícil e diz que `count` dá pista melhor que `n`: com `n`, leu o código inteiro para descobrir o que era. Se `n` for usado em todo o sistema só para contagens, o nome curto funciona.
**Evidence:** 14.6, dois blocos de código Go e o parágrafo seguinte. A nota de rodapé 1 do original (a palestra) não veio na tradução. `[external]` A palestra é "What's in a name?" (2014), https://talks.golang.org/2014/names.slide; o guia de revisão do Go diz que nomes de variáveis "devem ser curtos em vez de longos" (https://go.dev/wiki/CodeReviewComments#variable-names). Não conferidos nesta sessão. Ver [[wiki/concepts/go-fundamentos]].
**Confidence:** alta quanto ao texto do capítulo.

**Claim:** A cultura Go incentiva o mesmo nome curto para coisas diferentes (`ch` para caractere ou canal; `d` para dados, diferença ou distância). Para o autor, isso tende a causar o mesmo tipo de erro do `block`.
**Evidence:** 14.6, terceiro parágrafo. É a violação do segundo requisito de consistência da 14.4.
**Confidence:** alta quanto à posição do autor; sem dado sobre bugs em Go.

**Claim:** A legibilidade é determinada pelos leitores, não pelos escritores. Se leitores reclamam de código enigmático, use nomes mais longos; se reclamarem dos longos, o autor diz que usará mais curtos. Concorda com Gerrand num ponto: quanto maior a distância entre a declaração e os usos, mais longo o nome deve ser.
**Evidence:** 14.6, dois últimos parágrafos. Mesma regra que a 2.1 dá para complexidade e a 13.8 para comentários ([[wiki/concepts/codigo-lido-mais-que-escrito]], [[wiki/concepts/code-review]]). A sugestão de buscar "go language short names" é anedótica.
**Confidence:** alta.

**Claim:** Bons nomes tornam o código óbvio: o primeiro palpite de quem vê a variável, sem pensar muito, está certo. Escolher nomes é um caso da mentalidade de investimento do cap. 3, e a própria habilidade também é investimento: no começo é lento; com prática, quase não custa.
**Evidence:** 14.7. Ver [[wiki/concepts/programacao-tatica-vs-estrategica]].
**Confidence:** alta quanto ao texto; a curva de aprendizado é relato do autor.

## Contradições e nuances com a wiki

- **Nome não torna o erro impossível de compilar.** [[wiki/concepts/naming]] dizia que `fileBlock` e `diskBlock` "teriam tornado o erro impossível de compilar". O texto diz "improvável" para os nomes e reserva a impossibilidade aos tipos distintos. Corrigido na página.
- **Consistência (14.4) × palavras extras (14.5).** A 14.4 dá `fileBlock` como o nome comum para índice de bloco em arquivo, a usar em todo lugar; a 14.5 manda chamar de `block` a mesma variável dentro da classe `File`. O texto não resolve. Uma leitura possível: dentro de `File`, o contexto já faz o papel do prefixo, e o terceiro requisito (todas as variáveis com o nome se comportam igual) vale dentro da classe. Mas um `grep` por `fileBlock` deixa de achar o campo ([[wiki/concepts/codigo-grepavel]]).
- **Limite de duas ou três palavras.** A 14.2 diz que nomes ficam pouco práticos acima disso; reforça a crítica do cap. 12.6 a `isLeastRelevantMultipleOfNextLargerPrimeFactor` (*Clean Code*) e contrasta com alternativas da própria wiki como `processPaymentWebhook` (ok) e `userProfileMetadata` (ok), mas não com `LEGAL_BEER_BUYING_AGE_GERMANY` em [[wiki/sources/9-code-smells-como-identificar-codigo-ruim]] (cinco palavras).
- **Booleanos como predicados.** Bate com a regra `is`/`has` do JavaScript Ninja ([[wiki/sources/javascript-ninja-dom-propriedades-de-no-parte-2]]); Ousterhout usa um adjetivo (`cursorVisible`), não um prefixo.
- **Resumo do livro completo confere.** [[wiki/sources/filosofia-do-design-de-software-livro-completo]] resume o cap. 14 corretamente (bug do `block`, precisão e consistência, Gerrand, `ch`/`d`). O "bug de 6 meses" é o tempo para achar, não a idade do bug.
- **Tradução.** Os dois quadros saem como "Sinal de Alerta", sem a variação dos caps. 5, 9 e 13. A N.T. da 14.3 diz manter "loops", mas a 14.3 escreve "laços" e a 14.4 "loops". A N.T. da 14.6 cita *Rune* e *channel*.
- **Sem dados.** Seis meses de caça ao bug é relato; "a atenção extra se pagará rapidamente" e a crítica à cultura Go são opinião, sem medição de bugs.

## Entities & Concepts Touched

- [[wiki/entities/john-ousterhout]]
- [[wiki/entities/microsoft]]
- [[wiki/sources/filosofia-do-design-de-software-livro-completo]]
- [[wiki/sources/filosofia-do-design-de-software-cap-13-comentarios-devem-descrever-o-que-nao-e-obvio]]
- [[wiki/concepts/naming]]
- [[wiki/concepts/red-flags-de-design]]
- [[wiki/concepts/abstracao]]
- [[wiki/concepts/complexidade-incremental]]
- [[wiki/concepts/carga-cognitiva]]
- [[wiki/concepts/sistema-de-tipos]]
- [[wiki/concepts/primitive-obsession]]
- [[wiki/concepts/programacao-tatica-vs-estrategica]]
- [[wiki/concepts/codigo-lido-mais-que-escrito]]
- [[wiki/concepts/go-fundamentos]]
- [[wiki/concepts/codigo-grepavel]]
- [[wiki/concepts/modulo-de-proposito-geral]]
- [[wiki/concepts/code-review]]

## Próximo capítulo

[[wiki/sources/filosofia-do-design-de-software-cap-15-escreva-os-comentarios-primeiro]]: o cap. 15 volta aos comentários. Seu quadro **Difícil de Descrever** é o par, para comentários, do **Dificuldade em Escolher o Nome** da 14.3.

## Retomado no cap. 17

[[wiki/sources/filosofia-do-design-de-software-cap-17-consistencia]] abre a lista de níveis de consistência (17.1) pelos nomes, remetendo à 14.4, e generaliza a regra para estilo, interfaces, padrões e invariantes. A 17.3 usa o caso do `block` como exemplo de consistência demais: o mesmo nome para coisas de fato diferentes ([[wiki/concepts/consistencia-no-design-de-software]]).

## Open Questions

- A 14.1 diz que tipos distintos seriam melhores que nomes distintos. Em C (a linguagem do Sprite), `typedef int FileBlock` não impede a troca; seria preciso `struct` de um campo. Quanto custa essa disciplina em linguagens sem *newtype* barato, e quando o nome basta?
- O critério da 14.6 é reclamação de leitores. Como medir isso num time sem virar gosto pessoal? Revisões de código registram "não entendi o nome" com frequência suficiente para servir de dado?
- Consistência exige um vocabulário compartilhado ("sempre `fileBlock`"). Onde esse vocabulário fica escrito? É o mesmo problema de lugar do `designNotes` ([[wiki/concepts/documentacao-intermodular]]) ou da linguagem ubíqua do DDD?

## Raw Quotes

> "Se nomes de variáveis diferentes tivessem sido usados para os diferentes tipos de blocos, como `fileBlock` e `diskBlock`, é improvável que o erro tivesse acontecido"

> "a legibilidade deve ser determinada pelos leitores, e não pelos escritores."

> "Quanto maior a distância entre a declaração de um nome e seus usos, mais longo o nome deve ser."
