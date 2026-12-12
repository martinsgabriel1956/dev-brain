---
type: concept
title: "Otimização de Currículo para ATS"
aliases: ["ATS", "applicant tracking system", "robô que lê currículo", "keyword matching currículo"]
date_created: 2026-07-15
date_updated: 2026-12-12
source_count: 18
tags: [carreira, contratação, ats, currículo]
skill: tech-mentor-leadership
status: draft
---

# Otimização de Currículo para ATS

Antes de qualquer humano ler um currículo, a maioria das empresas passa o documento por um **ATS** (Applicant Tracking System) — um filtro automático que busca a presença e a recorrência de termos-chave da vaga (linguagem, framework, ferramenta) no texto do currículo.

## Como o filtro funciona na prática

- O ATS procura quantas vezes a tecnologia-base da vaga aparece no corpo do currículo (ex.: ".NET", "Python", "React")
- Uma única menção isolada é um sinal fraco — pode ser só um curso feito uma vez
- Repetir a tecnologia em **múltiplas seções** (resumo/"sobre mim", experiência, habilidades técnicas) sinaliza uso recorrente e real, não pontual
- Recomendação prática: pelo menos duas a três repetições da stack-alvo ao longo do documento

## PDF Pesquisável como Pré-Requisito Mecânico

[[wiki/sources/analise-curriculo-vaga-junior-desenvolvedor]] acrescenta um requisito mecânico anterior à contagem de repetições: o PDF do currículo precisa permitir Ctrl+F e retornar a palavra-chave — se o texto não é selecionável/pesquisável (por exemplo, currículo exportado como imagem), o ATS não encontra a keyword mesmo que ela apareça visualmente no documento. Um currículo com "TypeScript" citado três a quatro vezes ao longo do texto é dado como exemplo de repetição adequada.

## Habilidade Listada sem Evidência no Corpo do Currículo

A mesma fonte documenta um padrão recorrente nos três currículos analisados: uma tecnologia (no caso, Java) aparece na seção "habilidades técnicas" mas não é citada em nenhuma experiência, projeto ou curso do restante do documento. Isso não derruba o ATS (que só conta menções), mas compromete a etapa seguinte — a leitura humana — porque levanta a pergunta óbvia em entrevista: "onde você usou isso?". Reforça a distinção desta página entre repetição pontual (fraca) e repetição distribuída em múltiplas seções (forte): a keyword precisa aparecer também onde há contexto (experiência, projeto), não só na lista solta de habilidades.

## Relação com [[wiki/concepts/curriculo-vs-portfolio]]

Passar no ATS é só a primeira barreira — é sobre o currículo (a "promessa") ser lido por um humano. O link de GitHub/portfólio ativo é o que sustenta a promessa depois que o filtro automático deixa passar.

## O mesmo mecanismo fora do currículo: perfil de plataforma como metadado de busca

[[wiki/sources/duas-perguntas-linkedin-cursos-online-lei-de-sturgeon]] descreve o mesmo raciocínio aplicado a um lugar diferente: o perfil do [[wiki/entities/linkedin]]. Lá não é um ATS que filtra, é a recrutadora buscando diretamente por palavra-chave (tecnologia, senioridade, tempo de casa, região) numa ferramenta paga. O princípio é idêntico ao do ATS de currículo — título e competências não são vaidade, são metadados de busca — mas com uma inversão de custo: a busca da empresa é cara (licença de recrutamento pode custar dezenas de milhares de dólares/ano), enquanto preencher o próprio perfil de forma buscável tem custo zero para o candidato. Ver [[wiki/concepts/assimetria-de-custo-plataforma-de-contratacao]].

## Ver também

- [[wiki/concepts/curriculo-vs-portfolio]] — a etapa seguinte, depois de passar no ATS
- [[wiki/concepts/portfolio-backend-junior]] — o que compõe a prova técnica depois da triagem
- [[wiki/concepts/assimetria-de-custo-plataforma-de-contratacao]] — o mesmo mecanismo de metadados de busca aplicado ao perfil de uma plataforma de rede profissional em vez de a um documento de currículo

## Palavras-Chave Devem Vir das Vagas-Alvo, Não de uma Lista Genérica

[[wiki/sources/6-conselhos-carreira-programador-10-anos-experiencia]] conecta o mecanismo do ATS a um erro anterior: se o desenvolvedor não olhou primeiro o que as vagas-alvo pedem, corre o risco de otimizar o currículo para palavras-chave que não são as que os empregadores de fato buscam. Ver [[wiki/concepts/curriculo-vs-portfolio]] para a mesma tese aplicada ao processo de desenvolvimento de habilidades, não só ao texto do documento.

## Vagas como fonte de lacunas

[[wiki/sources/introducao-mapeando-vagas]] propõe ler os requisitos das vagas para achar lacunas do currículo ([[wiki/concepts/mapeamento-de-requisitos-de-vagas]]); a mesma leitura dá as palavras-chave para o ATS.

## CV sem cores nem gráficos

