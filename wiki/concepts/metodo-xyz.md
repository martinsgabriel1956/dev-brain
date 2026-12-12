---
type: concept
title: "Método XYZ (fórmula de currículo do Google)"
aliases: ["método XYZ", "fórmula XYZ", "XYZ formula", "Accomplished X as measured by Y by doing Z", "método XYZ do Google"]
date_created: 2026-12-04
date_updated: 2026-12-12
source_count: 10
tags: [carreira, curriculo, bullet-points]
skill: tech-mentor-leadership
status: draft
---

# Método XYZ

Fórmula para escrever cada experiência do currículo num único bullet: **"atingiu X conforme mensurado por Y fazendo Z"**, ou seja, o que você entregou (X), medido como (Y), fazendo o quê (Z) ([[wiki/sources/curriculo-google-metodo-xyz-galego]]). `[external]` Original em inglês: "Accomplished [X] as measured by [Y], by doing [Z]", divulgada em 2014 por Laszlo Bock, então chefe de People Operations do Google: começar com verbo de ação, medir o resultado com número, dar uma base de comparação e dizer o que foi feito ([Quartz](https://qz.com/201088/google-just-revealed-the-incredibly-simple-formula-for-killer-resumes)). Funciona mais como checklist das três partes do que como frase para copiar.

## As três partes na prática

Exemplo de [[wiki/entities/augusto-galego]], tirado de uma otimização de banco que ele fez:

- **X (o que foi atingido):** "Melhorei a usabilidade do nosso aplicativo XY"
- **Y (como foi medido):** "reduzindo o tempo de resposta de requests de 5 para 1 segundo"
- **Z (como foi feito, com a tecnologia):** "através da normalização e indexação de tabelas no Postgres"

E a reescrita de um bullet vago: "Developed internal tools for data processing" vira "…that reduced analysis time by 40%, by implementing parallel processing pipelines using Python and Celery". A frase original não estava errada, era só o X: faltavam impacto, motivo e tecnologia.

## Regras da aula

- **Número aproximado serve**, "desde que estejam na ordem de grandeza adequada": ele não lembrava os tempos exatos, mas sabia que eram ~5 s e passaram a ~1 s.
- **Impacto mensurado e tecnologia** são os dois itens que "as pessoas pecam bastante".
- **Especificidade com tato:** ferramenta mais técnica ("processamento paralelo utilizando Celery e Python") basta. Listar Pandas, sklearn, matplotlib ou a fila da AWS alonga a frase sem ganho; o alvo é que "alguém que domine a tecnologia também entenda mais ou menos o que você fez".
- **Concisão:** XYZ é a concisão aplicada; cada frase deve caber numa linha.

## XYZ vs. STAR

Para Galego, os dois são "parecidos" ou "complementares", e "ambas são perfeitamente adequadas"; ele prefere XYZ "porque eu acho que ela é um pouco menos prolixa" ([[wiki/sources/curriculo-google-metodo-xyz-galego]]). `[external]` A diferença de origem: XYZ cabe num bullet e põe o resultado na frente; STAR (Situação, Tarefa, Ação, Resultado) é uma narrativa mais longa, nascida para entrevista comportamental. Ver [[wiki/concepts/metodo-star-bullet-points]] e [[wiki/concepts/storytelling-em-entrevista]].

## Limite do exemplo

O Z de "normalização e indexação" mistura técnicas: o índice explica o ganho de leitura; normalizar raramente acelera consulta ([[wiki/concepts/normalizacao-de-dados]], [[wiki/concepts/database-index]]). O formato vale; o conteúdo técnico do Z precisa ser verdadeiro, porque é dele que sai a pergunta da entrevista.

## Relação com outros conceitos

- [[wiki/concepts/documentar-conquistas]]: sem registro do número (Y) na época, não há o que medir depois. `[skill: tech-mentor-leadership]` O brag document de `career-progression.md` pede o mesmo formato: "bullets com impacto mensurável, não lista de tarefas".
- [[wiki/concepts/otimizacao-ats-curriculo]]: o Z é onde a tecnologia aparece com contexto, achável pelo Ctrl F.
- [[wiki/concepts/curriculo-vs-portfolio]]: o Y é o que aproxima a promessa da prova.
- [[wiki/concepts/estrutura-de-curriculo]]: bullets XYZ dentro de cada experiência, em ordem cronológica inversa.

## Key Sources

- [[wiki/sources/introducao-curriculo-e-cover-letter-galego]]: anunciado ao lado do STAR, sem definição
- [[wiki/sources/curriculo-google-metodo-xyz-galego]]: definição, três exemplos, preferência sobre o STAR e regras de especificidade

## A aula do STAR (2026-12-04)

Na aula dedicada ao STAR ([[wiki/sources/metodo-star-galego]]), Galego repete a preferência: XYZ é "um pouco mais conciso", e STAR em todo bullet "fica muito verboso". Os dois podem ser usados juntos, mesclados ou intercalados. O mesmo tipo de exemplo (otimização com índice no banco) aparece nas duas aulas: em XYZ cabe numa linha; em STAR vira quatro partes.

- [[wiki/sources/metodo-star-galego]] — STAR mais verboso que XYZ; podem ser combinados

## Item do checklist (2026-12-04)

[[wiki/sources/checklist-de-curriculo-galego]] tem o item "Nas experiências, está sendo utilizado o método XYZ ou o método STAR?", ao lado de "as conquistas atingidas no trabalho estão quantificadas?" e "evitam frases vagas e focam em resultados e impacto?". Ver [[wiki/concepts/checklist-de-curriculo]].

- [[wiki/sources/checklist-de-curriculo-galego]]

## Na prática, dentro do currículo (2026-12-04)

[[wiki/sources/formato-de-um-bom-curriculo-galego]] usa XYZ nos bullets de experiência ("serviço de processamento de pagamentos, serverless, em Java, para lidar com 5 mil requisições por dia e 99,99% de availability") e aceita também STAR ou só "qual resultado eu obtive através da utilização de qual tecnologia". Ressalva: 5 mil requisições por dia é carga baixa (~0,06/s), e o número escolhido diz tanto quanto o formato.

- [[wiki/sources/formato-de-um-bom-curriculo-galego]]

## Cobrado pelos simuladores (2026-12-10)

Em [[wiki/sources/entendendo-o-ats-e-como-isso-afeta-curriculo-galego]], o Enhancv marca os bullets sem número (sobretudo os antigos) e dá exemplos "do XYZ do Google". Quantificar o impacto é a primeira melhoria que ele aponta.

- [[wiki/sources/entendendo-o-ats-e-como-isso-afeta-curriculo-galego]]

## O teste da descrição de vaga (2026-12-10)

[[wiki/sources/curriculo-para-a-gringa-murillo-pezzuol-galego]] dá um teste para o bullet: tire-o do currículo e ponha numa job description. Se ainda servir, é descrição, não impacto. Os números do CV dele ([[wiki/sources/templates-curriculo-gringa-murillo-pezzuol]]): 10.4m requests por game week, -50% no tempo de login, +30% de code coverage, 10 milhões de transações conciliadas por mês.

- [[wiki/sources/curriculo-para-a-gringa-murillo-pezzuol-galego]]
- [[wiki/sources/templates-curriculo-gringa-murillo-pezzuol]]

## Especificidade como o erro mais comum (2026-12-12)

[[wiki/sources/analise-de-curriculos-galego]] usa o XYZ como régua em três CVs: "Que entregou qual resultado pro cliente, né? Aquilo que a gente sempre conversa. XYZ e método STAR." O que falta nos bullets fracos: qual banco (MySQL? Postgres?), quais features, qual linguagem, qual resultado. "Etc não pega muito bem." "Atuei como desenvolvedor de todo o sistema de tranca" não diz o que o sistema faz. Os bons exemplos têm o Y: classificador de 78% para 83% de accuracy, scraping 20% mais rápido. E onde houve medição (a escolha do algoritmo de ordenação em produção), "dava pra trazer um número". Na migração de Vue 2 para 3, o Y é o porquê: "ficou mais rápido em quanto?". Para ele, a falta de especificidade "é geralmente onde as pessoas pecam mais".

- [[wiki/sources/analise-de-curriculos-galego]]

## "Google. Pronto, acabou o currículo. Mas tá." (2026-12-12)

[[wiki/sources/mais-analises-de-curriculos-galego]] repete a régua: nem uma experiência no Google dispensa dizer o que foi feito, com o quê e com que resultado. Exemplos vagos: "reporting tool", "Next Generation Simulation Engine", "SMS pra melhorar a response rate" ("me dá um número, melhorou como?"), "corrigindo bugs e implementando funcionalidades" ("me cita uma"). O bom exemplo do módulo: "integração de serviços via JMS, JCA, REST e SOA". No fechamento, de novo: o que quase sempre falta é o detalhamento das atividades no trabalho.

- [[wiki/sources/mais-analises-de-curriculos-galego]]
