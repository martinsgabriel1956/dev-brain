---
type: source
title: "Spec Driven Development: o que é, os sete passos e o primeiro desafio (Balta)"
aliases: ["SDD do Balta", "Desafio Halloween balta.io: Spec Driven 01", "spec driven development o que é"]
date_created: 2026-12-14
date_updated: 2026-12-14
source_file: /home/gabriel-martins/Documentos/dev-brain/raw/spec-driven-development-o-que-e-balta.md
source_url: ""
author: "Balta (inferido: fala do canal, do desafio no GitHub do balta.io e imagina o espectador dizendo \"Balta, quero criar...\")"
date_published: ""
date_ingested: 2026-12-14
source_count: 0
tags: [spec-driven, vibe-coding, ia-para-devs, requisitos, criterio-de-aceite, revisao-humana, spec-kit, dotnet]
skill: tech-mentor-ai
status: draft
---

# Spec Driven Development: o que é, os sete passos e o primeiro desafio (Balta)

## TL;DR

Primeiro de quatro vídeos de uma série de outubro (desafio "Halloween" do balta.io; ano não dito, provavelmente 2025 pela sugestão de .NET 10 `[inferência]`). [[wiki/entities/balta]] argumenta que **gerar código deixou de ser o gargalo; o gargalo virou saber o que se quer e revisar o que a IA gerou** (código rápido acumula "decisões implícitas"). [[wiki/concepts/vibe-coding]] serve para o descartável (scripts, protótipos, POC, testar stack nova), mas não escala para sistemas que vivem anos, times, regra de negócio real e auditoria. A proposta é o [[wiki/concepts/spec-driven-development]]: **a spec versionada no repositório é a fonte de verdade; o código é um artefato regenerável**. Quatro princípios (intenção antes de implementação, especificação executável, contexto explícito, portões de revisão humana) e sete passos, cada um gerando um arquivo que alimenta o seguinte: **constituição → especificação → clarificação → plano → tarefas → análise → implementação**. Toda mudança volta para a spec, nunca direto para o código; spec e código mudam no mesmo commit. Ferramentas citadas: [[wiki/entities/spec-kit]] do [[wiki/entities/github]], OpenSpec e Kiro. O vídeo termina com o desafio: escrever à mão `constitution.md`, `spec.md`, `plan.md` e `tasks.md` de uma API geradora de senhas fortes e implementar tarefa por tarefa com IA.

## Key Claims

