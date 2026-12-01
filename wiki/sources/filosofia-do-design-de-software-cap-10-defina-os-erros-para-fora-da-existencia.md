---
type: source
title: "A Filosofia do Design de Software — Cap. 10: Defina os Erros Para Fora da Existência"
aliases: ["philosophy of software design cap 10", "ousterhout capítulo 10", "define errors out of existence capítulo", "defina os erros para fora da existência", "elimine os erros por definição"]
date_created: 2026-12-01
date_updated: 2026-12-01
source_file: /home/gabriel-martins/Documentos/dev-brain/raw/filosofia-do-design-de-software-cap-10-defina-os-erros-para-fora-da-existencia.md
source_url: ""
author: "John Ousterhout (tradução do usuário)"
date_published: "2018 (1ª ed.), 2021 (2ª ed.)"
date_ingested: 2026-12-01
source_count: 0
tags: [design, ousterhout, traducao, complexidade, excecoes, error-handling, api-design, modulo-profundo, resiliencia]
skill: tech-mentor-backend
status: stable
---

## TL;DR

Tradução do usuário do capítulo 10 de *A Philosophy of Software Design*, de [[wiki/entities/john-ousterhout]], com a introdução e as seções 10.1 a 10.10. Exceções são uma das piores fontes de complexidade: o código que as trata é mais difícil de escrever que o caso normal, cria novas exceções (secundárias), é verboso nas linguagens e quase nunca roda, então quase nunca funciona. Um estudo da USENIX OSDI 2014 atribui mais de 90% das falhas catastróficas em sistemas distribuídos a tratamento de erro incorreto. Programadores pioram o quadro com exceções desnecessárias, e o próprio autor dá o exemplo: o `unset` do Tcl. A lição é reduzir o número de lugares onde exceções precisam ser tratadas, com quatro técnicas. (1) **Eliminar por definição** (10.3 a 10.5): `unset` que "garante que a variável não existe", exclusão de arquivo aberto no Unix, `substring` que aceita índices fora do limite ([[wiki/concepts/definir-erros-para-fora-da-existencia]]). (2) **Mascarar** (10.6): tratar no nível baixo, como o TCP retransmitindo e o NFS travando à espera do servidor ([[wiki/concepts/mascaramento-de-excecoes]]). (3) **Agregar** (10.7): um tratador só no topo, como o despachante do servidor Web e a recuperação de *crash* do RAMCloud ([[wiki/concepts/agregacao-de-excecoes]]). (4) **Simplesmente travar** (10.8): abortar com diagnóstico em falta de memória, erro de E/S e inconsistência interna ([[wiki/concepts/let-it-crash]]). A 10.9 põe o limite: só se esconde a exceção cuja informação não importa fora do módulo. O [[wiki/sources/filosofia-do-design-de-software-livro-completo]] já resumia o capítulo; o texto confere e corrige um detalhe da wiki (o custo da promoção de erros no RAMCloud). Continua o cap. 9 ([[wiki/sources/filosofia-do-design-de-software-cap-09-melhor-juntos-ou-melhor-separados]]). O cap. 11 vem em seguida ([[wiki/sources/filosofia-do-design-de-software-cap-11-projete-duas-vezes]]).

## Key Claims

### Introdução

**Claim:** O tratamento de exceções é uma das piores fontes de complexidade, porque o código de condições especiais é mais difícil de escrever que o do caso normal, e desenvolvedores definem exceções sem pensar em como serão tratadas. A lição geral é reduzir o número de lugares onde exceções precisam ser tratadas; às vezes dá para mudar a semântica da operação de forma que o comportamento normal cubra todas as situações e não sobre condição excepcional para relatar.
**Evidence:** Introdução, parágrafo único. A N.T. explica a escolha de "Defina os Erros Para Fora da Existência" para o título.
**Confidence:** alta.

### 10.1 Por que exceções adicionam complexidade

