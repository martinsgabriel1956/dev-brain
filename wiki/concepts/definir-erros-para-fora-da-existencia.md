---
type: concept
title: "Definir Erros Para Fora da Existência"
aliases: ["define errors out of existence", "elimine os erros por definição", "defina os erros para fora da existência"]
date_created: 2026-07-29
date_updated: 2026-12-03
source_count: 8
tags: [complexidade, design, ousterhout, exceptions, error-handling]
skill: tech-mentor-backend
status: draft
---

# Definir Erros Para Fora da Existência

## TL;DR

Técnica de [[wiki/entities/john-ousterhout]] (*A Philosophy of Software Design*, Cap. 10): redesenhar a semântica de uma operação para que uma condição antes tratada como erro deixe de ser um erro — eliminando a necessidade de qualquer código de tratamento de exceção para aquele caso. É a mais eficaz de quatro técnicas do livro para reduzir a complexidade desproporcional causada por exceções (as outras três: mascarar, agregar, e simplesmente travar a aplicação quando não há nada sensato a fazer).

## Por que exceções custam mais que parecem

Exceções interrompem o fluxo normal do código, criam mais casos especiais (retomar operação vs. abortar com estado inconsistente), e são pouco testadas na prática — daí a citação do autor: *"code that hasn't been executed doesn't work"*. Um estudo citado no livro (Yuan et al., USENIX OSDI 2014) encontrou que **mais de 90% das falhas catastróficas em sistemas distribuídos de dados vieram de tratamento de erro incorreto**, não do erro em si.

## Três exemplos concretos do livro

1. **Tcl `unset`** — o próprio autor admite erro de design: fazia `unset` lançar erro ao tentar remover uma variável inexistente. Mudar a semântica de "remover a variável" para "garantir que a variável não existe" elimina o erro por completo — não existe mais nada de errado em pedir para apagar algo que já não está lá.
2. **Deleção de arquivo aberto: Unix vs. Windows** — Windows recusa deletar um arquivo aberto por outro processo, obrigando o usuário a caçar e matar o processo. Unix adia a deleção real até o último handle fechar, e a chamada de deleção sempre retorna sucesso imediatamente — dois tipos de erro definidos para fora da existência ao mesmo tempo (a deleção falhar, e os processos que já têm o arquivo aberto verem uma exceção).
3. **`substring` do Java** — lança `IndexOutOfBoundsException` para índices fora do intervalo da string. Python resolve o mesmo problema retornando uma fatia vazia/truncada em list slices fora do intervalo — nenhum erro para tratar.

## As outras três técnicas (quando o erro não pode ser eliminado)

- **Mascarar (exception masking, [[wiki/concepts/mascaramento-de-excecoes]]):** tratar a condição no nível mais baixo possível, sem propagar para cima. Ex.: TCP reenviando pacotes perdidos sem que a aplicação saiba; NFS travando a aplicação (em vez de lançar erro) quando o servidor de arquivos está fora do ar, porque não há nada sensato que a aplicação faria com esse erro de qualquer forma.
- **Agregar (exception aggregation, [[wiki/concepts/agregacao-de-excecoes]]):** um único handler no topo da pilha captura várias exceções distintas de baixo nível. Ex.: um servidor HTTP com um único handler de erro para todos os parâmetros ausentes de todas as URLs; RAMCloud "promove" um erro pequeno (objeto individual corrompido) para o mesmo mecanismo de recuperação de crash de servidor inteiro — menos mecanismos de recuperação distintos para manter, ao custo de uma recuperação consideravelmente mais cara, aceitável só porque a corrupção é rara. *(Corrigido em 2026-12-01: a versão anterior dizia "um pouco mais cara"; o texto do cap. 10 diz que a promoção "eleva consideravelmente o custo".)*
- **Travar a aplicação (just crash, ver [[wiki/concepts/let-it-crash]] e [[wiki/concepts/fail-fast]]):** quando não há alternativa sensata (memória esgotada, erro de I/O em disco físico), a resposta mais simples é abortar com mensagem de diagnóstico. Exemplo: `ckalloc` em C, que encapsula `malloc` e já aborta a aplicação se a alocação falhar, para que nenhum chamador precise checar o retorno.

