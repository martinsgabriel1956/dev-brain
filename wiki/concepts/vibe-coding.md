---
type: concept
title: "Vibe Coding"
aliases: ["vibe coding", "vibe-coding", "coding por vibração", "agentic coding", "orquestração de agentes"]
date_created: 2026-04-23
date_updated: 2026-12-14
source_count: 32
tags: [vibe-coding, agentes-ia, produtividade, divida-cognitiva, ai-brainfry, paralelismo-cognitivo]
skill: tech-mentor-ai
status: stable
---

## Definição

Vibe Coding é o padrão de trabalho onde o desenvolvedor orquestra múltiplos agentes de IA em paralelo, submetendo prompts continuamente enquanto aguarda resultados anteriores — criando múltiplas threads de desenvolvimento simultâneas.

O nome captura a sensação: você está "no flow", no ritmo, gerando código em alta velocidade. A paralisia aparece depois.

## O loop do Vibe Coding

```
1. Iniciar feature A → agente trabalha
2. Pensar em melhoria B → iniciar em background
3. Terceira ideia C → iniciar
4. Quarta ideia D → iniciar
...
N. Uma hora depois: 5 coisas iniciadas, metade de 3 implementadas
   Qual era a tarefa principal?
```

Resposta do dev: mais prompts → replanejamento → sensação de produtividade → mais prompts → sem entrega real.

## Por que o planejamento vicia

O looping entre prompt e replanejamento é reforçado positivamente:
- Planejar dá sensação de controle
- Gerar código dá sensação de progresso
- Revisar e finalizar é cognitivamente custoso e menos imediato

O resultado: alta iniciativa, baixa acabativa. Muitas branches abertas, poucos pull requests fechados.

## O gargalo real

> "A produtividade nunca foi o gargalo real. O gargalo real é a coerência, o foco, a finalização e o julgamento — saber o que você está fazendo e por quê."

Vibe Coding resolve o gargalo errado. Gera velocidade onde não havia gargalo; cria paralisia onde havia clareza.

## Quando Vibe Coding funciona

- Prototipagem exploratória sem compromisso de produção
- Tarefas isoladas com escopo claro e curto
- Geração de boilerplate bem definido
- [[mvp|MVPs]], documentação e testes — tarefas repetitivas de baixo esforço intelectual que a IA executa rápido e de forma confiável com um bom prompt, validando hipóteses de negócio (ver [[wiki/sources/vibe-coding-limites-maturidade-profissional]])

## O Limite Não É Técnico, É de Julgamento

Vender um sistema puramente vibe-coded como pronto para produção é uma ilusão — e desonesto quando quem vende já tem conhecimento técnico e ignora os riscos, ou não tem e finge que a IA resolveu tudo. O que a IA não supre sozinha:

- Arquitetura e integrações entre sistemas
- Segurança sem brechas exploráveis
- [[wiki/concepts/contexto-organizacional-para-arquitetura|Contexto organizacional]]: maturidade de plataforma, processo, know-how da empresa
- Análise de custo real vs. disposição do cliente a pagar

O uso saudável da IA por um arquiteto é para brainstorm, alternativas e explicar trade-offs — nunca para substituir o [[wiki/concepts/pensamento-critico|pensamento crítico]] sobre o negócio. Ver [[wiki/sources/vibe-coding-limites-maturidade-profissional]].

## Quando Vibe Coding falha

- Features que exigem decisões de arquitetura
- Qualquer código que vai para produção sem revisão humana compreensiva
- Times onde o entendimento compartilhado é crítico

## Mitigações práticas

**One task at a time** — um agente por vez, finalizar antes de iniciar.

**Definition of done inclui explicabilidade** — se você não consegue explicar o que foi gerado, não está pronto.

**Time-box de orquestração** — máximo de N agentes paralelos por sessão (N=2 é um bom começo).

**Review obrigatório antes de commit** — não aprovar o que não foi lido linha a linha.