Na [[wiki/sources/frontpush-monetizacao-freelancer-como-construir-um-portfolio|aula 05 do módulo Monetização e Freelancer]], [[wiki/entities/nasser|Násser]] pede CV "preto no branco", sem cores, gráficos nem "eu sei 80% de tal tecnologia". O motivo dele é a imaturidade que isso revela, não o ATS, mas o resultado serve aos dois. Ver [[wiki/concepts/estrutura-de-curriculo]].

## O que destacar

A contagem de [[wiki/sources/mapear-requisitos-de-multiplas-vagas-galego]] diz o que "deixar mais em evidência no seu currículo": os itens que mais aparecem nas vagas-alvo ([[wiki/concepts/mapeamento-de-requisitos-de-vagas]]).

## Currículos por empresa no board

Em [[wiki/sources/acompanhando-as-applications-galego]], a aplicação seletiva é "customizada, bem desenhada pra aquela empresa", e o board no Notion guarda "alguns currículos diferentes" ao lado de cada candidatura ([[wiki/concepts/acompanhamento-de-candidaturas]]).

## Key sources

- [[wiki/sources/analise-curriculos-programador-junior-dicas-ats]]
- [[wiki/sources/6-conselhos-carreira-programador-10-anos-experiencia]] — palavras-chave do currículo devem vir do que as vagas-alvo pedem, não de uma lista genérica de habilidades já estudadas
- [[wiki/sources/duas-perguntas-linkedin-cursos-online-lei-de-sturgeon]] — mesmo mecanismo de metadados de busca, aplicado ao perfil do LinkedIn em vez de ao currículo
- [[wiki/sources/analise-curriculo-vaga-junior-desenvolvedor]] — PDF pesquisável como pré-requisito mecânico, e o padrão de habilidade listada (Java) sem nenhuma evidência de uso no corpo do currículo
- [[wiki/sources/introducao-mapeando-vagas]] — mapear requisitos das vagas
- [[wiki/sources/frontpush-monetizacao-freelancer-como-construir-um-portfolio]]: CV preto no branco
- [[wiki/sources/mapear-requisitos-de-multiplas-vagas-galego]] — contagem de requisitos define o que destacar
- [[wiki/sources/acompanhando-as-applications-galego]] — currículo customizado por empresa, guardado no board

## Um currículo por vaga: até que ponto? (2026-12-04)

[[wiki/sources/introducao-curriculo-e-cover-letter-galego]] anuncia uma aula sobre "ter múltiplos currículos ou não, mandar currículos diferentes para diferentes vagas" e "até que ponto faz sentido". A resposta não está na introdução. O mesmo módulo tem um checklist com o tipo de arquivo a exportar (ver o PDF pesquisável acima) e uma aula de ATS que "todo mundo precisa assistir".

- [[wiki/sources/introducao-curriculo-e-cover-letter-galego]] — múltiplos currículos e aula de ATS anunciados

## O Ctrl F do recrutador (2026-12-04)

[[wiki/sources/curriculo-google-metodo-xyz-galego]] trata a busca como Ctrl F humano, não só robô: o recrutador "precisa digitar JavaScript no Ctrl F e encontrar ali um bullet point". Daí duas regras: a tecnologia vai dentro do bullet ([[wiki/concepts/metodo-xyz|o Z do XYZ]]) e o currículo cita a família inteira do que você domina: quem sabe Node.js deve ter JavaScript, TypeScript e Express escritos. A tensão com a seção sobre habilidade sem evidência acima: listar tudo ajuda a ser achado, mas cada tecnologia sem contexto vira a pergunta "onde você usou isso?". O mesmo vídeo pede PDF, não DOCX.

- [[wiki/sources/curriculo-google-metodo-xyz-galego]] — Ctrl F do recrutador e família de tecnologias

## Itens de ATS no checklist (2026-12-04)

[[wiki/sources/checklist-de-curriculo-galego]] transforma esta página em itens: Ctrl F acha as palavras-chave no PDF exportado; o CV passa numa ferramenta de ATS (nenhuma citada); sem imagens nem tabelas "que possam dificultar a leitura por máquinas"; linguagens e ferramentas "proeminentemente visíveis"; e nenhuma "dependência" de tecnologia faltando (Django → Python; Node.js → JavaScript, às vezes TypeScript). O mesmo checklist pede tecnologia dentro de cada atividade, o que responde à objeção da habilidade solta. Ver [[wiki/concepts/checklist-de-curriculo]].

- [[wiki/sources/checklist-de-curriculo-galego]] — itens de ATS, Ctrl F e dependências de tecnologia

## Lido primeiro por máquina (2026-12-04)

[[wiki/sources/formato-de-um-bom-curriculo-galego]]: como o CV "vai ser lido primeiro por máquinas e depois por pessoas", qualquer ferramenta serve, desde que "cuspa um PDF que tenha links" e permita "buscar por palavras". A tech stack por emprego põe as tecnologias com contexto e, segundo ele, dispensa a seção solta de skills.

