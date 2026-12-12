---
type: source
title: "Análise de currículos (módulo Currículo e Cover Letter, autoria inferida: Augusto Galego)"
aliases: ["análise de currículos", "revisão de três currículos", "review de CV ao vivo"]
date_created: 2026-12-12
date_updated: 2026-12-12
source_file: /home/nemomartins/Documentos/new/dev-study/raw/analise-de-curriculos-galego.md
source_url: ""
author: "Augusto Galego (autoria inferida: pasta de transcrições 'galego' e referência à 'aula de checklist de currículo'; o nome não é dito)"
date_published: ""
date_ingested: 2026-12-12
source_count: 0
tags: [carreira, curriculo, ats, metodo-xyz, metodo-star, tech-stack, keywords, review]
skill: tech-mentor-leadership
status: draft
---

# Análise de currículos

## TL;DR

Aula (~22:30) do módulo Currículo e Cover Letter em que [[wiki/entities/augusto-galego]] (autoria inferida) revisa **três currículos** públicos com o [[wiki/concepts/checklist-de-curriculo]] aberto ao lado, marcando pontos positivos em verde e negativos em vermelho. **1. Estudante back-end brasileiro (FATEC):** formatação boa (sem cores, gráficos nem tabelas, negrito com parcimônia, datas no mesmo padrão), contato completo; falta seção de línguas, o [[wiki/concepts/profile-summary|about]] é genérico, "JS" deveria ser "JavaScript" porque o recrutador dá Ctrl F na palavra inteira, e as descrições de faculdade, técnico e experiências são vagas ("etc", "todo o sistema de tranca": qual banco, qual linguagem, qual resultado?). Esquecidos e lembrados depois: Git, controle de versão, CI/CD e o framework do PHP (Laravel). **2. Estudante de fora, "estilo gringa" (pelos Boy Scouts e o GPA, provavelmente dos EUA):** "quase ideal". Educação com GPA 3.8, minor e matérias relevantes; vários estágios (Microsoft e outros) com bullets específicos e alguns números (accuracy de 78% para 83%). Faltam número no experimento de algoritmos de ordenação, links de GitHub dos projetos e "melhor em quanto?" no compressor de imagens. Hobbies (Taekwondo, Eagle Scout) "não fazem diferença". Veredito: passa fácil para júnior, talvez pleno. **3. Front-end brasileiro:** duas páginas "e duas frases" (cabe em uma), dois resumos genéricos, inglês dentro do resumo em vez de seção de idiomas, estágio, júnior e pleno na mesma empresa misturados num bloco só (separar em três), "rede social para assinantes" sem stack nem detalhe, datas "concluído em 2022" sem início. Ponto alto: migração Vue 2.6 → 3, que ganharia com o porquê e o resultado.

## Key Claims

| Claim | Evidência | Confiança |
|---|---|---|
| Espaço em branco não tira pontos, mas sinaliza espaço para mais informação | CV 1 | Alta: é sobre uso do espaço, não penalidade |
| Não abrevie keywords: o recrutador pode buscar "JavaScript", não "JS" | CV 1; repetido no CV 2 ("JavaScript, não JS") | Alta para o Ctrl F humano; `[external]` ATS modernos às vezes normalizam sinônimos, mas não há garantia |
| Summary genérico ("apaixonado por tecnologia") tem "grandes chances de não ser lido" | CV 1 e CV 3 | Alta: consistente com [[wiki/sources/formato-de-um-bom-curriculo-galego]] |
| Idioma vai numa seção de línguas, não no resumo | CV 1 (ausente) e CV 3 (no resumo) | Alta: item do checklist |
| Estudante com experiência: "tanto faz" educação ou experiência primeiro | CV 1 | Média: o checklist separa CV universitário e profissional |
| O ponto fraco mais comum é especificidade: qual banco, quais features, qual resultado | CV 1 ("é geralmente onde as pessoas pecam mais") | Alta: o mesmo eixo do [[wiki/concepts/metodo-xyz]] |
| "Etc" num bullet "não pega muito bem" | CV 1 | Alta |
| Mencione Git, controle de versão, CI/CD e o framework (PHP → Laravel) | Aparte sobre o CV 1 | Média: Laravel é suposição dele ("geralmente tem um Laravel aí") |
| Tech stack por experiência, ou global no fim quando são só estágios | CV 2; ele depois nota que o CV já tinha a seção | Média: tensão com uma página, ver [[wiki/concepts/checklist-de-curriculo]] |
| Projeto pede link, número e, se é app, usuários | CV 2 ("melhor em quanto? Me dá um número aí") | Alta |
| Hobby sem relação (faixa preta, escoteiro) não faz diferença; hackathon sim | CV 2 | Média: opinião; a aula do formato aceita hobby "se sobrar espaço" |
| Cargos diferentes na mesma empresa viram experiências separadas | CV 3 (estágio, júnior, pleno) | Alta como prática; mostra a progressão |
| Migração de stack (Vue 2 → 3) deve dizer por que e o que melhorou | CV 3 ("ficou mais rápido em quanto?") | Alta |
| Datas com início e fim, não "concluído em 2022" | CV 3 | Alta: item do checklist |
| Currículo de duas páginas "e duas frases" deve caber em uma | CV 3 | Alta para o nível dele |

