---
type: concept
title: "Simulador de ATS"
aliases: ["ATS checker", "ATS score", "resume scanner", "match rate de currículo", "ferramenta de ATS"]
date_created: 2026-12-10
date_updated: 2026-12-10
source_count: 2
tags: [carreira, curriculo, ats, ferramentas]
skill: tech-mentor-leadership
status: stub
---

# Simulador de ATS

Ferramenta do lado do candidato que parseia o currículo como um [[wiki/concepts/applicant-tracking-system|ATS]] faria e devolve um score, em geral de 0 a 100. Há dois tipos:

- **Contra uma vaga:** cola-se a job description e a ferramenta mede o match de keywords, título e hard skills. Exemplo: [[wiki/entities/jobscan]].
- **Sem vaga:** avalia formatação, gramática e impacto quantificado por critérios próprios. Exemplos: [[wiki/entities/indeed]] e Enhancv.

Um LLM (ChatGPT) também pode fazer o papel de ATS se receber o currículo e a vaga.

## Como usar

[[wiki/sources/entendendo-o-ats-e-como-isso-afeta-curriculo-galego]] mira uns 70 pontos e usa a lista do que falta como roteiro: o que você tem e não escreveu (Microservices Architecture, Cloud Infrastructure) entra no currículo; o que você não tem (Kubernetes, alemão) fica de fora. O próprio autor avisa: os números não valem "ao pé da letra", porque não se sabe qual ATS a empresa usa nem como. O Jobscan pediu "Content Creation" numa vaga de backend, e o título "Senior Backend Software Engineer" não casou com "Senior Backend Engineer".

## Limites

- O score é do simulador, não da empresa. `[external]` A maioria dos ATS guarda e busca candidaturas; o corte costuma vir de perguntas eliminatórias ou de um recrutador filtrando ([HiringThing](https://blog.hiringthing.com/applicant-tracking-system-myths)).
- Quem vende o simulador ganha quando o ATS parece um filtro brutal. `[external]` O "75% dos currículos são rejeitados" nasceu num pitch da Preptel, que vendia esse serviço ([The Interview Guys](https://blog.theinterviewguys.com/?p=1967)).
- Otimizar para o score não deve criar habilidade sem evidência: ver a tensão em [[wiki/concepts/otimizacao-ats-curriculo]].

## Ver também

- [[wiki/concepts/otimizacao-ats-curriculo]]
- [[wiki/concepts/checklist-de-curriculo]]: o item "passa numa ferramenta de ATS"

## Key sources

- [[wiki/sources/entendendo-o-ats-e-como-isso-afeta-curriculo-galego]]: Jobscan, Indeed, Enhancv e ChatGPT testados num currículo antigo

## Nuvem de palavras como auditoria (2026-12-10)

[[wiki/sources/curriculo-para-a-gringa-murillo-pezzuol-galego]] usa uma ferramenta de nuvem de palavras, ou o ChatGPT, com o texto do CV e compara as palavras mais frequentes com o que a vaga pede ("auditoria de palavras"). É um simulador mais simples: mostra frequência, não match.

- [[wiki/sources/curriculo-para-a-gringa-murillo-pezzuol-galego]]
