---
type: source
title: "Entendendo o ATS e como isso afeta o currículo (Augusto Galego)"
aliases: ["aula de ATS do Galego", "entendendo o ATS", "como vencer o ATS"]
date_created: 2026-12-10
date_updated: 2026-12-12
source_file: /home/nemomartins/Documentos/new/dev-study/raw/entendendo-o-ats-e-como-isso-afeta-curriculo-galego.md
source_url: ""
author: "Augusto Galego (inferido: pasta 'galego' e referências ao curso; ele não se nomeia na aula)"
date_published: ""
date_ingested: 2026-12-10
source_count: 0
tags: [carreira, curriculo, ats, keywords, jobscan, indeed, enhancv, chatgpt]
skill: tech-mentor-leadership
status: draft
---

# Entendendo o ATS e como isso afeta o currículo

## TL;DR

Aula de ~11 min do módulo Currículo e Cover Letter de [[wiki/entities/augusto-galego]], a que [[wiki/sources/introducao-curriculo-e-cover-letter-galego]] dizia que "todo mundo precisa assistir". O [[wiki/concepts/applicant-tracking-system|ATS]] é o software que escaneia o currículo atrás de keywords. Ele diz que 95% das maiores empresas dos EUA usam um e que, "segundo o Indeed", 75% dos candidatos são descartados nessa etapa, e ele mesmo avisa que esse número não deve ser levado "ao pé da letra". O ATS pesa onde há candidato demais: com mil candidatos, a empresa "pode descartar os 900 piores currículos"; com cem, provavelmente todos são lidos. Um "não" que chega em 5 ou 10 minutos quer dizer ATS ou vaga já encerrada. Para passar ([[wiki/concepts/otimizacao-ats-curriculo]]): formatação simples, sem imagens nem gráficos, PDF que aceite Ctrl F, título igual ao da vaga (por isso mais de um currículo) e as tecnologias principais repetidas: "Java só uma vez" não é o currículo de quem tem 5 anos de Java. Depois ele testa um currículo antigo, não otimizado, em três [[wiki/concepts/simulador-de-ats|simuladores]]: [[wiki/entities/jobscan]] (match rate de 42% contra uma vaga de Senior Backend Engineer Node do LinkedIn), [[wiki/entities/indeed]] (gramática, capitalização, 9,08 anos de experiência) e Enhancv (67/100 sem vaga nenhuma). Também sugere pedir ao ChatGPT que faça o papel de ATS. A meta é chegar a uns 70. Fecha com o diagnóstico: se você já chega às entrevistas, o problema não é o ATS. Se aplica para vagas que preenche e não chega, "é hora de olhar pra isso aqui com carinho". E não há segredo: tudo é o que o curso já ensina, mais o "match ali nas palavras certinho".

## Key Claims