## Entidades

[[wiki/entities/augusto-galego]] (autoria inferida), [[wiki/entities/github]], [[wiki/entities/linkedin]]. Citados sem página: FATEC, Udemy, Microsoft, Azure, Laravel, Vue, SMHacks, Startup Shell. Flow Designer e Integration Hub ("não sei o que que são essas coisas") são, `[external]`, ferramentas da plataforma ServiceNow (https://www.servicenow.com).

## Conceitos

[[wiki/concepts/checklist-de-curriculo]] · [[wiki/concepts/estrutura-de-curriculo]] · [[wiki/concepts/otimizacao-ats-curriculo]] · [[wiki/concepts/applicant-tracking-system]] · [[wiki/concepts/metodo-xyz]] · [[wiki/concepts/metodo-star-bullet-points]] · [[wiki/concepts/profile-summary]] · [[wiki/concepts/documentar-conquistas]] · [[wiki/concepts/curriculo-vs-portfolio]] · [[wiki/concepts/curriculo-para-vaga-internacional]] · [[wiki/concepts/ingles-para-desenvolvedores]].

## Open Questions

- **Ordem educação × experiência.** O checklist trata como regra (universitário: educação primeiro; profissional: experiência). Aqui, para estudante que já trabalhou, "tanto faz". No CV 2 ele primeiro estranha a educação em cima, depois percebe que tudo era estágio e aceita.
- **Tech stack: por experiência ou global?** Ele sugere as duas e prefere a global para estágios. [[wiki/sources/curriculo-para-a-gringa-murillo-pezzuol-galego]] põe Tech Stack em cada emprego.
- **Hobbies.** "Não faz diferença nenhuma" aqui; "se sobrar espaço" na aula do formato. Não chega a ser contradição.
- **"Desenvolvedor no back-end"** no CV 3, que é de front-end: provável lapso de fala; ficou literal no raw.
- **Viés:** os três CVs foram postados na internet; não se sabe se o CV 3 tinha header (ele mesmo diz que não sabe). Material de curso pago do autor.

## Raw Quotes

- "O recrutador talvez não dê Ctrl F em JS, talvez ele dê Ctrl F em JavaScript"
- "Principalmente no ponto de especificidade sobre as experiências. É geralmente onde as pessoas pecam mais."
- "Pô, melhor em quanto? Me dá um número aí."

## Notas de ingest

Legenda SRT `~/Documentos/new/transcribe/transcricoes/galego/Análise de Currículos.pt.srt`, em português, limpa com **text-cleaner** em `raw/analise-de-curriculos-galego.md` com três `##`, um por currículo. Correções de ASR e trechos literais na entrada de 2026-12-12 do `wiki/log.md`.

## Continuação (2026-12-12)

A aula seguinte, [[wiki/sources/mais-analises-de-curriculos-galego]], revisa mais dois CVs e parece encerrar a parte de currículo do módulo. A promessa do fim desta ("vou ver se eu faço mais uma aula") foi cumprida.