**RFC como fonte da verdade + skill "Grill Me" invertendo quem revisa quem** — [[wiki/sources/rfcs-grill-me-e-o-risco-da-preguica-no-vibe-coding]] documenta uma mitigação de duas pernas: (1) [[wiki/concepts/rfc-request-for-comments|RFC]] escrita antes de codar, como norte que evita que a IA viole arquitetura; (2) a skill **Grill Me** ([[wiki/entities/matt-pocock]]), que faz a IA entrevistar o dev sobre decisões de implementação até entendimento mútuo — em vez do dev ler linha a linha o código gerado, é a IA que audita o entendimento do dev. É uma resposta direta ao mesmo sintoma já documentado nesta página ("a gente para de revisar código gerado pela IA, depois para até de revisar as próprias regras do sistema") quando os agentes passaram a rodar por mais tempo com harness próprio, sem deixar janela de revisão incremental.

## Ratchet de Baseline como Mitigação Mecânica (Não Depende de Disciplina)

[[wiki/sources/quality-gate-ratchet-multiplos-agentes-ia]] documenta uma mitigação de natureza diferente das duas anteriores (RFC e Grill Me, que dependem de disciplina humana de planejar/entender): o padrão [[wiki/concepts/ratchet-baseline]], que bloqueia mecanicamente, via CI, qualquer PR que piore métricas de qualidade em relação a uma baseline congelada. A vantagem declarada pelo autor é que isso permite deixar a IA escrever ~100% do código gerado por múltiplos agentes em paralelo sem depender de o dev revisar linha a linha — o controle de qualidade vira parte do pipeline, não do julgamento de quem está no flow do vibe coding.

## Relação com outros conceitos

- [[wiki/concepts/divida-cognitiva]] — vibe coding é o principal vetor de acúmulo de dívida cognitiva
- [[wiki/concepts/ai-brainfry]] — vibe coding em excesso leva a brainfry
- [[concepts/agentes-orquestracao]] — orquestração de agentes bem feita é o oposto de vibe coding

## O paradoxo do engenheiro autônomo

Vibe Coding não é exclusivo de quem perde controle. Um dev experiente e autônomo pode entrar no mesmo loop por escolha própria — e o burnout chega sem que ninguém tenha obrigado nada.

Antes: tarefa de 2 dias → termina em 2h → para, paga tech debt.
Agora: termina uma tarefa → 5 agentes já estão em outras → nunca para.

Ver [[wiki/sources/ia-salario-ou-carga-de-trabalho]] para o relato de primeira mão.

## Risco de Qualidade no Código Gerado

LLMs geram código para o caminho feliz. Os problemas invisíveis em dev que explodem em prod:
- **N+1 queries** — loops com queries individuais em vez de batch/JOIN (→ [[n-plus-um-detector]])
- **Race conditions** — sequências assíncronas sem considerar concorrência (→ [[property-based-testing]])
- **Memory leaks** — caches sem TTL, filas que nunca esvaziam

Quem não sabe verificar esses problemas não consegue revisar o código que a IA gerou. Ver [[wiki/sources/apagao-de-seniors-vibe-coding]] para técnicas práticas de detecção.

## Vibe Coding como Hype em Formação

Citado como exemplo de hype tecnológico em formação (junto com MCP) no momento de [[wiki/sources/como-identificar-o-proximo-hype-tecnologico]] — um assunto que "pipocava" repetidamente em múltiplos canais simultaneamente. Ver [[wiki/concepts/avaliar-hype-tecnologico]] para o modelo de decisão sobre quando vale a pena embarcar num hype como este.

## "Specs to Code" É Vibe Coding com Outro Nome