| Claim | Evidência (no vídeo) | Confiança |
|---|---|---|
| ATS é usado por ~95% das maiores empresas dos EUA | "Salvo engano" | Alta na ordem de grandeza: `[external]` a Jobscan conta 97,8% da Fortune 500 em 2025 e 98,4% em 2024 ([Jobscan](https://www.jobscan.co/blog/99-percent-fortune-500-ats/)). Usar um ATS não quer dizer filtrar por ele |
| 75% dos candidatos são descartados pelo ATS, "segundo o Indeed" | Número atribuído ao Indeed; o próprio autor diz não saber de onde vem | Baixa: `[external]` o número remonta a um pitch de vendas de 2012 da Preptel, empresa de otimização de currículo que fechou em 2013, sem metodologia publicada ([The Interview Guys](https://blog.theinterviewguys.com/?p=1967), [HiringThing](https://blog.hiringthing.com/applicant-tracking-system-myths)) |
| Empresas pequenas e médias talvez nem usem ATS; outras usam sem descartar currículo | Raciocínio | Média: plausível, sem dado |
| Rejeição em 5 ou 10 minutos: ou o ATS barrou, ou a vaga já tinha fechado | Raciocínio | Média: há uma terceira causa que ele não cita, as perguntas eliminatórias do formulário (ver Open Questions) |
| O ATS importa em proporção ao volume: com 1.000 candidatos, 900 currículos podem ir fora; com 100, todos são vistos | Exemplo numérico ilustrativo | Média: a lógica de funil é sólida; os números são exemplo |
| O sistema automático raramente decide sozinho: trabalha "em conjunto com uma pessoa recrutadora" | Opinião | Média/alta: coerente com o `[external]` levantamento acima |
| O ATS parseia o currículo, então formatação simples, sem imagens nem gráficos, em PDF pesquisável | Opinião; demonstração com Ctrl F num currículo antigo | Alta: converge com [[wiki/concepts/estrutura-de-curriculo]] e [[wiki/concepts/checklist-de-curriculo]] |
| O título do currículo deve ser o da vaga, e isso justifica ter mais de um currículo | Jobscan não achou "Senior Backend Engineer" num CV com "Senior Backend Software Engineer" | Média: o simulador compara frase exata; ATS reais variam. Responde em parte à pergunta dos múltiplos currículos |
| Tecnologia principal deve aparecer várias vezes, uma por emprego em que foi usada | Exemplo de Java com 5 anos | Alta: mesma tese de [[wiki/concepts/otimizacao-ats-curriculo]] |
| Existe uma pontuação de 0 a 100, e ~70 já passa "na maioria dos eliminatórios" | Opinião | Baixa: o score de 0 a 100 é dos simuladores; o corte de 70 não tem fonte |
| O ranqueamento "não quer dizer de nada" se não houver mais candidatos do que a empresa consegue analisar | Raciocínio | Média |
| Simuladores não devem ser levados ao pé da letra, porque não se sabe qual ATS a empresa usa nem como | O Jobscan pediu "Content Creation" e o Indeed sugeriu um apóstrofo errado | Alta |
| Não há truque específico de ATS além do match de palavras | Opinião de fechamento | Alta como conselho |

## Os três simuladores na demonstração

| Ferramenta | Precisa de vaga? | O que mostrou | Limite apontado |
|---|---|---|---|
| [[wiki/entities/jobscan]] | Sim: cola a job description | Match rate de 42%; faltavam Kubernetes, SNS, SQS, CDN Optimization, alemão; sem endereço; título da vaga não encontrado; formato de datas; hard skills faltando (Microservices Architecture, Cloud Infrastructure, Sistemas Distribuídos, Digital Asset Management, Content Creation) | Freemium: a lista de hard skills pede upgrade; "Content Creation" mostra que a extração erra |
| [[wiki/entities/indeed]] | Não | Ortografia e capitalização (GitHub, node.js), tempo verbal ("implemented"), datas; extraiu 9,08 anos de experiência e o cargo mais recente | "A mais fraca"; a sugestão do apóstrofo ele acha errada |
| Enhancv | Não | 67/100; parseou 86% do currículo (o que faltou deve ser a foto); bullets sem número, sobretudo os antigos; exemplos do [[wiki/concepts/metodo-xyz]] | Freemium; critérios "do achismo dele", sem relação com vaga |
| ChatGPT | Opcional | Pode fazer o papel de ATS ou comparar currículo e vaga | Não demonstrado |

## Entidades

[[wiki/entities/augusto-galego]], [[wiki/entities/jobscan]], [[wiki/entities/indeed]], [[wiki/entities/linkedin]], [[wiki/entities/openai]] (ChatGPT), [[wiki/entities/github]], [[wiki/entities/java]], [[wiki/entities/nodejs]], [[wiki/concepts/kubernetes]], [[wiki/concepts/cdn]]. Enhancv, Django, SNS e SQS são citados sem página própria.

## Conceitos

[[wiki/concepts/applicant-tracking-system]] · [[wiki/concepts/otimizacao-ats-curriculo]] · [[wiki/concepts/simulador-de-ats]] · [[wiki/concepts/checklist-de-curriculo]] · [[wiki/concepts/estrutura-de-curriculo]] · [[wiki/concepts/mapeamento-de-requisitos-de-vagas]] · [[wiki/concepts/metodo-xyz]] · [[wiki/concepts/documentar-conquistas]] · [[wiki/concepts/curriculo-vs-portfolio]].

## Open Questions

- **O 75% do "Indeed".** O autor desconfia e acerta. `[external]` A origem mais citada é a Preptel (2012), que vendia otimização de currículo, o mesmo conflito de interesse dos simuladores de hoje. Uma pesquisa de 2025 com recrutadores diz que ATS quase nunca rejeita sozinho ([IT Brief](https://itbrief.co.uk/story/study-reveals-ats-rarely-auto-rejects-cvs-debunks-75-myth)). Não verifiquei a metodologia dessa pesquisa.
- **Rejeição em minutos tem uma terceira causa.** `[external]` Perguntas eliminatórias do formulário (autorização de trabalho, residência, pretensão salarial) barram candidatos sem que ninguém leia o currículo. A aula não fala delas.
- **Score de 0 a 100.** O número que a aula persegue (70) vem dos simuladores. Nem todo ATS ranqueia por similaridade e, quando ranqueia, o algoritmo não é público. O score é um sinal relativo, não o corte da empresa.
- **Título por vaga × descrição "intacta por quatro ou cinco anos".** Esta aula justifica mais de um currículo pelo título. Isso concilia com [[wiki/sources/curriculo-google-metodo-xyz-galego]]: o título e as keywords mudam por vaga, a descrição base fica. Ainda falta a aula que trata disso de frente.
- **Currículo com foto.** O CV de demonstração tinha foto (o Enhancv não a parseou); o curso manda tirar ([[wiki/concepts/checklist-de-curriculo]]). Ele avisa que é um currículo antigo, de propósito não otimizado.
- **Viés comercial:** aula de um curso pago do autor; as ferramentas ficam "linkadas na descrição", sem dizer se há afiliação.

## Raw Quotes

- "Ela realisticamente sabe que ela pode descartar os 900 piores currículos e jogar fora."
- "É hora de olhar pra isso aqui com carinho."
- "Não é nada cabuloso, não é nada secreto."

## Notas de ingest

Legenda SRT em português, limpa com **text-cleaner** sem tradução. Correções de ASR e passagens literais estão no [[wiki/log]]. Autoria inferida: o autor não se nomeia, mas fala do "curso", da "aula de melhoria de currículo" e da aula de mapeamento ("o processo ali descrito").

## Título da vaga e múltiplos currículos (2026-12-12)

[[wiki/sources/ter-multiplos-curriculos-galego]] dá o resto da resposta: as versões mudam o summary (o título com que você se apresenta), e o cargo passado pode ficar genérico. Não é uma versão por título de vaga.