## Limite do princípio

Só faz sentido definir um erro para fora da existência (ou mascará-lo) se a informação daquele erro **não for necessária** fora do módulo. Contra-exemplo do livro: um módulo de rede que mascarava todo erro de rede — aplicações que o usavam ficaram sem nenhuma forma de saber se uma mensagem foi perdida ou um peer caiu, tornando impossível construir aplicações robustas sobre ele. Nesse caso a exceção precisa ser exposta, mesmo que isso aumente a complexidade da interface. Ver [[wiki/concepts/decidir-o-que-importa]].

## Relação com outros conceitos

- [[wiki/concepts/complexidade-acidental]] — exceções mal desenhadas são uma das fontes mais concretas e mensuráveis de complexidade acidental do livro.
- [[wiki/concepts/modulo-profundo]] — exceções fazem parte da interface de um módulo; menos exceções (via essa técnica) tende a produzir módulos mais profundos.
- [[wiki/concepts/decidir-o-que-importa]] — o limite do princípio é, no fim, uma aplicação de "só esconda o que realmente não importa para quem está de fora".

## Nomes em português

Na wiki, o princípio já aparece com três nomes: "definir erros para fora da existência" (esta página), "elimine erros por definição" ([[wiki/sources/filosofia-do-design-de-software-introducao]]) e "elimine os erros desde a concepção" ([[wiki/sources/filosofia-do-design-de-software-cap-01-traducao-revisada]]). "Desde a concepção" sugere prevenir na hora do design, mas perde o essencial: a técnica **redefine a semântica** da operação para que a condição de erro deixe de existir. Esta página tem uma gêmea, [[wiki/concepts/define-errors-out-of-existence]], que é candidata a fusão.

## O antecedente no cap. 6

[[wiki/sources/filosofia-do-design-de-software-cap-06-modulos-de-proposito-geral-sao-mais-profundos]] fecha a 6.8 anunciando o cap. 10: as exceções "criam muito mais casos especiais". A técnica do cap. 6, [[wiki/concepts/eliminar-casos-especiais]], desenha o caso normal para cobrir o contorno (seleção vazia); definir erros para fora da existência é a mesma ideia aplicada a erros.

## O antecedente no cap. 8

A introdução do cap. 8 ([[wiki/sources/filosofia-do-design-de-software-cap-08-puxe-a-complexidade-para-baixo]]) já aponta a exceção como forma de empurrar complexidade para cima: "a coisa mais fácil a fazer é lançar uma exceção e deixar que o chamador resolva", e todos os chamadores passam a tratá-la. O cap. 10 é a resposta detalhada. Ver [[wiki/concepts/puxar-complexidade-para-baixo]].

## O texto do cap. 10

A tradução do capítulo ([[wiki/sources/filosofia-do-design-de-software-cap-10-defina-os-erros-para-fora-da-existencia]]) confere o resumo e acrescenta:

