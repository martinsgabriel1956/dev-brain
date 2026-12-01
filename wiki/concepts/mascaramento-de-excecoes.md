---
type: concept
title: "Mascaramento de Exceções (Exception Masking)"
aliases: ["exception masking", "mascarar exceções", "mascaramento de exceções", "mask exceptions"]
date_created: 2026-12-01
date_updated: 2026-12-01
source_count: 2
tags: [design, ousterhout, excecoes, error-handling, resiliencia, modulo-profundo]
skill: tech-mentor-backend
status: stub
---

# Mascaramento de Exceções

## TL;DR

Segunda das quatro técnicas do cap. 10 de *A Philosophy of Software Design* ([[wiki/entities/john-ousterhout]]): detectar e tratar a condição excepcional num nível baixo do sistema, para que os níveis de cima nem saibam que ela existiu. A classe fica mais profunda: a interface perde exceções e a implementação ganha o código que as resolve. Fonte: [[wiki/sources/filosofia-do-design-de-software-cap-10-defina-os-erros-para-fora-da-existencia]], 10.6.

## Exemplos do livro

- **TCP:** pacotes perdidos por corrupção ou congestionamento são reenviados dentro do protocolo; a aplicação recebe todos os dados e não vê as perdas.
- **NFS:** se o servidor de arquivos não responde, o cliente reenvia indefinidamente e a aplicação fica travada (*hang*) até a operação concluir. O livro defende isso contra quem queria uma exceção: a aplicação não teria o que fazer com o erro, repetir a tentativa em toda chamada de toda aplicação é pior que repetir num lugar só, e abortar em cascata derrubaria o ambiente do usuário. `[external]` O NFS real deixa escolher: montagem `hard` (padrão, a do livro) ou `soft`, que devolve erro após as tentativas, com risco de corrupção de dados (https://man7.org/linux/man-pages/man5/nfs.5.html).
- **`ckalloc`** (10.8): envolve `malloc` e trata a falta de memória num lugar só, abortando. Leitura da wiki: é mascaramento cujo tratamento é [[wiki/concepts/let-it-crash|travar]].

## Mascarar não é engolir

A 10.9 traça o limite: só se mascara a exceção cuja informação não é necessária fora do módulo. Um módulo de rede de alunos capturava e descartava todo erro, e as aplicações não tinham como saber se mensagens se perderam ou se o servidor par caiu. O TCP mascara porque **resolve** (os dados chegam); o módulo dos alunos só escondia. O segundo é o "mascarar o problema" que [[wiki/concepts/excecao-vs-erro]] trata como defeito. Ver [[wiki/concepts/decidir-o-que-importa]].

## Relação com outros conceitos

- [[wiki/concepts/agregacao-de-excecoes]]: o oposto quanto à propagação. Mascarar trata cedo, num método de baixo nível com muitos chamadores; agregar deixa subir e trata no topo. As duas põem o tratador onde ele cobre o maior número de casos.
- [[wiki/concepts/puxar-complexidade-para-baixo]]: o livro chama o mascaramento de exemplo desse princípio.
- [[wiki/concepts/modulo-profundo]]: menos exceções na interface, mais funcionalidade dentro.
- [[wiki/concepts/retry-backoff]]: a forma mais comum de mascarar falha transitória. Repetir cria exceções secundárias (duplicatas), que pedem [[wiki/concepts/idempotencia]] do lado de quem recebe.
- [[wiki/concepts/definir-erros-para-fora-da-existencia]]: a técnica preferida; mascarar vem quando o erro não pode ser eliminado por definição.

## Key sources

- [[wiki/sources/filosofia-do-design-de-software-cap-10-defina-os-erros-para-fora-da-existencia]]: 10.6 (TCP, NFS) e 10.9 (o limite), em primeira mão
- [[wiki/sources/filosofia-do-design-de-software-livro-completo]]: resumo do cap. 10 com as quatro técnicas