- [[wiki/sources/formato-de-um-bom-curriculo-galego]]

## A aula de ATS do curso (2026-12-10)

[[wiki/sources/entendendo-o-ats-e-como-isso-afeta-curriculo-galego]] junta as regras e acrescenta duas. (1) **Título igual ao da vaga:** o [[wiki/entities/jobscan]] não achou "Senior Backend Engineer" num CV com "Senior Backend Software Engineer"; por isso "a recomendação de mais de um currículo". (2) **Repetição por emprego:** "Java só uma vez" não é o currículo de quem tem 5 anos de Java; a tecnologia aparece em cada emprego em que foi usada, o que também responde à objeção da habilidade sem evidência. O peso do ATS depende do volume: com mil candidatos, "900 piores currículos" podem ir fora; com cem, todos são lidos. Diagnóstico: se você chega às entrevistas, o ATS não é o problema. Para medir, [[wiki/concepts/simulador-de-ats|simuladores]], com a ressalva de que o número não vale "ao pé da letra". `[external]` O "75% são descartados pelo ATS" que a aula cita (e de que desconfia) vem de um pitch de 2012 da Preptel, sem dados.

- [[wiki/sources/entendendo-o-ats-e-como-isso-afeta-curriculo-galego]] — título por vaga, repetição por emprego, volume como fator, simuladores

## O pulo do gato do Murillo, e onde ele conflita (2026-12-10)

[[wiki/sources/curriculo-para-a-gringa-murillo-pezzuol-galego]] divide o ATS em cinco regras. (1) **Matching language:** o CV de Java não casa com vaga de Go. (2) **Buzzword:** troque o jargão da empresa pelo termo global, com a sigla e o nome por extenso (ETL / Extract, Transform, Load). (3) **Títulos corretos:** "Java Software Engineer" em vez do título do contrato; para ele, isso mudou "da água pro vinho". (4) **Skill relevante:** se a vaga pede Docker e Kubernetes, estude o bastante e ponha no CV para chegar à entrevista. (5) **Auditoria de palavras:** uma nuvem de palavras do texto do CV mostra o foco real. A regra 4 **contradiz** a seção sobre habilidade sem evidência e a prática do Galego no Jobscan (o que não tem fica de fora). Leitura conciliadora: liste a skill estudada como estudo ou projeto, nunca dentro de um emprego. Os templates ([[wiki/sources/templates-curriculo-gringa-murillo-pezzuol]]) mostram a saída prática: uma linha de Tech Stack por emprego.

- [[wiki/sources/curriculo-para-a-gringa-murillo-pezzuol-galego]]: matching language, buzzword, títulos corretos, skill relevante, auditoria de palavras
- [[wiki/sources/templates-curriculo-gringa-murillo-pezzuol]]: Tech Stack por emprego, sigla e nome por extenso

## Não abreviar keywords (2026-12-12)

[[wiki/sources/analise-de-curriculos-galego]]: "o recrutador talvez não dê Ctrl F em JS, talvez ele dê Ctrl F em JavaScript". Escreva o termo por extenso. A mesma lógica pede tecnologias que o candidato usou e não listou: Git, controle de versão, CI/CD e o framework da linguagem (quem fez back-end em PHP "geralmente tem um Laravel aí"). É o inverso das "dependências" do checklist (Django implica Python): aqui a linguagem sugere o framework que falta. No CV "estilo gringa", ele conta as menções como o ATS faria: "JavaScript mencionado, JavaScript mencionado, C++ mencionado". `[external]` Alguns ATS normalizam sinônimos, mas não dá para contar com isso, e o Ctrl F humano não normaliza.

- [[wiki/sources/analise-de-curriculos-galego]]

## Stack completa e nomeada (2026-12-12)

[[wiki/sources/mais-analises-de-curriculos-galego]] cobra que a lista de ferramentas de cada experiência esteja completa: "C++, sistemas distribuídos só?" Faltam a lib, o framework e a cloud (quem trabalha no Google "deve estar usando o GCP"; é suposição dele). E "SQL" não basta: "É Postgres? Sempre pego nesse ponto." É o mesmo princípio de não abreviar keywords da aula anterior.

- [[wiki/sources/mais-analises-de-curriculos-galego]]

## A resposta: de um a três currículos (2026-12-12)

A aula prometida saiu: [[wiki/sources/ter-multiplos-curriculos-galego]]. Um CV por empresa é "loucura"; **de um a três** por tipo de vaga basta, e "mais que três é exagero". O que varia entre as versões é o summary ("sou dev back-end com X anos"), a seleção e a ordem dos bullets e a ordem das tecnologias. Nada de apagar experiência nem omitir tecnologia que você conhece. Só vale para vagas "de naturezas muito diferentes": quem aplica só para back-end Java precisa de um currículo. O risco que justifica a segunda versão é mandar um CV 100% back-end para vaga de front-end.

- [[wiki/sources/ter-multiplos-curriculos-galego]]