**Claim:** "Exceção" é qualquer condição incomum que altere o fluxo normal de controle, com ou sem mecanismo formal: um método que devolve um valor especial dizendo que não concluiu também conta. As fontes: argumentos inválidos ou configuração errada do chamador; método invocado que não conclui (E/S falha, recurso indisponível); rede em sistema distribuído (pacotes perdidos ou atrasados, servidores lentos, *peers* inesperados); *bugs* e inconsistências internas detectados pelo próprio código.
**Evidence:** 10.1, primeiro e segundo parágrafos, lista de quatro itens. A definição é mais larga que a de [[wiki/concepts/excecao-vs-erro]], que reserva "exceção" para o imprevisível fora do controle da aplicação; ver Contradições.
**Confidence:** alta.

**Claim:** Diante de uma exceção há dois caminhos, ambos complicados: seguir em frente e concluir o trabalho (reenviar o pacote, recuperar de uma cópia redundante) ou abortar e reportar para cima. Abortar é difícil porque o estado pode estar inconsistente (estrutura inicializada pela metade), e o tratador precisa restaurar a consistência desfazendo o que foi feito.
**Evidence:** 10.1, quarto parágrafo. A N.T. liga "desfazendo" a *stack unwinding*.
**Confidence:** alta.

**Claim:** O tratamento cria novas exceções. Reenviar um pacote que só estava atrasado gera duplicata no destino; a cópia redundante também pode ter sido perdida; abortar vira outra exceção para o chamador. As exceções secundárias costumam ser mais sutis que as primárias, e em algum ponto é preciso tratar sem gerar mais.
**Evidence:** 10.1, quinto parágrafo. Leitura da wiki: a duplicata gerada pelo reenvio é o problema que [[wiki/concepts/idempotencia]] resolve do lado de quem recebe, e é por isso que [[wiki/concepts/retry-backoff]] tem idempotência como pré-requisito.
**Confidence:** alta.

**Claim:** O suporte das linguagens é verboso. No exemplo em Java que lê *tweets* serializados, cinco blocos `catch` (`FileNotFoundException`, `ClassNotFoundException`, `EOFException`, `IOException`, `ClassCastException`) ocupam mais linhas que a operação normal, sem contar o tratamento em si, e não se vê de onde vem cada exceção. Um `try` por linha deixaria isso claro, mas quebraria o fluxo e duplicaria tratadores.
**Evidence:** 10.1, trecho em Java e o parágrafo seguinte.
**Confidence:** alta.