[[wiki/sources/fundamentos-de-software-importam-mais-que-nunca-na-era-da-ia]] argumenta que o movimento "specs to code" (nunca olhar o código gerado, só editar a especificação e reexecutar) é, na prática, vibe coding disfarçado de disciplina: mesmo padrão de decadência progressiva do código a cada rodada, só que sem a sensação óbvia de estar "no flow". A saída proposta pelo autor não é abandonar [[wiki/concepts/spec-driven-development|SDD]], mas reintroduzir disciplina de design — [[wiki/entities/fred-brooks|design concept]] compartilhado, [[wiki/concepts/ddd|linguagem ubíqua]] e [[wiki/concepts/modulo-profundo|módulos profundos]] — antes de qualquer geração de código.

## OpenCode Como Vibe Coding em Escala de Loop

[[wiki/sources/loop-engineering-niveis-dev-loop-jogo-mmo]] descreve o criador do OpenCode (Peter) como "mais vibe coder" — o próprio OpenCode foi construído com vibe coding — e nota que por isso nem tudo que ele defende sobre trabalhar "só em loops" encaixa diretamente em desenvolvimento enterprise mais complexo, ao contrário do criador do Claude Code (Boris), citado como referência mais aplicável a esse contexto.

## Autopentest Como Contraexemplo Deliberado ao Vibe Coding

[[wiki/sources/testes-de-seguranca-pentest-com-claude-code-pulsar-saas]] é um relato de primeira pessoa onde a própria autora enquadra explicitamente sua escolha metodológica como o oposto de vibe coding: em vez de pedir para o Claude Code "invadir o sistema" e aceitar o relatório, ela documenta e busca entender cada verificação de segurança encontrada, tratando o agente como professor/guia. Reforça o ponto já central nesta página — [[wiki/sources/vibe-coding-limites-maturidade-profissional|segurança é justamente uma das áreas onde vibe coding puro falha]] — mas do lado de quem *evitou* a falha ativamente, não do lado de um incidente já ocorrido: a defesa prática usada foi contexto extenso (documentação do sistema), escopo pequeno por sessão, e restrições explícitas sobre o que a IA podia decidir sozinha.

## A Armadilha de Manutenção do Vibe Code por Não-Devs

[[wiki/sources/code-review-morreu-uncle-bob-push-force-prod-lucas-montano]] traz duas anedotas-tese sobre o que acontece quando quem não é da área vibe coda algo que "fica bom": ele passa a mantê-lo. No caso relatado, um responsável por QA (não-dev) vibe-codou um Jira interno melhor que Jira/Linear/Trello (março/2026); ~4 meses depois o time voltou às ferramentas de mercado porque a manutenção da ferramenta interna estava consumindo a capacidade de trabalho deles. É a manifestação concreta, no eixo *manutenção*, do limite já central nesta página ("O Limite Não É Técnico, É de Julgamento"): software vibe-codado que sai do estágio de MVP/protótipo sempre passa a exigir melhorias e manutenção contínuas — e especializar um não-dev em manter software é, na prática, reinventar um time de TI. A mesma fonte usa isso para argumentar que "o dev ainda vai ser o cara que vai vibe codar", e que só faz sentido substituir dev por IA quando o *supply* já está suprido (o gargalo virou vender, não produzir).

## Checklist Delegado ao Próprio Agente Como Alternativa à Leitura Linha a Linha

[[wiki/sources/building-projects-in-the-ai-era-himanshu-singh]] descreve uma mitigação distinta das já documentadas acima (que dependem de disciplina humana de ler/entender ou de gate mecânico via CI): antes de cada commit, o autor pede explicitamente ao próprio agente que verifique best practices, qualidade dos comentários, consistência entre arquivos, ausência de vazamento de dado sensível e não-compromisso de segurança/UX — sem ler o código gerado linha a linha. É uma terceira via em relação a "Review obrigatório antes de commit" (leitura humana) e ao "Ratchet de Baseline" (gate mecânico via CI): aqui o critério de qualidade é verbalizado no prompt e a verificação delegada de volta ao próprio modelo que gerou o código, sem confirmação humana independente de que o checklist capturou os problemas reais. A fonte não relata nenhum incidente que essa prática tenha deixado passar — mas também não é comparada contra revisão humana equivalente.