- **O gargalo mudou de lugar.** A IA já escreve código com precisão boa; o problema agora é saber exatamente o que se quer (técnica e negócio) e revisar. "Só mudou o problema de lugar." Evidência: opinião do autor. → [[wiki/concepts/spec-driven-development]]
- **Código gerado rápido acumula decisão implícita.** A IA decide e coloca no código; se ninguém revisa, a decisão fica. Revisar 500–600 arquivos que você não entende não acontece na prática. → [[wiki/concepts/human-in-the-loop]]
- **Eras da IA no código:** autocomplete nas IDEs (2021–2023) → chats e agentes que escrevem arquivos (2024–2025) → agentes autônomos que escrevem o projeto (2025 em diante). A ferramenta evoluiu, "mas o método não". Evidência: linha do tempo do autor, sem fonte.
- **Vibe coding: ciclo prompt → gerar → executar → prompt.** Revisão opcional ou inexistente, feedback só pelo comportamento, contexto que morre com o chat. Ele usa para editores de Markdown, scripts de vídeo, protótipos e POC; não para sistema que vive anos, times (a IA é estocástica: "30 vezes, 30 resultados diferentes"), regra de negócio real, auditoria e compliance. → [[wiki/concepts/vibe-coding]]
- **Spec como fonte de verdade, comparada a event driven (evento) e à API (regra de negócio).** Escreve-se a intenção primeiro, em linguagem natural estruturada; a spec é versionada no repositório; se código e spec divergirem, ganha a spec. → [[wiki/concepts/fonte-de-verdade-vs-copia-derivada]]
- **Inversão: spec durável, código regenerável.** Antes, código durável e documentação descartável; agora, refatoração vira regeração a partir da mesma spec, e trocar de stack fica "plenamente possível" em teoria (mas precisa de justificativa forte). → [[wiki/concepts/spec-driven-development]]
- **Quatro princípios:** (1) intenção antes de implementação; erro comum: pôr stack na spec; (2) especificação executável, que alimenta uma geração; erro comum: requisito sem critério; (3) contexto explícito, sem regra só na cabeça de alguém; erro comum: decidir no chat (Teams, Slack, WhatsApp) e a decisão não chegar ao código; (4) portões de revisão humana entre as fases; erro comum: aprovar sem ler.
- **"Se ninguém consegue derivar um teste do seu requisito, ele não é um requisito."** Ruim: "o sistema tem que ser rápido". Bom: "listagem responde até 300 ms com 10.000 registros". Todo requisito já nasce com critério de aceite. → [[wiki/concepts/requisitos-funcionais-e-nao-funcionais]]
- **Não é cascata.** Waterfall era uma spec enorme, uma vez, escrita por um e implementada por outro. SDD é uma spec curta por funcionalidade, iterativa, versionada com branch e pull request; se mudar a spec custa caro, a funcionalidade está grande demais e deve ser quebrada. → [[wiki/concepts/modelo-cascata-vs-desenvolvimento-incremental]]
- **Constituição (passo 0):** regras que o agente não pode quebrar em nenhuma decisão; "mais importante do que o que fazer é o que não fazer" (guardrails). Exemplos: padrão de código, arquitetura e camadas, política e cobertura mínima de teste, JWT, policies e claims em vez de roles, data e hora em UTC, convenção de nomes e de commit (Gitflow), estrutura de pastas. → [[wiki/concepts/constituicao-de-projeto]]
- **Especificação (passo 1, `spec.md` v1.0):** sem framework nem tecnologia; história do usuário, fluxo principal, requisitos funcionais numerados (RF01, RF02), casos de borda e o que está fora de escopo, porque "a IA é muito boa em inventar coisas".
- **Clarificação (passo 2, v2):** a IA para de adivinhar e pergunta (ambíguo, duplicado), em geral com opções, e as respostas voltam para a spec. É o primeiro portão humano. O autor diz que pulava esse passo no começo; segundo ele, o Spec Kit faz perguntas "muito mais concisas" que a versão manual.
- **Plano (passo 3, `plan.md`):** aqui entra o técnico: stack, arquitetura, modelo de dados, contrato de API, decisões com justificativa. A constituição prevalece (se o plano sugere MVC e a constituição diz CQRS, vale CQRS). Ir da clarificação direto à implementação "gasta muito token"; com o modo plan os agentes "acertam muito mais". → [[wiki/concepts/plan-mode]]
- **Tarefas (passo 4, `tasks.md`):** pequenas, ordenadas e verificáveis; cada uma com critério de conclusão (definição de pronto), origem e dependências explícitas; podem virar issues para pessoas ou agentes. A IA já faz essa lista por baixo dos panos, mas sem chance de você revisar. → [[wiki/concepts/definicao-de-pronto]]
- **Análise (passo 5):** veio do Spec Kit; a IA faz análise cruzada (constituição → spec → plano → tarefas) e aponta contradição, requisito órfão e tarefa sem origem ("essa tarefa a IA inventou"), além de gerar checklist de qualidade. Portão humano sobre o relatório. → [[wiki/concepts/rastreabilidade-de-requisitos]]
- **Implementação (passo 6):** tarefa por tarefa, na ordem, um commit rastreável por tarefa; se falhou, volta para a tarefa, não para o prompt. Revisão humana continua obrigatória. → [[wiki/concepts/atomic-commits]]
- **O ciclo não termina na entrega.** Requisito mudou, muda a spec primeiro; correção de comportamento atualiza a spec, não o código. Spec e código evoluem no mesmo commit; commit de código sem mudança de spec é sinal de algo errado na revisão. Spec desatualizada "volta a ser documentação morta". → [[wiki/concepts/living-documentation]]
- **Ferramenta é a parte fácil; o método é a difícil.** Spec Kit (open source, CLI, funciona com Copilot, Claude Code, Cursor, Gemini CLI), OpenSpec e Kiro seguem os mesmos fundamentos. Dá para fazer SDD só com disciplina, mas ele não recomenda assim em produção. → [[wiki/entities/spec-kit]]
- **Vibe coding × SDD:** fonte de verdade (código gerado × spec), contexto (chat × repositório), ordem (gerar e depois entender × entender e depois gerar), revisão (opcional × obrigatória em portões), rastreabilidade (nenhuma × requisito → tarefa → commit), custo inicial (quase zero × alto), custo de mudança (cresce rápido × estável), time (sozinho × várias pessoas).
- **Armadilhas do SDD:** spec ruim gera código ruim, agora em segundos e sem as semanas em que alguém "gritava"; cerimônia demais em projeto pequeno mata produtividade; spec vaga vira código vago ("crie uma API para cadastro de produto"); aceitar tudo que a IA sugere na spec "é só um vibe code disfarçado"; spec abandonada é pior que não ter spec.
- **Mudança de papel:** menos tempo em sintaxe e boilerplate, mais em requisito e caso de borda; pensamento crítico, leitura crítica, revisão e escrita precisa viram habilidades técnicas.

## O desafio

