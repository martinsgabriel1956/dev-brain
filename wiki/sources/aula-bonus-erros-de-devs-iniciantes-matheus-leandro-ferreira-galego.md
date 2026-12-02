---
type: source
title: "Aula bônus: erros de devs iniciantes (Matheus Leandro Ferreira)"
aliases: ["erros de devs iniciantes", "aula bônus Matheus Leandro Ferreira", "7 erros do iniciante"]
date_created: 2026-12-02
date_updated: 2026-12-02
source_file: /home/nemomartins/Documentos/new/dev-study/raw/aula-bonus-erros-de-devs-iniciantes-matheus-leandro-ferreira-galego.md
source_url: ""
author: "Matheus Leandro Ferreira, convidado em aula bônus (arquivo na pasta 'galego' das transcrições do curso de Augusto Galego; o Galego não é citado na fala)"
date_published: "2025 (inferido: Spring Boot 3.5.0 e '22 anos' de carreira desde 2003)"
date_ingested: 2026-12-02
source_count: 0
tags: [iniciante, logica-de-programacao, pseudocodigo, fluxograma, comentarios, naming, git, testes-automatizados, rest-assured, spring-boot, tratamento-de-erros, validacao-de-entrada]
skill: tech-mentor-leadership
status: draft
---

# Aula bônus: erros de devs iniciantes

## TL;DR

Aula bônus (~32 min) de [[wiki/entities/matheus-leandro-ferreira]], professor universitário e dev Java no varejo desde 2003. O ponto de partida dele: o problema do iniciante não é a dificuldade, é a ansiedade de fazer coisa complexa antes de entender o básico. Ele lista sete erros e mostra como evitar cada um:

1. **Ignorar a [[wiki/concepts/logica-de-programacao|lógica de programação]]**: pular para o framework é "escrever poesia num idioma que você não domina". Exemplo em [[wiki/concepts/pseudocodigo|pseudocódigo]]: par ou ímpar com `resto da divisão por 2`.
2. **Não planejar antes de codificar**: pseudocódigo, fluxograma e descrição narrativa. Demo ao vivo no Whimsical com o fluxo de compras da construção civil (9 etapas, duas decisões). O fluxograma também serve de documentação e de leitura da [[wiki/concepts/regra-de-negocio|regra de negócio]].
3. **Não comentar o código**: comente enquanto escreve, dizendo o que o bloco faz. Ele cita um código de 2014 sem comentário que custou tempo e dinheiro ([[wiki/concepts/comentarios-como-ferramenta-de-design]]).
4. **Má nomenclatura**: `def f(a, b)` contra `calcular_total_com_frete(valor_unitario, quantidade)`; escolher CamelCase ou snake_case e manter ([[wiki/concepts/naming]]).
5. **Não usar [[wiki/concepts/git]]**: nada de versionar no Google Drive; aprender commit, push, pull e branch; o [[wiki/entities/github]] vira portfólio.
6. **Testes insuficientes ou inexistentes**: começar manual e evoluir para automatizado. Demo de uma API REST em [[wiki/entities/spring-boot]] (H2, JPA, Lombok) testada com [[wiki/entities/rest-assured]] para pegar quebra de contrato antes do deploy ([[wiki/concepts/backward-compatibility]]).
7. **Ignorar tratamento de erros e exceções**: valide toda entrada, use try-catch e pense ao contrário ("o que pode dar errado?"). Ver [[wiki/concepts/validacao-de-entrada]] e [[wiki/concepts/error-handling-estruturado]].

No fechamento: disciplina, resiliência e [[wiki/concepts/decomposicao-de-problemas|quebrar problemas grandes em pedaços pequenos]].

## Key Claims