## Contra-exemplo: spec + agentes sem "vibe", mas com dívida de entendimento

Em [[wiki/sources/omxterm-terminal-web-pty-websocket-ssh-deploy-docker-traefik-otavio-miranda]] o autor diz que **não** fez vibe coding (tinha PRD, issues auditadas, revisão por agentes), e mesmo assim perdeu o controle do entendimento do código. Indica que processo rígido de geração não elimina a [[wiki/concepts/comprehension-debt]]. Ver [[wiki/concepts/auditoria-de-issue-por-agente-de-contexto-limpo]].

## Vibe Codar = Vibe Ler

[[wiki/sources/no-robots-in-the-gym-ia-tarefas-de-academia-ler-e-escrever]] iguala vibe coding a [[wiki/concepts/vibe-leitura]]: assim como pedir à IA o resumo de um livro não ensina literatura, fazer 90% vibe codando não forma um bom escritor de código manual. Usar a IA "como professor", aqui e ali, pode funcionar. O autor deixa em aberto se escrever código à mão ainda importa.

## Definição original e quando ainda serve (Balta)

[[wiki/entities/balta]] usa a definição original de [[wiki/entities/andrej-karpathy]] (fevereiro de 2025): se render às vibes e esquecer que o código existe; ciclo prompt → gerar → executar → prompt, revisão opcional e contexto que morre com o chat. Serve para o descartável (scripts, editores de Markdown, protótipos a partir de design system, POC, testar uma stack nova); falha em sistemas que vivem anos, times (a IA é estocástica, cada pessoa obtém um resultado diferente), regra de negócio real e ambientes com auditoria. Ele contrapõe com [[wiki/concepts/spec-driven-development]] e chama de "vibe code disfarçado" aceitar sem ler o que a IA sugere numa spec. [[wiki/sources/spec-driven-development-o-que-e-balta]]

## Key Sources
- [[wiki/sources/o-que-faz-um-engenheiro-de-ia-ser-bom-ronald-hulk]] — vibe coding sem acabamento deixou de ser vantagem em take-home ([[wiki/concepts/acabamento-em-take-home]]); ponto de partida para quem não é de software ([[wiki/concepts/ciclo-construir-e-aprender-em-ia]])

- [[wiki/sources/omxterm-terminal-web-pty-websocket-ssh-deploy-docker-traefik-otavio-miranda]] — processo rígido com agentes ainda gera dívida de entendimento

