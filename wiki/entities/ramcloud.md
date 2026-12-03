---
type: entity
title: "RAMCloud"
aliases: ["ram cloud", "sistema de armazenamento ramcloud", "buffer do ramcloud"]
date_created: 2026-12-03
date_updated: 2026-12-03
source_count: 5
tags: [projeto, armazenamento, stanford, ousterhout, baixa-latencia, sistemas-distribuidos]
skill: tech-mentor-backend
status: stub
---

# RAMCloud

Sistema de armazenamento do grupo de [[wiki/entities/john-ousterhout]] que guarda os dados em DRAM e busca a menor latência possível para clientes acessarem os dados pela rede do data center. É a fonte de vários exemplos de *A Philosophy of Software Design*. `[external]` Projeto da Universidade de Stanford, descrito em Ousterhout et al., *The RAMCloud Storage System* (ACM TOCS, 2015) (de memória, sem fetch).

## Onde aparece no livro

- **Cap. 10:** objetos corrompidos promovidos a *crash* de servidor para reaproveitar um único mecanismo de recuperação ([[wiki/concepts/agregacao-de-excecoes]], [[wiki/sources/filosofia-do-design-de-software-cap-10-defina-os-erros-para-fora-da-existencia]]).
- **Cap. 13:** o `enum Status` e o arquivo `designNotes` para decisões entre módulos ([[wiki/concepts/documentacao-intermodular]], [[wiki/sources/filosofia-do-design-de-software-cap-13-comentarios-devem-descrever-o-que-nao-e-obvio]]); `IndexLookup` (o RAMCloud se recupera sozinho de falhas) e `Buffer::copy` (a mesma classe `Buffer` do cap. 20) como exemplos de comentário de interface.
- **Cap. 18:** o espaço em branco do `allocAux` da classe `Buffer` ([[wiki/sources/filosofia-do-design-de-software-cap-18-codigo-deve-ser-obvio]]).
- **Cap. 20:** três exemplos de desempenho ([[wiki/sources/filosofia-do-design-de-software-cap-20-projetando-para-desempenho]]):
  - **Kernel bypass:** hardware de rede especial para falar direto com o controlador de rede, sem passar pelo [[wiki/concepts/kernel]]. Complexidade aceita porque medições mostraram que a rede via kernel seria lenta demais; acertar essa decisão deixou o resto do sistema simples.
  - **[[wiki/concepts/microbenchmark|Framework de microbenchmarks]]:** dias para criar, minutos por microbenchmark novo.
  - **Classe `Buffer`:** array lógico de bytes sobre *chunks* não contíguos, internos (copiados, do `Buffer`) ou externos (referenciados, de quem chama), para evitar cópias de memória. Pelo menos quatro por RPC. Reprojetada em torno do caminho crítico: 2× mais rápida e 20% menor ([[wiki/concepts/projetar-em-torno-do-caminho-critico]]).

## Key sources

- [[wiki/sources/filosofia-do-design-de-software-cap-20-projetando-para-desempenho]]: *kernel bypass*, microbenchmarks e a classe `Buffer`
- [[wiki/sources/filosofia-do-design-de-software-cap-10-defina-os-erros-para-fora-da-existencia]]: agregação de exceções
- [[wiki/sources/filosofia-do-design-de-software-cap-13-comentarios-devem-descrever-o-que-nao-e-obvio]]: `designNotes`, `IndexLookup`, `Buffer::copy`
- [[wiki/sources/filosofia-do-design-de-software-cap-18-codigo-deve-ser-obvio]]: `allocAux`
- [[wiki/sources/filosofia-do-design-de-software-livro-completo]]: resumo dos exemplos