- **A definição de exceção é larga** (10.1): qualquer condição incomum que desvie o fluxo, inclusive um método que devolve valor especial. Por isso a técnica vale também para APIs sem `throw`.
- **Exceções secundárias** (10.1): o tratamento cria novos casos (o pacote reenviado chega duplicado, a cópia redundante também sumiu). Eliminar o erro na origem corta a cadeia inteira.
- **O número do estudo confere**: 92% das falhas catastróficas vêm do tratamento incorreto de erros não fatais sinalizados no software (Yuan et al., OSDI 2014) [external: https://www.usenix.org/conference/osdi14/technical-sessions/presentation/yuan].
- **A objeção "erros pegam *bugs*"** (10.5): respondida sem dado, com "a melhor maneira de reduzir *bugs* é tornar o software mais simples".
- **A conclusão (10.10) cita só três técnicas**: eliminar, mascarar, agregar. Travar fica de fora do fecho.
- **Nomes**: o próprio capítulo usa dois, "Defina os Erros Para Fora da Existência" no título e "elimine os erros por definição" na 10.3 e 10.4.

Leitura da wiki: a semântica "garantir que não existe" do `unset` corrigido é a de `rm -f`, `mkdir -p` e `DROP TABLE IF EXISTS` [external, conhecimento geral], e se parece com [[wiki/concepts/idempotencia]] definida pelo estado final. O `substring` do JavaScript não lança exceção, mas troca os argumentos quando `a > b`, o que difere da semântica proposta ([[wiki/concepts/metodos-de-string-javascript]]).

## `Buffer::copy` documentado (cap. 13)

A 13.5 de [[wiki/sources/filosofia-do-design-de-software-cap-13-comentarios-devem-descrever-o-que-nao-e-obvio]] mostra o comentário de interface de um método que segue este conceito: `Buffer::copy` retorna o número de bytes copiados, que pode ser menor que `length` se o intervalo passar do fim do buffer, e 0 se não houver sobreposição. O caso que seria erro vira resultado documentado.

## Exceção tratada embaixo não importa (cap. 21)

A 21.2 de [[wiki/sources/filosofia-do-design-de-software-cap-21-decida-o-que-importa]] cita o mascaramento como forma de minimizar onde algo importa: exceção tratada inteira num nível baixo não importa para o resto do sistema. O limite da 10.9 reaparece na 21.4 como o segundo erro: não reconhecer o que importa e escondê-lo. Ver [[wiki/concepts/decidir-o-que-importa]].

## Quarta tradução do termo (cap. 22)

[[wiki/sources/filosofia-do-design-de-software-cap-22-conclusao]] cita a técnica como "eliminar erros conceituais (defining errors out of existence)", quarta versão em português na wiki. A tradução lê mal: o erro eliminado não é conceitual, é uma condição que deixa de ser erro porque a semântica da operação muda. A página mantém o nome atual. A conclusão também chama "condições de erro desnecessárias" de sinal de alerta, sem quadro correspondente no livro ([[wiki/concepts/red-flags-de-design]]).

## Key Sources

- [[wiki/sources/filosofia-do-design-de-software-livro-completo]] — Cap. 10 completo (definir para fora da existência, mascarar, agregar, travar)
- [[wiki/sources/filosofia-do-design-de-software-cap-01-traducao-revisada]] — cap. 1 cita o princípio como "elimine os erros desde a concepção" (tradução revisada)
- [[wiki/sources/filosofia-do-design-de-software-cap-06-modulos-de-proposito-geral-sao-mais-profundos]] — 6.8 anuncia o cap. 10: exceções como fonte de casos especiais
- [[wiki/sources/filosofia-do-design-de-software-cap-08-puxe-a-complexidade-para-baixo]] — introdução do cap. 8: lançar exceção como empurrar complexidade para cima
- [[wiki/sources/filosofia-do-design-de-software-cap-10-defina-os-erros-para-fora-da-existencia]] — tradução do cap. 10 em primeira mão: as quatro técnicas, o limite da 10.9 e a correção do custo no RAMCloud
- [[wiki/sources/filosofia-do-design-de-software-cap-13-comentarios-devem-descrever-o-que-nao-e-obvio]] — 13.5: `Buffer::copy` documenta o intervalo fora do buffer como resultado, não erro
- [[wiki/sources/filosofia-do-design-de-software-cap-21-decida-o-que-importa]] — 21.2: exceção tratada num nível baixo não importa para o resto; o limite como segundo erro (21.4)
- [[wiki/sources/filosofia-do-design-de-software-cap-22-conclusao]] — cap. 22: "eliminar erros conceituais", quarta tradução; condições de erro desnecessárias como sinal de alerta