- [[wiki/sources/pilares-desenvolvimento-com-ia-contrato-de-revisao-waves]] — demo 'go horse' (sem plano, sem CLAUDE.md) mostrando por que funciona mas gera problemas de qualidade e segurança
- [[wiki/sources/building-projects-in-the-ai-era-himanshu-singh]] — dois projetos construídos sem nenhum código lido ou escrito manualmente; checklist de verificação pré-commit delegado ao agente como substituto da leitura linha a linha; reinício de sessão ao notar alucinação; screenshot como referência para UI; agente único, sem swarm
- [[wiki/sources/code-was-never-the-hard-part-reacao-lucas-montana]] — relato de staff/tech lead/sênior sem escrever código manual há meses, 20-25 PRs/semana, revisão automatizada substituindo leitura humana
- [[wiki/sources/divida-cognitiva-ai-brainfry]]
- [[wiki/sources/code-review-morreu-uncle-bob-push-force-prod-lucas-montano]] — armadilha de manutenção do vibe code por não-devs (Jira interno revertido); "quem não é da área vira TI"
- [[wiki/sources/ia-salario-ou-carga-de-trabalho]]
- [[wiki/sources/apagao-de-seniors-vibe-coding]]
- [[wiki/sources/roadmap-dev-senior-2026]] — pilar 5: ciclo de degradação via IA → ver [[wiki/concepts/ia-ciclo-dependencia]]
- [[wiki/sources/por-que-devs-nao-terminam-projetos]] — vibe coding elimina o mecanismo de luta → ver [[wiki/concepts/aprendizado-por-luta]]
- [[wiki/sources/vibe-coding-limites-maturidade-profissional]] — onde vibe coding brilha (MVP, docs, testes) vs. onde exige julgamento humano (arquitetura, segurança, contexto de negócio)
- [[wiki/sources/como-identificar-o-proximo-hype-tecnologico]] — citado como exemplo de hype em formação, no momento do vídeo
- [[wiki/sources/fundamentos-de-software-importam-mais-que-nunca-na-era-da-ia]] — "specs to code" como vibe coding disfarçado
- [[wiki/sources/codigo-gerado-por-ia-mais-falhas-seguranca-degradacao-iterativa]] — reforço quantitativo independente do ponto "segurança nunca é padrão": ~2,77x mais falhas de segurança que código humano, e piora ainda mais a cada rodada de refinamento (ver [[wiki/concepts/degradacao-de-seguranca-iterativa-ia]])
- [[wiki/sources/loop-engineering-niveis-dev-loop-jogo-mmo]] — criador do OpenCode citado como "mais vibe coder" (fez o próprio OpenCode via vibe coding)
- [[wiki/sources/rfcs-grill-me-e-o-risco-da-preguica-no-vibe-coding]] — RFC + skill Grill Me como mitigação prática à perda de janela de revisão incremental
- [[wiki/sources/quality-gate-ratchet-multiplos-agentes-ia]] — ratchet de baseline como mitigação mecânica via CI, alternativa/complemento à disciplina de RFC e Grill Me
- [[wiki/sources/system-design-simulador-hotel-booking-replit]] — argumenta que [[wiki/concepts/entrevista-system-design|system design]] é justamente o conhecimento que quem vibe coda (mesmo sem saber programar) não pode delegar para a IA, já que é o que determina se a arquitetura do produto escala; demonstra o fluxo de criação de um SaaS com [[wiki/entities/replit|Replit]] e um colaborador convidado ([[wiki/entities/augusto-galego]])
- [[wiki/sources/vale-a-pena-estudar-microsservicos-mesmo-sem-usar]] — argumenta que fundamentos de arquitetura (ex.: microsserviços) são o que permite ao dev distinguir uma boa sugestão de IA de "salada de letrinhas bonitas"; a IA acelera decisão mas não substitui a curadoria de quem entende o contexto do sistema — mesma fronteira já documentada acima em "O Limite Não É Técnico, É de Julgamento", agora reforçada por uma terceira fonte independente
- [[wiki/sources/testes-de-seguranca-pentest-com-claude-code-pulsar-saas]] — autopentest guiado como contraexemplo deliberado ao vibe coding em segurança
- [[wiki/sources/vibe-coding-env-exposto-idor-account-takeover-rce-loja-ia]] — cadeia de ataque completa (pentest ofensivo, não relato de processo) contra uma loja construída inteiramente via vibe coding (Cursor, Lovable, Claude Code); reforço estatístico externo ao ponto já central desta página ("segurança sem brechas exploráveis" como algo que a IA não supre sozinha)
- [[wiki/sources/cinco-escolas-programacao-com-ia]] — distinção de Antirez entre "automatic programming" e vibe coding, formulada de forma independente ao migrar de posição anti-agente para uso intensivo de agentes
- [[wiki/sources/vibe-coding-jogos-um-prompt-vs-varios-estagios-produto]] — caso concreto de vibe coding de jogo (golfe na Unreal) com agente em full access; a diferença entre "1 prompt" e "8 prompts" é conhecimento de domínio + bom senso no prompt + colocar o agente em loop, não o modelo. Traz também um contraexemplo pontual ao "segurança nunca é padrão": o agente projetou a integração jogo↔celular com superfície de rede minimizada sem ser pedido (ver [[wiki/concepts/agent-containment]])
- [[wiki/sources/brute-force-painel-admin-vibe-coding-pizzaria-burp-ffuf-hydra]] — segundo caso de pentest ofensivo contra app vibe coded; painel admin pedido explicitamente ao prompt, mas sem rate limit, lockout, CAPTCHA ou MFA — senha quebrada por brute force com Burp Intruder, ffuf e Hydra