**Claim:** Código de tratamento é difícil de testar (erros de E/S não se geram fácil em teste) e roda raramente em produção, então os *bugs* ficam escondidos até o dia em que ele é necessário: "código que não foi executado não funciona". Um estudo achou que mais de 90% das falhas catastróficas em sistemas distribuídos de uso intensivo de dados vieram de tratamento de erro incorreto.
**Evidence:** 10.1, dois últimos parágrafos; nota de rodapé ¹ (Ding Yuan et al., "Simple Testing Can Prevent Most Critical Failures", OSDI 2014). O número confere: 92% das falhas catastróficas vêm do "tratamento incorreto de erros não fatais sinalizados explicitamente no software", em 198 falhas relatadas por usuários de Cassandra, HBase, HDFS, Hadoop MapReduce e Redis; em 58% delas, testar o código de tratamento de erro teria achado o defeito [external: https://www.usenix.org/conference/osdi14/technical-sessions/presentation/yuan e https://www.eecg.utoronto.ca/~stumm/Papers/Yuan-OSDI-14.pdf; verificado por busca].
**Confidence:** alta.

### 10.2 Exceções demais

**Claim:** Programadores aprendem que detectar erros é importante e leem isso como "quanto mais, melhor", o que leva a um estilo superdefensivo e a exceções desnecessárias. O autor errou assim no Tcl: `unset` lançava erro para variável inexistente. Mas o uso mais comum de `unset` é limpar estado temporário de uma operação anterior, talvez interrompida no meio, e o mais simples é apagar tudo o que pode ter sido criado. Resultado: chamadas a `unset` envoltas em `catch` para ignorar o erro. O autor chama isso de um dos maiores erros que cometeu no design do Tcl.
**Evidence:** 10.2, primeiro e segundo parágrafos.
**Confidence:** alta.

**Claim:** Lançar exceção é uma forma de não resolver uma situação difícil e empurrar o problema para o chamador. O argumento de que isso dá poder ao chamador falha: se você não sabe o que fazer, o chamador provavelmente também não sabe.
**Evidence:** 10.2, terceiro parágrafo. A N.T. explica *punt the problem*. É a mesma crítica da introdução do cap. 8 ([[wiki/concepts/puxar-complexidade-para-baixo]]).
**Confidence:** alta.

**Claim:** Exceções fazem parte da interface da classe: muitas exceções dão interface complexa e classe mais rasa. A exceção é um elemento de interface particularmente caro porque se propaga por vários níveis e atinge os chamadores dos chamadores. "Lançar exceções é fácil; tratá-las é difícil": a complexidade está no tratamento, e a saída é reduzir o número de lugares onde se trata.
**Evidence:** 10.2, quarto e quinto parágrafos. Ver [[wiki/concepts/modulo-profundo]].
**Confidence:** alta.

### 10.3 Elimine os erros por definição

**Claim:** A melhor forma de eliminar a complexidade do tratamento de exceções é definir a API de modo que não haja exceção para tratar. No `unset`, basta trocar a definição: em vez de "excluir uma variável", "garantir que a variável não exista mais". Com a primeira definição, a variável inexistente impede o trabalho e o erro faz sentido; com a segunda, o trabalho já está feito e o método só retorna.
**Evidence:** 10.3. A N.T. traduz *define errors out of existence* como "elimine os erros por definição", diferente do título do capítulo. Ver [[wiki/concepts/definir-erros-para-fora-da-existencia]]. Leitura da wiki: é a semântica de `rm -f` e `mkdir -p` no shell, e de `DROP TABLE IF EXISTS` no SQL [external, confiança alta, conhecimento geral], e se parece com a [[wiki/concepts/idempotencia]] por definição do estado final, embora o livro não use a palavra.
**Confidence:** alta.

### 10.4 Exemplo: exclusão de arquivos no Windows

**Claim:** O Windows não deixa excluir um arquivo aberto por algum processo; o usuário caça o processo, encerra-o, ou reinicia a máquina. No Unix, excluir um arquivo aberto retorna sucesso: o nome sai do diretório (ninguém mais abre o arquivo antigo, e um novo com o mesmo nome pode ser criado), os processos que já o têm aberto continuam lendo e gravando, e os dados são liberados quando o último fecha.
**Evidence:** 10.4, primeiro e segundo parágrafos. Ver [[wiki/concepts/unix]] e [[wiki/concepts/windows]].
**Confidence:** alta quanto ao texto; ver Contradições sobre o Windows atual.

**Claim:** O Unix elimina dois erros: a exclusão não falha por arquivo em uso, e os processos que usam o arquivo não recebem exceção. Excluir na hora e invalidar os descritores abertos resolveria o primeiro criando o segundo. O autor diz nunca ter visto problema sério em deixar um processo usar um arquivo "condenado".
**Evidence:** 10.4, terceiro e quarto parágrafos.
**Confidence:** alta.

### 10.5 Exemplo: método substring do Java

**Claim:** `String.substring` lança `IndexOutOfBoundsException` se algum índice sai dos limites. Quando o autor quer os caracteres que se sobrepõem ao intervalo pedido, precisa ajustar cada índice para o limite antes da chamada, e uma linha vira 5 a 10. A API melhor: "retorna os caracteres da *string* (se houver) com índice maior ou igual a `beginIndex` e menor que `endIndex`". Ela fica bem definida para índices negativos e para `beginIndex > endIndex`, é mais simples e faz mais, ou seja, é mais profunda. Python retorna resultado vazio para fatias de listas fora dos limites.
**Evidence:** 10.5, primeiro e segundo parágrafos. Leitura da wiki: em Python a fatia parcialmente fora dos limites é truncada (`[1,2,3][1:10]` dá `[2, 3]`) e a totalmente fora dá vazia; o texto só menciona o segundo caso [external, confiança alta, comportamento da linguagem]. O `substring` do JavaScript também não lança, mas troca os argumentos quando `a > b`, o que não é a semântica proposta aqui (ver [[wiki/concepts/metodos-de-string-javascript]]).
**Confidence:** alta.

**Claim:** A objeção "lançar erro captura *bugs*" é respondida assim: a abordagem com erros pega alguns, mas a complexidade extra gera outros (código para evitar ou ignorar o erro, ou exceção inesperada quando alguém esquece). "No geral, a melhor maneira de reduzir *bugs* é tornar o software mais simples."
**Evidence:** 10.5, terceiro e quarto parágrafos. O autor não traz dado para a troca; é argumento.
**Confidence:** alta quanto ao texto; média quanto à afirmação empírica.

### 10.6 Mascarar exceções

**Claim:** Segunda técnica: detectar e tratar a condição num nível baixo, para que os níveis de cima não saibam dela. O TCP mascara a perda de pacotes reenviando-os dentro da própria implementação.
**Evidence:** 10.6, primeiro parágrafo. Ver [[wiki/concepts/mascaramento-de-excecoes]] e [[wiki/concepts/retry-backoff]].
**Confidence:** alta.

**Claim:** O NFS é o exemplo controverso: se o servidor trava ou não responde, o cliente reenvia indefinidamente e a aplicação fica travada até a operação concluir, com a mensagem "NFS server xyzzy not responding still trying" no console. Relatar a exceção seria pior: a aplicação sem arquivos não tem o que fazer; tentar de novo também travaria e é mais fácil fazê-lo num lugar só (a camada NFS) do que em toda chamada de toda aplicação ("um compilador não deveria ter que se preocupar com isso"); abortar faria os chamadores abortarem em cascata, derrubando o ambiente do usuário, que teria de reiniciar tudo quando o servidor voltasse. Mascarado, a aplicação continua sozinha quando o servidor volta, e o usuário pode abortá-la à mão.
**Evidence:** 10.6, segundo a quarto parágrafos. Leitura da wiki: o NFS real oferece as duas escolhas. A montagem `hard` (padrão) faz o que o livro descreve; a `soft` desiste após as tentativas e devolve erro à aplicação, e a página de manual avisa do risco de corrupção de dados com ela [external: man nfs(5), https://man7.org/linux/man-pages/man5/nfs.5.html; confiança alta, sem fetch].
**Confidence:** alta.

**Claim:** O mascaramento não serve sempre, mas quando serve dá classes mais profundas: interface menor (menos exceções para conhecer) e mais funcionalidade (o código que mascara). É um exemplo de puxar a complexidade para baixo.
**Evidence:** 10.6, último parágrafo. A N.T. traduz *pulling complexity downward* como "empurrar a complexidade para baixo", não como "puxe", que é o título do cap. 8 nesta tradução ([[wiki/concepts/puxar-complexidade-para-baixo]]).
**Confidence:** alta.

### 10.7 Agregação de exceções

**Claim:** Terceira técnica: tratar muitas exceções com um tratador só. No servidor Web, cada método de URL chama `getParameter`, que lança `NoSuchParameter`. Alunos envolveram cada chamada num `try/catch` próprio, todos gerando a mesma resposta de erro (Figura 10.1). Melhor deixar a exceção subir até o despachante e capturá-la lá, uma vez (Figura 10.2).
**Evidence:** 10.7, primeiro a quarto parágrafos e Figuras 10.1 e 10.2. Ver [[wiki/concepts/agregacao-de-excecoes]].
**Confidence:** alta.

**Claim:** A agregação vai além dos parâmetros ausentes: sintaxe inválida ("xyz" onde se esperava inteiro) e falta de permissão também viram resposta de erro e só diferem na mensagem. A mensagem é gerada onde a exceção é lançada e vai dentro dela; o tratador de topo só a copia para a resposta. O tratador sabe montar respostas HTTP de erro e nada sobre os erros; `getParameter` sabe extrair parâmetros e descrever as falhas de extração, e nada sobre HTTP. Novos métodos que lancem subclasses da mesma superclasse, com mensagem, entram sem mudar mais nada.
**Evidence:** 10.7, quinto e sexto parágrafos. Ver [[wiki/concepts/ocultamento-de-informacao]] e [[wiki/concepts/error-handling-estruturado]], que descreve o mesmo arranjo com um *error handler* global.
**Confidence:** alta.

**Claim:** Padrão geral para sistemas que processam requisições: uma exceção que aborta a requisição atual, limpa o estado e segue para a próxima, capturada num lugar perto do topo do laço de requisições, com subclasses por condição. Ela deve ser claramente diferente das exceções fatais para o sistema inteiro.
**Evidence:** 10.7, sétimo parágrafo. Leitura da wiki: a fronteira entre "aborta a requisição" e "fatal para o sistema" é a mesma que [[wiki/concepts/excecao-vs-erro]] traça entre erro de domínio e exceção.
**Confidence:** alta.

**Claim:** A agregação funciona melhor quando a exceção sobe vários níveis antes de ser tratada; o mascaramento, quando é tratada num método de baixo nível usado por muitos. São opostos quanto à propagação, mas iguais no princípio: pôr o tratador onde ele captura o maior número de exceções.
**Evidence:** 10.7, oitavo parágrafo.
**Confidence:** alta.

**Claim:** O RAMCloud "promove" erros pequenos a grandes: ao achar um objeto corrompido, em vez de restaurar só aquele objeto, derruba o servidor que o guarda e usa a recuperação de *crash*, que já tinha de existir. Menos mecanismos de recuperação, menos código, e a recuperação de *crash* passa a rodar mais vezes, então seus *bugs* aparecem e são corrigidos. O custo é que a recuperação fica consideravelmente mais cara, o que só é aceitável porque corrupção de objeto é rara; não faria sentido derrubar um servidor a cada pacote perdido.
**Evidence:** 10.7, nono a décimo primeiro parágrafos. Ver [[wiki/concepts/let-it-crash]]: a promoção é a lógica do supervisor que reinicia o processo em vez de consertar o estado. A agregação troca vários mecanismos específicos por um de uso geral ([[wiki/concepts/modulo-de-proposito-geral]]).
**Confidence:** alta.

### 10.8 Simplesmente travar?

**Claim:** Quarta técnica: para erros difíceis de tratar e raros, imprimir diagnóstico e abortar. `malloc` retorna `NULL` sem memória, e todo chamador teria de verificar; quem esquece desreferencia ponteiro nulo e o *crash* esconde a causa. Além disso, a aplicação não tem o que fazer sem memória (se tivesse memória sobrando, já a teria liberado), e hoje falta de memória quase sempre indica *bug*. A saída é `ckalloc`, que chama `malloc`, verifica e aborta com mensagem; a aplicação nunca chama `malloc` direto.
**Evidence:** 10.8, primeiro a quarto parágrafos. Ver [[wiki/concepts/fail-fast]] e [[wiki/concepts/let-it-crash]]. Leitura da wiki: `ckalloc` é também mascaramento por envoltório, com uma técnica dentro da outra: o erro é tratado num lugar só, embaixo, e o tratamento é abortar.
**Confidence:** alta.

**Claim:** Em C++ e Java, `new` lança exceção sem memória, e capturá-la tem pouco sentido porque o tratador provavelmente também alocaria. Outros casos em que abortar é sensato para a maioria dos programas: erro de E/S num arquivo aberto (falha física de disco), *socket* que não abre, estrutura de dados interna inconsistente (provável *bug*).
**Evidence:** 10.8, quinto e sexto parágrafos.
**Confidence:** alta.

**Claim:** Se travar é aceitável depende da aplicação. Um sistema de armazenamento replicado não deve abortar por erro de E/S: recuperar dados perdidos com as réplicas é parte do valor que ele entrega, mesmo com a complexidade que isso traz.
**Evidence:** 10.8, último parágrafo.
**Confidence:** alta.

### 10.9 Indo longe demais

**Claim:** Eliminar ou mascarar exceções só faz sentido se a informação da exceção não for necessária fora do módulo. Em `unset` e `substring` isso vale, e quem raramente se importa com o caso especial tem outros meios de descobrir. Contraexemplo: alunos fizeram um módulo de rede que capturava e descartava todo erro de rede, e as aplicações ficaram sem saber se mensagens se perderam ou se um servidor par caiu, o que impede construir aplicações robustas. Ali o módulo tem de expor as exceções, mesmo pagando em interface.
**Evidence:** 10.9, primeiro e segundo parágrafos. O caso dos alunos é o que [[wiki/concepts/excecao-vs-erro]] chama de mascarar o problema, e mostra que "mascarar" no sentido do livro (resolver embaixo) e "engolir" o erro são coisas diferentes ([[wiki/concepts/mascaramento-de-excecoes]]).
**Confidence:** alta.

**Claim:** Como em outras áreas do design, é preciso decidir o que importa: o que não importa deve ser escondido, quanto mais melhor; o que importa deve ser exposto. O cap. 21 volta ao tema.
**Evidence:** 10.9, último parágrafo. Ver [[wiki/concepts/decidir-o-que-importa]].
**Confidence:** alta.

### 10.10 Conclusão

**Claim:** Casos especiais de qualquer tipo dificultam o código e aumentam *bugs*; exceções são uma das maiores fontes deles. O melhor é redefinir a semântica para eliminar as condições de erro; o que não puder ser eliminado deve ser mascarado embaixo ou agregado num tratador mais genérico.
**Evidence:** 10.10. A conclusão cita três técnicas e deixa de fora a quarta (travar). Liga o capítulo a [[wiki/concepts/eliminar-casos-especiais]] (cap. 6).
**Confidence:** alta.

## Contradições e nuances com a wiki

- **Correção: o custo da promoção no RAMCloud.** [[wiki/concepts/definir-erros-para-fora-da-existencia]] dizia "recuperação um pouco mais cara para o caso raro". O texto diz que a promoção "eleva consideravelmente o custo da recuperação", aceitável só porque a corrupção é rara. Corrigido na página.
- **Duas definições de "exceção".** Para Ousterhout, exceção é qualquer condição incomum que desvie o fluxo, inclusive um valor de retorno especial e argumentos inválidos do chamador. [[wiki/concepts/excecao-vs-erro]] separa erro de domínio (previsível, resposta de erro) de exceção (imprevisível, [[wiki/concepts/let-it-crash]]). As duas taxonomias não brigam, mas a mesma palavra cobre coisas diferentes: o `NoSuchParameter` da 10.7 é "exceção" no livro e "erro de domínio" na outra página.
- **Dois sentidos de "mascarar".** [[wiki/concepts/excecao-vs-erro]] usa "mascarar o problema" como defeito (engolir a falha e seguir em estado ruim). No livro, mascarar é resolver a condição embaixo (o TCP de fato entrega os dados). O defeito da outra página é o caso "longe demais" da 10.9, não o mascaramento da 10.6.
- **"Travar" com dois sentidos na tradução.** Na 10.6, "travar" é *hang*: o NFS bloqueia a aplicação esperando o servidor. Na 10.8, "Simplesmente travar?" é *just crash*: abortar a aplicação. São comportamentos opostos (esperar para sempre e morrer na hora) com a mesma palavra; a wiki usa "abortar" para o segundo.
- **Nomes do princípio.** O próprio capítulo usa dois: "Defina os Erros Para Fora da Existência" (título) e "elimine os erros por definição" (10.3, 10.4). A wiki já tinha mais um, do cap. 1 ("desde a concepção"), e duas páginas gêmeas: [[wiki/concepts/definir-erros-para-fora-da-existencia]] e [[wiki/concepts/define-errors-out-of-existence]]. A fusão continua pendente.
- **"Empurrar" e "puxar".** A N.T. da 10.6 traduz *pulling complexity downward* como "empurrar a complexidade para baixo"; o cap. 8 desta tradução usa "puxe". O sentido é o mesmo; a wiki fica com "puxar".
- **Windows hoje.** A descrição da 10.4 vale para o caso comum: o arquivo aberto sem `FILE_SHARE_DELETE` não pode ser excluído. Mesmo antes, `DeleteFile` "marca o arquivo para exclusão no fechamento", e desde o Windows 10 1709 o NTFS aceita exclusão com semântica POSIX (`FILE_DISPOSITION_POSIX_SEMANTICS`): o nome sai do diretório e os descritores abertos continuam funcionando, como no Unix [external: https://learn.microsoft.com/en-us/windows/win32/api/winbase/nf-winbase-deletefile e https://learn.microsoft.com/en-us/windows-hardware/drivers/ddi/ntddk/ns-ntddk-_file_disposition_information_ex]. Que isso virou o padrão no 1903 só aparece em fonte secundária, sem documentação oficial; não verificado.
- **Python "vazio".** A 10.5 diz que Python retorna resultado vazio para fatias fora dos limites; as páginas da wiki dizem que trunca. Os dois estão certos para casos diferentes (totalmente fora e parcialmente fora); a semântica proposta para o `substring` é a do truncamento.
- **DELETE do HTTP e o `unset`.** A skill registra o DELETE como idempotente, com "deletar o que já foi deletado = 404, não erro" [skill: tech-mentor-backend, `references/idempotency-patterns.md`]. O estado final é o do `unset` corrigido ("não existe"), mas o 404 ainda entrega ao cliente um caso a tratar. É uma escolha de API em aberto, não regra do HTTP. Leitura da wiki.

## Entities & Concepts Touched

- [[wiki/entities/john-ousterhout]]
- [[wiki/sources/filosofia-do-design-de-software-livro-completo]]
- [[wiki/sources/filosofia-do-design-de-software-cap-09-melhor-juntos-ou-melhor-separados]]
- [[wiki/concepts/mascaramento-de-excecoes]] (nova)
- [[wiki/concepts/agregacao-de-excecoes]] (nova)
- [[wiki/concepts/definir-erros-para-fora-da-existencia]]
- [[wiki/concepts/define-errors-out-of-existence]]
- [[wiki/concepts/eliminar-casos-especiais]]
- [[wiki/concepts/let-it-crash]]
- [[wiki/concepts/fail-fast]]
- [[wiki/concepts/excecao-vs-erro]]
- [[wiki/concepts/error-handling-estruturado]]
- [[wiki/concepts/retry-backoff]]
- [[wiki/concepts/idempotencia]]
- [[wiki/concepts/puxar-complexidade-para-baixo]]
- [[wiki/concepts/modulo-profundo]]
- [[wiki/concepts/decidir-o-que-importa]]
- [[wiki/concepts/metodos-de-string-javascript]]
- [[wiki/concepts/unix]]
- [[wiki/concepts/windows]]
- [[wiki/concepts/modulo-de-proposito-geral]]
- [[wiki/concepts/ocultamento-de-informacao]]

## Open Questions

- A 10.5 afirma que eliminar erros por definição dá menos *bugs* no saldo, sem dado. Um `substring(5, 2)` que devolve vazio pode esconder um *bug* do chamador que a exceção teria mostrado. Onde fica a linha entre "erro definido para fora" e "*bug* silenciado"?
- A definição da 10.1 conta valores de retorno especiais como exceção. Tipos `Result`/`Option` (Rust, Go com `error`) tornam o tratamento explícito e verificado pelo compilador. Isso reduz o custo que o capítulo descreve ou só o torna visível em todos os chamadores?
- O NFS `hard` é o exemplo de mascaramento certo; o módulo de rede dos alunos é o errado. Os dois escondem a falha da aplicação. A diferença é que o NFS eventualmente entrega o resultado e a aplicação não teria o que fazer com o erro? O livro não formula o critério além de "a informação importa fora do módulo?".
- O padrão de exceção que aborta a requisição (10.7) depende de limpar o estado ao abortar, o que a 10.1 descreve como difícil. Como o livro espera que essa limpeza seja feita num laço de requisições com estado compartilhado?

## Raw Quotes

> "código que não foi executado não funciona"

> "Lançar exceções é fácil; tratá-las é difícil."

> "No geral, a melhor maneira de reduzir *bugs* é tornar o software mais simples."
