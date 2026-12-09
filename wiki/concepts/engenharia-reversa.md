---
type: concept
title: "Engenharia Reversa"
aliases: ["reverse engineering", "disassembly", "decompilação"]
date_created: 2026-08-27
date_updated: 2026-12-09
source_count: 6
tags: [cs-fundamentals, lang-systems, seguranca, baixo-nivel, ia]
skill: lang-systems
status: stub
---

# Engenharia Reversa

Processo de analisar um binário compilado — tipicamente partindo de **assembly** — para reconstruir a lógica original em uma linguagem de mais alto nível como C, entendendo o comportamento de um programa sem acesso ao seu código-fonte. Citada em [[wiki/sources/guia-programacao-baixo-nivel-c-arquitetura-so-embarcados]] como uma das áreas de aplicação de [[wiki/concepts/linguagem-c|programação de baixo nível]], junto de segurança ofensiva/defensiva, ainda que o vídeo não a aprofunda além de mencioná-la.

## Aplicada a LLMs: Extração de Dados Via Agente

[[wiki/sources/ia-nao-vai-substituir-desenvolvedor-2026-governanca-seguranca]] usa o mesmo termo num contexto diferente do binário/assembly acima: engenharia reversa do **comportamento de um agente de IA**, não de um programa compilado. Com poucas interações bem desenhadas (5-6, segundo a fonte), um atacante consegue reconstruir e extrair dados/regras de negócio que a empresa expôs ao agente, sem precisar de acesso a código-fonte nem a um binário — o "programa" sendo reconstruído é o comportamento do sistema de prompt/contexto por trás do agente. Ver [[wiki/concepts/ataque-de-destilacao-e-extracao-de-dados-llm]] para a distinção com ataques de destilação em escala.

## Aplicada a Legado: Recuperar Regras de Negócio

Variante em código-fonte: reconstruir o "porquê" de milhões de linhas COBOL — [[wiki/concepts/descoberta-de-regras-de-negocio-legado]].

## Clonar Funcionalidade Não Clona o Produto

[[wiki/sources/nao-clonaram-a-adobe-artcraft-software-alem-do-codigo]] diz que a engenharia reversa é "muito menos relevante do que a gente da área técnica imagina" para ameaçar um produto como a [[wiki/entities/adobe]]: reproduzir as funcionalidades não reproduz suporte, marca, processos nem a continuidade que o cliente compra ([[wiki/concepts/software-alem-do-codigo]]). Precisão: o [[wiki/entities/artcraft]] se descreve como reimplementação *clean-room* (sem acesso ao código original), e não como engenharia reversa de binário no sentido desta página.

## Key sources

- [[wiki/sources/ia-nao-vai-substituir-desenvolvedor-2026-governanca-seguranca]] — engenharia reversa de comportamento de agente de IA para extração de dados corporativos expostos, com poucas interações
- [[wiki/sources/guia-programacao-baixo-nivel-c-arquitetura-so-embarcados]]
- [[wiki/sources/historia-do-captcha-do-teste-de-turing-ao-turnstile]] — pesquisadores reverteram o "Não sou um robô" (cookie + fingerprint) e quebraram-no; alvo típico de [[wiki/concepts/seguranca-por-obscuridade]]
- [[wiki/sources/c-linguagem-do-futuro-ia-assembly-opcode-safe-source-ricardo-albuquerque]] — relato de inspeção de assembly de drivers e DLLs sem código-fonte; assembly legível por poucos, opcode por ninguém
- [[wiki/sources/dmv-california-ia-descoberta-regras-negocio-mainframe-cobol]] — recuperação de regras de negócio de 6M de linhas COBOL
- [[wiki/sources/nao-clonaram-a-adobe-artcraft-software-alem-do-codigo]] — engenharia reversa de funcionalidade como ameaça superestimada a um produto