## Distinção de Antirez: "Automatic Programming" vs. Vibe Coding

[[wiki/sources/cinco-escolas-programacao-com-ia]] traz uma formulação independente da mesma fronteira já central nesta página, vinda de [[wiki/entities/antirez]] (criador do Redis) ao migrar publicamente de posição "anti-agente raiz" para uso intensivo de agentes:

- **Automatic programming** — usar um agente com direção e critério de qualidade explícitos; o código gerado continua sendo *seu*, porque você entendeu a decisão e é responsável por ela, mesmo que a mão que digitou tenha sido a do agente.
- **Vibe coding** — aceitar o que a máquina produz sem entender; o dev "vira um despachante de código" ("sabor dev").

O ponto novo trazido por essa fonte, em relação ao que já estava documentado: a distinção é **ortogonal ao quanto de autonomia se delega** (ver [[wiki/concepts/autonomy-slider]]) — dá para fazer vibe coding aceitando toda sugestão de um simples autocomplete sem ler, e dá para fazer automatic programming num agente rodando em loop sem supervisão em tempo real, desde que os critérios de verificação sejam entendidos e definidos por quem delegou. Reforça, de fora da wiki e com vocabulário próprio, a mesma tese já central aqui: o limite não é técnico, é de julgamento — ver [[wiki/concepts/escolas-de-programacao-com-ia]] para o mapa completo das posições que motivaram essa virada de Antirez.

## Segurança Nunca é Padrão em Código Gerado por IA — Caso Concreto

[[wiki/sources/vibe-coding-env-exposto-idor-account-takeover-rce-loja-ia]] é o primeiro caso na wiki de demonstração ofensiva completa (não relato nem aula teórica) contra um sistema construído do zero via vibe coding: a partir de um único `.env` publicamente acessível — que a IA que gerou a aplicação nunca pensou em proteger —, um pentester encadeia [[wiki/concepts/idor]], [[wiki/concepts/account-takeover]] e [[wiki/concepts/upload-arbitrario-rce|RCE]] em menos de 10 minutos, sem quebrar nenhuma senha. Cita também estatísticas externas (não verificadas por esta fonte isoladamente) associando código gerado por IA a um número crescente de CVEs e a alta incidência de vulnerabilidades do OWASP Top 10. Reforça de forma concreta o ponto já registrado nesta página em "O Limite Não É Técnico, É de Julgamento": a lacuna não é a IA "não saber" gerar código seguro em teoria, é que ninguém no fluxo de vibe coding pediu ou verificou isso.

## Segundo Caso: Painel Admin Pedido Explicitamente ao Prompt, Sem Nenhuma Defesa de Login

[[wiki/sources/brute-force-painel-admin-vibe-coding-pizzaria-burp-ffuf-hydra]] é uma variação do caso anterior com uma nuance específica: aqui o painel administrativo **foi pedido explicitamente** no prompt ("cria um site de pizzaria com painel para eu gerenciar meus pedidos") — não é uma superfície acidental como o `.env` do caso da loja. A IA entrega o painel funcional, mas sem rate limit, sem account lockout, sem CAPTCHA, sem MFA e com mensagens de erro de login que vazam quais usuários existem (user enumeration) — permitindo que a senha do admin seja quebrada por brute force em segundos com três ferramentas diferentes (Burp Intruder, ffuf, Hydra). O enquadramento do autor generaliza o ponto já registrado em "O Limite Não É Técnico, É de Julgamento": a IA entrega literalmente o que foi pedido no prompt, não o que o requisito de negócio implicava — um painel de gerenciamento de pedidos implica autenticação robusta, mas ninguém pediu isso explicitamente, então ninguém recebeu.