| Claim | Evidência | Confiança |
|---|---|---|
| O erro número 1 do iniciante é estudar framework ou linguagem sem dominar a lógica; o resultado é copiar e colar sem entender | Experiência como professor | Média; converge com [[wiki/concepts/fundamentos-antes-do-framework]] e [[wiki/concepts/tutorial-hell]] |
| Investir "5%, 20 minutos" planejando economiza 30 minutos de debug | Afirmação sem dado; o "5%" ficou solto na fala | Baixa (regra de bolso) |
| A simbologia de fluxograma é universal (início/fim, atividade, decisão, seta, documento) | Imagem de símbolos no slide | Alta para o núcleo: há norma ISO 5807 para esses símbolos [external: ISO 5807:1985, símbolos de fluxograma; URL não verificada] |
| Com experiência, o fluxograma vira mental: ele o monta "no cérebro" depois de 22 anos, mas só porque desenhou muito antes | Relato pessoal | Opinião |
| Comentários "não são enfeites"; comente o que o bloco faz, de forma objetiva | Código de 2014 sem comentário que ele manteve na semana da gravação | Média; ver tensão abaixo |
| Nomes descritivos tornam o código autoexplicativo; consistência de convenção importa tanto quanto clareza | Exemplo Python `f(a, b)` × `calcular_total_com_frete` | Alta (consenso, ver [[wiki/concepts/naming]]) |
| Git é a ferramenta que empresas pequenas, médias e grandes usam; SVN é antigo; GitHub serve de portfólio para recrutador | Opinião | Alta para o uso de Git; média para o peso do portfólio (ver [[wiki/sources/leetcode-system-design-entrevista-versus-trabalho-real-na-era-da-ia]]) |
| Testes automatizados dão confiança para alterar código e pegam quebra de contrato de API antes do deploy | Demo com REST Assured: POST espera 201 e `id` não nulo; GET espera 200 e lista com 1 ou mais itens | Alta |
| Antecipar erros (entrada inválida, arquivo ausente) é "sinal de maturidade"; nunca confie na entrada do usuário | Opinião | Alta (consenso, ver [[wiki/concepts/validacao-de-entrada]]) |

## Entidades

[[wiki/entities/matheus-leandro-ferreira]] (autor), [[wiki/entities/spring-boot]], [[wiki/entities/rest-assured]], [[wiki/entities/github]]. Citados sem página: Whimsical (ferramenta de fluxograma), Spring Initializr, Maven, Gradle (Groovy), H2, Spring Data JPA, Lombok, DevTools, IntelliJ, Mockito, SVN, Google Drive, OneDrive.

## Conceitos

[[wiki/concepts/logica-de-programacao]], [[wiki/concepts/pseudocodigo]] (inclui fluxograma), [[wiki/concepts/regra-de-negocio]], [[wiki/concepts/comentarios-como-ferramenta-de-design]], [[wiki/concepts/comentarios-o-que-nao-o-como]], [[wiki/concepts/naming]], [[wiki/concepts/git]], [[wiki/concepts/piramide-de-testes]], [[wiki/concepts/backward-compatibility]], [[wiki/concepts/validacao-de-entrada]], [[wiki/concepts/error-handling-estruturado]], [[wiki/concepts/decomposicao-de-problemas]], [[wiki/concepts/tutorial-hell]], [[wiki/concepts/fundamentos-antes-do-framework]].

## Tensões com o resto da wiki

- **Comentário × código autoexplicativo.** Ele defende comentar o que cada bloco faz e, logo depois, diz que bons nomes deixam o código autoexplicativo. A wiki tem as duas linhas: [[wiki/concepts/comentarios-o-que-nao-o-como]] ("se o como precisa de comentário, refatore") e Ousterhout no cap. 12 ([[wiki/concepts/comentarios-como-ferramenta-de-design]]), contra a ideia de que bons nomes dispensam comentário. O conselho dele fica do lado de Ousterhout. O caso do código de 2014 é o argumento de Ousterhout sobre o custo de reconstruir intenção.
- **"Testes unitários" na fala × o que a demo mostra.** Ele recomenda testes unitários, mas a demo é um teste de API ponta a ponta: `@SpringBootTest` sobe a aplicação, que fala HTTP real e grava no H2. Na [[wiki/concepts/piramide-de-testes]], isso é teste de integração ou de API, não unitário. É uma inferência minha, mas qualquer taxonomia comum classifica assim.

## Open Questions

- No pseudocódigo, ele diz "caso contrário, se for 1, eu vou imprimir par". É lapso: o ramo certo imprime "ímpar". O raw mantém a fala.
- "Erro técnico... que seria o controle de tempo" deve ser "controle de versão" (o assunto é Git). O ASR não troca essas palavras com facilidade, então pode ter sido lapso do próprio autor. Mantido literal.
- O "5%, 20 minutos" não tem base declarada.

## Raw Quotes

- "Tentar aprender um framework [...] sem antes dominar a lógica de programação é como se tu fosse tentar escrever poesia em um idioma que tu não domina."
- "Comentários, eles não são enfeites."
- "Antecipar os erros é um sinal de maturidade como desenvolvedor."
- "Você não precisa saber tudo, mas você precisa estar disposto a aprender sempre."