Fork do repositório do desafio no GitHub do balta.io (não clonar). Pasta `specs/` com templates de `constitution.md`, `spec.md`, `plan.md` e `tasks.md`; pasta `src/` onde todo o código deve ser gerado pela IA. Enunciado: API com dois endpoints, um que gera senha forte (caracteres especiais, no mínimo 16 caracteres, sem espaço) e grava no banco, e outro que devolve a senha a partir de um GUID. "App lúdico", sem preocupação de segurança. Stack sugerida (aberta): .NET 10, C#, Minimal API, [[wiki/concepts/sqlite]] com EF Core, xUnit. Regras de arquitetura: endpoint não acessa banco, sempre via serviço; regra de negócio fora do endpoint e do handler HTTP; nenhuma dependência nova sem justificativa. Qualidade: teste de unidade para toda regra de negócio, ao menos um teste de integração de [[wiki/concepts/caminho-feliz]] por endpoint, erro de validação retorna 400 com problem details. Pronto = compila sem erro nem warning, todos os testes passam, roda sem erro. Tabela de tarefas com ID (T01...), origem (constituição, RF, regra de negócio), dependência e critério de conclusão. Prompt sugerido: "implemente apenas a tarefa XX", sem tocar arquivos fora do escopo e com teste unitário junto.

## Entities

[[wiki/entities/balta]] · [[wiki/entities/spec-kit]] · [[wiki/entities/github]] · [[wiki/entities/andrej-karpathy]] · [[wiki/entities/claude-code]] · [[wiki/entities/cursor]] · [[wiki/entities/visual-studio-code]] · [[wiki/concepts/sqlite]] · OpenSpec, Kiro, GitHub Copilot, Gemini CLI, Codex (sem página)

## Concepts

[[wiki/concepts/spec-driven-development]] · [[wiki/concepts/constituicao-de-projeto]] · [[wiki/concepts/vibe-coding]] · [[wiki/concepts/plan-mode]] · [[wiki/concepts/definicao-de-pronto]] · [[wiki/concepts/rastreabilidade-de-requisitos]] · [[wiki/concepts/requisitos-funcionais-e-nao-funcionais]] · [[wiki/concepts/modelo-cascata-vs-desenvolvimento-incremental]] · [[wiki/concepts/human-in-the-loop]] · [[wiki/concepts/living-documentation]] · [[wiki/concepts/fonte-de-verdade-vs-copia-derivada]] · [[wiki/concepts/rules-agente]] · [[wiki/concepts/atomic-commits]] · [[wiki/concepts/caminho-feliz]]

## Divergências e confiança

- **Spec descartável × spec durável (conflito com a wiki).** [[wiki/concepts/spec-driven-development]] dizia que a spec "não é uma living documentation permanente" e pode ser descartada após o merge. Balta defende o oposto: a spec é o artefato durável e evolui no mesmo commit que o código. São duas escolas de SDD; a página do conceito agora registra as duas.
- **"Código descartável" × crítica ao "specs to code".** [[wiki/sources/fundamentos-de-software-importam-mais-que-nunca-na-era-da-ia]] relata que regerar código só editando a spec, sem olhar o código, degrada o código a cada rodada. Balta mantém revisão humana obrigatória depois da implementação, o que reduz o conflito, mas o "código chega a ser irrelevante" vai na direção criticada. Confiança na tese de regeração completa: baixa, sem evidência no vídeo.
- **Definição de vibe coding.** Balta usa a definição original de Karpathy (fevereiro de 2025: se render às vibes e esquecer que o código existe). A página [[wiki/concepts/vibe-coding]] usa um sentido mais amplo (orquestrar vários agentes em paralelo). Divergência de vocabulário, não de fato.
- **"Karpathy, um dos criadores do ChatGPT":** impreciso. Karpathy é membro fundador da OpenAI ([[wiki/entities/andrej-karpathy]]), mas estava na Tesla de 2017 a 2022 e não é creditado como criador do ChatGPT `[external]` (https://karpathy.ai/). Confiança: média.
- **Spec com parte técnica?** Ele diz que a spec tem "parte técnica também", mas depois proíbe tecnologia no `spec.md` e manda o técnico para o `plan.md` e a constituição. Leitura coerente: o *conjunto* de artefatos cobre negócio e técnica; o `spec.md` em si não.
- **Skill.** A referência `spec-driven-development-ai.md` `[skill: tech-mentor-ai]` trata a spec como fonte de verdade versionada e testável e cita "validação subjetiva" ("parece bom") como problema; isso bate com o princípio de especificação executável do vídeo. A skill foca specs de agentes/prompts (Markdown, JSON Schema, YAML); o vídeo foca specs de features de software.

## Open Questions

- O passo de clarificação com IA realmente reduz retrabalho, ou só desloca o custo? O vídeo não mede.
- Regerar código a partir da mesma spec dá resultado estável, dado que o próprio autor diz que a IA é estocástica? Não há teste no vídeo.
- Quanto de "cerimônia" é demais? Ele aponta o risco, mas não dá critério além de "projeto pequeno".
- Trecho garbled na fala sobre o comando de análise do Spec Kit ("pede para que a gerecisão no plano e que não cobrem a especificação"); o próximo vídeo da série deve mostrar o comando.

## Raw quotes worth keeping

- "Só mudou o problema de lugar."
- "Se ninguém consegue derivar um teste do seu requisito, ele não é considerado um requisito."
- "Aceitar tudo que a [IA] sugere da spec é só um vibe code disfarçado."
- "Ferramenta, gente, aqui é a parte mais fácil. O método é a parte mais difícil."