## Relato de Mercado: Staff/Tech Lead/Sênior Sem Escrever Código Manualmente Há Meses

[[wiki/sources/code-was-never-the-hard-part-reacao-lucas-montana]] traz um relato de primeira mão, não estatística formal: em grandes empresas, staff engineers, tech leads e sêniores relatam não escrever código manualmente há meses, com times liberando "milhares de dólares por dia" de uso de IA e produzindo 20-25 PRs por semana — a ponto de a revisão de código deixar de ser leitura humana linha a linha e virar estrutura de verificação automatizada (ver [[wiki/concepts/quality-gate]]). A mesma fonte nota que a previsão de [[wiki/entities/anthropic|Dario Amodei]] sobre o fim do código escrito manualmente em ~6 meses, motivo de piada quando feita, "errou o prazo por 8-12 meses, não a tese" — se confirma como realidade atrasada, não como exagero.

## Relação

Se humanos não leem o código, o argumento de [[wiki/concepts/c-como-linguagem-alvo-de-codigo-gerado-por-ia]] ganha força; mas o ônus de verificação cresce [inferência].

## Key sources

- [[wiki/sources/c-linguagem-do-futuro-na-era-da-ia-bora-tomar-cafe]] — implicação para a escolha de linguagem
- [[wiki/sources/c-linguagem-do-futuro-ia-assembly-opcode-safe-source-ricardo-albuquerque]] — IA já gera código de nível de produção segundo o autor; implicação para linguagem-alvo

## Key sources (adição 2026-10-08)

- [[wiki/sources/por-que-programadores-tem-os-melhores-prompts-ia-amplia-distancia-balta]] — Pedir sem saber o que quer produz "cara bonita enfeitando sonho ruim" ([[wiki/concepts/clareza-antes-do-prompt]]).

## Caso: App Pessoal Feito num Voo

App de viagem em 6 h com Opus 5.5 (agregador de recomendações + LLM como classificador + Maps/calendário), declaradamente sem virar SaaS — uso legítimo de protótipo pessoal; não prova substituição de um squad em produto com usuários. Ver [[wiki/sources/tendencia-vale-do-silicio-programador-generalista-vs-especialista]].

## Key sources (adição 2026-10-30)

- [[wiki/sources/tendencia-vale-do-silicio-programador-generalista-vs-especialista]] — app pessoal em 6 h num voo como argumento pró-generalista
- [[wiki/sources/no-robots-in-the-gym-ia-tarefas-de-academia-ler-e-escrever]] — vibe codar = vibe ler; 90% vibe codando não ensina a escrever código à mão

## ArtCraft: Vibe Coding Alcança a Suíte, Não o Produto

O [[wiki/entities/artcraft]] é o caso de uma suíte inteira (alternativas a Photoshop, Premiere, Word, Excel, PowerPoint) feita com ajuda do Claude, e as críticas são as de sempre: segurança, manutenção e um único dev sustentando tudo. [[wiki/sources/nao-clonaram-a-adobe-artcraft-software-alem-do-codigo]] lembra que no começo "a gente tirava sarro" do vibe coding ("quem cospe para cima cai na testa") e muda o foco: mesmo que o código funcione, gerar funcionalidade não gera o produto, porque falta suporte, processo, marca e continuidade ([[wiki/concepts/software-alem-do-codigo]]).

## Key sources (adição 2026-12-09)

- [[wiki/sources/nao-clonaram-a-adobe-artcraft-software-alem-do-codigo]] — ArtCraft: suíte inteira gerada com IA; o código não é o produto

## Key sources (adição 2026-12-14)

- [[wiki/sources/spec-driven-development-o-que-e-balta]]: definição de Karpathy, usos legítimos e tabela vibe coding × SDD
