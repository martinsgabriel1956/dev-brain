---
type: entity
title: "Anthropic"
aliases: ["Anthropic", "Antrópica"]
date_created: 2026-06-02
date_updated: 2026-12-17
source_count: 44
tags: [anthropic, claude, llm, harness, mcp, ia-para-devs, custo-de-ia, loop-engineering, claude-tag, slack, memory-layers, prompt-caching]
skill: tech-mentor-ai
status: stable
---

# Anthropic

Empresa de IA fundada em 2021, criadora da família de modelos Claude e do harness Claude Code. Responsável por diversas specs que viraram padrão de mercado: rules, skills, MCP (Model Context Protocol), subagents.

## Modelos Principais (2026)

| Modelo | Uso recomendado |
|---|---|
| Fable | Segundo [[wiki/sources/gestao-de-custo-velocidade-modelos-de-ia-fable-sol]], modelo mais forte da Anthropic no Artificial Analysis (pontuação 60) — recomendado para tarefas de alta complexidade/incerteza (arquitetura, quebra de feature complexa); também o mais caro e mais lento da família. Ver nota de ambiguidade com "Fable 5" em [[wiki/concepts/modelo-frontier]] |
| Opus 4.7 / 4.8 | Frontend, design, review de código; alternativa quase tão forte quanto Fable para tarefas complexas, a menor custo |
| Sonnet 4.6 / Sonnet 5 | Uso geral — menos recomendado para tarefas exigentes por Nauke; citado como bom fallback para tarefas simples/background |
| Haiku | Tarefas simples, custo baixo |

## Harness: Claude Code

Ver [[wiki/entities/claude-code]]. Principal harness de codificação da Anthropic; considerado o mais inovador do mercado em 2026 com features como: dream consolidation, scheduler, tool search lazy load, memória, worktrees.

## Specs que Viraram Padrão

- **Rules** (CLAUDE.md / project rules)
- **Skills** (conjuntos de instruções reutilizáveis)
- **MCP** (Model Context Protocol) — protocolo aberto para tools/resources
- **Subagents** — ver [[wiki/concepts/subagentes]]

## Relação com Google

Google fez investimento bilionário na Anthropic (cifra não confirmada na fonte; sugestão de verificar). Irônico dado que a Google também tem seu próprio harness (AntiGravity) e modelos (Gemini).

## Preços Históricos

Opus caiu de $15.75/M (input) para ~$5/M — movimento que tornou o uso do Opus mais acessível e aumentou sua adoção.

## Tokenizador e Token Tax

O tokenizador do Claude usa [[byte-pair-encoding]] com foco em inglês, resultando no pior multiplicador de custo para idiomas não-ingleses entre os principais provedores (OpenAI, Google). Português paga ~1.62× mais tokens que inglês — ver [[token-tax-multilingual]]. Não é intenção maliciosa; é consequência do corpus de treinamento ser predominantemente em inglês.

Demonstração via [[wiki/entities/vercel-ai-sdk]] com Claude 3.5 Haiku: o prompt `"Hello World"` (2 palavras) já consome 11 tokens de entrada — contra apenas 4 no Gemini 2.0 Flash Lite do Google para o mesmo prompt. Contagens de tokens de entrada/saída não são comparáveis entre provedores porque cada um usa um vocabulário de tokenizer próprio — ver [[tokenizacao]].

**Claim não verificado — mudança de tokenizer no Sonnet 5:** [[wiki/sources/palantir-ceo-token-tax-nvidia-scam-ia]] afirma que a Anthropic mudou o tokenizer no Sonnet 5, dificultando o rastreio do custo real por tarefa (o preço por token cai, mas a mesma tarefa passa a gerar mais tokens no tokenizer novo). Confiança baixa: a fonte não cita changelog oficial nem cruza com outra fonte da wiki; é um claim diferente do token tax multilíngue documentado acima (BPE com viés para inglês), e não deve ser confundido com ele.

## Custo do Ultra Review / Ultra Plan em Teste Pessoal

[[wiki/sources/quality-gate-ratchet-multiplos-agentes-ia]] relata um teste pessoal do autor com o Ultra Review e o Ultra Plan da Anthropic: gastou cerca de 150 (unidade monetária não especificada na fonte) só testando, com o Ultra Review consumindo ~30 por execução — e um bug fazia a ferramenta crashar depois de já ter consumido o saldo disponível, sem entregar resultado, obrigando a adicionar mais crédito para completar e ver o output. Tratado como relato de experiência individual, não como benchmark de custo oficial da Anthropic.

## Venda Enterprise no Brasil e Subsídio de Produto

Segundo [[wiki/sources/kimi-k3-china-mercado-ia-open-source]], a Anthropic já vende para Enterprise no Brasil — sinal, na leitura da fonte, de que a empresa sabe que não há vantagem competitiva sustentável apenas em vender token/API, daí o Claude Code ser frequentemente subsidiado com promoções e créditos gratuitos recorrentes. Ligado à tese de [[wiki/concepts/corrida-preco-qualidade-llm]]: concorrência de modelos open source (Kimi, DeepSeek) pressiona preço para baixo no mercado como um todo.

## Bug de Billing no Claude Max 20 (String "hermes" no Git History)

[[wiki/sources/hermes-agent-open-claw-learning-loop]] relata um segundo incidente de billing (o primeiro está na seção "Custo do Ultra Review" acima): um usuário do Claude Max 20 (US$200/mês) teve o uso extra consumido por um bug na detecção de ferramentas de terceiros da Anthropic, disparado ao encontrar a string "hermes" (de `hermes.md`, convenção real para specs de prompt de sistema em projetos de agentes) no Git history do usuário. Um representante da Anthropic (citado como "Tarik" na fonte, não confirmado externamente) admitiu publicamente o bug — "bug na detecção de ferramentas de terceiros e na forma como incluímos o status do Git no prompt do sistema" — e ofereceu reembolso aos afetados.

## Dreaming in Claude

Feature anunciada pela Anthropic dias antes da publicação de [[wiki/sources/hermes-agent-open-claw-learning-loop]]: permite revisar sessões passadas de agentes Claude, extrair padrões e curar memórias ao longo do tempo — resposta direta ao mesmo padrão de "learning loop com skill/memória persistente" que projetos open source como [[wiki/entities/hermes-agent]] e [[wiki/entities/open-claw]] já implementavam. Sem página própria na wiki ainda; candidata a stub caso surja fonte dedicada.

## Pesquisa de Interpretabilidade: J-Space e Jacobian Lens

Pesquisa publicada pela própria Anthropic identificando um espaço interno no Claude ([[wiki/concepts/j-space-interpretabilidade]]) — padrões de ativação vinculáveis a palavras que o modelo processa mas nunca verbaliza no output, lidos via uma técnica nova chamada Jacobian Lens. A própria Anthropic é cautelosa e nega que isso prove consciência ou experiência subjetiva — trata como uma "maquinaria mental" estruturalmente análoga (não equivalente) à divisão consciente/inconsciente humana. Ver [[wiki/sources/jspace-cerebro-cloud-antropic]].

## Mitos e Fable 5: Modelos de Cybersegurança Bloqueados pelo Governo dos EUA

Segundo [[wiki/sources/mitos-fable-5-bloqueio-governo-eua-cyberseguranca]], a Anthropic desenvolveu uma classe de modelos especializados em cybersegurança ofensiva/defensiva — o **Mitos** (anunciado abril de 2026) e depois **Fable 5** e **Mitos 5** — capazes de encontrar vulnerabilidades de software em escala inédita (falha de 27 anos no OpenBSD, 16 anos no FFmpeg, brechas no núcleo do Linux, 10.000+ falhas de gravidade alta/crítica via o consórcio fechado **Glasswing**, que cresceu de ~50 para ~150 organizações em 15 países entre abril e junho de 2026). A capacidade foi julgada perigosa o suficiente para que a Anthropic nunca liberasse o Mitos ao público, e para que o governo dos EUA bloqueasse formalmente o acesso ao Fable 5 e ao Mitos 5 — inclusive para funcionários não-americanos da própria Anthropic — depois que a NSA relatou sistemas confidenciais comprometidos "em questão de horas". Mesmo com salvaguardas reforçadas, um laboratório italiano conseguiu contornar o Fable 5 em 702 de 7.828 tentativas de jailbreak — nuance que qualifica a robustez real dos guardrails da empresa (ver [[wiki/sources/ai-safety-guardrails]]).

## Claude Tag: Claude Integrado ao Slack

Produto que integra o Claude ao Slack via @menção ("Claude Tag"), lançado com anúncio oficial destacando que **65% do código do time de produto da Anthropic é criado pela nova versão do Claude Tag** (número não totalmente esclarecido quanto a escopo — ver open questions em [[wiki/sources/claude-tag-slack-terceiro-paradigma-llm]]). Diferente de um bot simples de resposta a @menção (já commodity há anos), o produto introduz: (1) memória multiplayer por canal, compartilhada entre todos os membros do time, não por usuário individual — ver [[wiki/concepts/agent-memory-tres-camadas]]; (2) modo "ambient", proativo, sem exigir @menção explícita; (3) execução assíncrona de tarefas longas (horas/dias). Gerou tese de Andrej Karpathy de que seria a "terceira reformulação da interface de LLM" — ver [[wiki/concepts/paradigmas-interface-llm]] para o framework completo e o contraponto de Gergely Orosz.

## Anthropic Ultrapassa a OpenAI em Gasto no Cartão Corporativo (Abril 2026)

Segundo [[wiki/sources/claude-tag-slack-terceiro-paradigma-llm]], em abril a Anthropic passou a OpenAI pela primeira vez em % de empresas americanas usando cartão corporativo para seus serviços: Anthropic subiu para 34,4%, OpenAI caiu para 32,3% (fonte primária do dado não identificada na transcrição — provavelmente um relatório agregado de gasto corporativo tipo Ramp; tratar como não confirmado externamente). Lido pelo apresentador como evidência de que a Anthropic está ganhando fatia do mercado B2B/enterprise, historicamente dominado por Google e depois pela OpenAI.

## Ancoragem de Preço no Lançamento do Opus 5

[[wiki/sources/precificacao-ancoragem-anthropic-opus-5-lancamento]] analisa a Anthropic como "mestre em vendas": no lançamento do **Opus 5**, teria usado [[wiki/concepts/ancoragem-de-preco|ancoragem de preço]] — ancorar o Opus ao **Fable** (premium caro) para fazê-lo parecer barato, apesar de custar mais que o dobro do Sonnet. Efeito de reposicionamento da linha: o Fable vira a nova âncora premium, o **Opus vira o "novo Sonnet"** (modelo do dia a dia) e o tier barato (Haiku) estaria sendo abandonado para modelos chineses/open source a ~1/10 do preço. Preços de saída narrados (sem link oficial): Fable ~10,50 e Opus ~5,25 por milhão de tokens. Reforça o padrão já documentado de [[wiki/concepts/corrida-preco-qualidade-llm|competição de preço/qualidade]] e de subsídio de produto (ver seção "Venda Enterprise no Brasil e Subsídio de Produto" acima).

## Guardrails Percebidos como Fricção: Caso Levelsio e Downgrade Opus→Sonnet

[[wiki/sources/levelsio-china-guardrails-multi-modelo-opus-5]] relata o caso de [[wiki/entities/pieter-levels|Pieter Levels]]: ao pedir ajuda ao Claude Code num projeto hobby (simulador de Windows XP), foi "rebaixado" de modelo — Opus para Sonnet — supostamente por segurança, e perdeu duas semanas em fricção com guardrails antes de migrar para o [[wiki/entities/moonshot-ai|Kimi K3]]. A mesma fonte relata um segundo incidente (também via tweet de Levels): o Claude respondeu com um "sermão" de saúde a uma pergunta rotineira sobre exame de sangue. [[wiki/entities/lucas-montano]] conecta os dois casos ao aumento de guardrails pós-incidente de junho de 2026 (pesquisadores da Amazon fizeram o Fable 5 produzir código de exploit, levando à retirada global do modelo — ver também o histórico mais amplo de bloqueio de modelos de cybersegurança em "Mitos e Fable 5" acima) como efeito colateral esperado: mais guardrail tende a gerar mais falso positivo. **Confiança:** o mecanismo exato de "downgrade automático por risco percebido" não está confirmado publicamente pela Anthropic nesta fonte — pode ser rate-limit/fallback de disponibilidade mal-interpretado como triagem de segurança.

## Opus 5: Benchmarks de Lançamento

Segundo [[wiki/sources/levelsio-china-guardrails-multi-modelo-opus-5]], o **Opus 5** (lançado ~semana anterior à fonte) se destaca em **Agentic Terminal Coding**, **Agent Search** e **Computer Use** — à frente de todos os concorrentes citados nessas três categorias — e é recomendado para scripts locais e automação de DevOps (release/deploy, notarização de DMG) por "pensar menos" que o Fable em tarefas simples e mecânicas, a menor custo. Fica atrás do **GPT 5.6 "Sol"** ([[wiki/entities/openai]]) em coding puro. Supera o próprio Opus 4.8 (predecessor) e o Fable 5 em custo-por-tentativa no **Frontier Bench** e tem bom desempenho em **Automation Bench**, com redução de **Misaligned Behavior** (comportamento proativo além do pedido). Não avançou em **dual-use capabilities de risco** — fica atrás do Fable 5 em offensive cybersecurity (ver "Mitos e Fable 5" acima para o contexto desses benchmarks de risco). Ver tabela comparativa em [[wiki/concepts/modelo-frontier]].

## Function Calling Chegou Depois da OpenAI: Workaround via Tags XML

Segundo [[wiki/sources/harness-explicado-function-calling-hag-evals]], numa época em que a Anthropic ainda não oferecia function calling nativo (recurso inicialmente específico da OpenAI), o workaround de engenharia usado para obter o mesmo comportamento era pedir ao modelo que sinalizasse chamadas de função via tags XML no próprio texto de resposta — funcionava ~99% das vezes, cobrindo o restante com retry. Relato histórico sem data exata; ver [[wiki/concepts/tool-call]] para a cronologia geral do mecanismo.

## Guia Oficial "Getting Started with Loops"

Guia oficial publicado pela Anthropic definindo quatro níveis de autonomia para loops agênticos — turn-based, goal-based, time-based e proactive — cada um entregando progressivamente mais responsabilidade de decisão ao agente (ver [[wiki/concepts/loop-engineering]] para a lista completa). Publicado cerca de um ano depois do [[wiki/concepts/ralph-loop|Ralph Loop]] de [[wiki/entities/geoffrey-huntley]] (julho de 2025) ter demonstrado, de forma deliberadamente simples, que o próprio conceito de "loop até terminar" era viável — segundo [[wiki/sources/harness-engineering-voce-e-o-harness-nao-o-modelo]], a Anthropic institucionalizou um ano depois algo que começou como uma técnica quase de piada.

## Distinção de Memória em Três Partes (Atribuição Incerta)

[[wiki/sources/ia-2026-nao-e-so-prompt-nem-so-agente-codigo-fonte-tv]] atribui à Anthropic (transcrição foneticamente incerta, "OPA" no áudio original) uma distinção entre contexto de trabalho, memória para execuções futuras e artefatos revisados como fonte confiável — ver [[wiki/concepts/agent-memory-tres-camadas]] para o detalhamento e a nota de verificação. A mesma fonte descreve uma novidade específica do Claude Code — mensagens cruzadas entre subagentes via um recurso de "list agents" — ver [[wiki/concepts/subagentes]].

## Previsão de Dario Amodei Sobre Fim do Código Escrito Manualmente (Não Verificado)

[[wiki/sources/code-was-never-the-hard-part-reacao-lucas-montana]] cita Dario Amodei (CEO da Anthropic) tendo previsto, cerca de dois anos antes do vídeo, que em ~6 meses os programadores deixariam de escrever código manualmente — previsão que virou piada recorrente na época ("estamos a um mês de seis meses de não precisar mais escrever código"). A fonte argumenta que a previsão errou o prazo por cerca de 8-12 meses, não a tese: no momento do vídeo, relata staff engineers/tech leads/sêniores de grandes empresas não escrevendo código manualmente há meses. Hipótese não verificada da mesma fonte: labs como a Anthropic teriam acesso interno a modelos mais avançados (citada a geração "Opus 4.7/4.8") meses antes do público, o que explicaria por que a previsão pareceu exagerada no momento em que foi feita. Não há confirmação independente nem da declaração original de Amodei nem da hipótese de acesso antecipado — tratar como não verificado até fonte primária.

## Pesquisa Citada (Sem Link) Sobre Custo de Multi-Agente

[[wiki/sources/subagentes-quando-vale-a-pena-custo-velocidade-tlc-spec-driven]] cita, de memória e sem link direto, uma pesquisa da Anthropic que reportaria custo até 15× maior com sistemas multi-agente, mas resposta melhor em 90% dos casos frente a um agente único rodando por muito tempo. Confiança baixa: nem o número nem a metodologia da pesquisa foram conferidos contra a publicação original nesta ingestão; o próprio autor da fonte especula, sem testar, que a causa do custo alto seria falta de agrupamento coeso de tasks entre os subagentes — hipótese não verificada. Candidato a fonte própria se a pesquisa original for localizada.

## Playbook "AI Natives Working at the Frontier"

Segundo [[wiki/sources/guia-claude-code-para-startups-anthropic-ai-native-sdlc]], a Anthropic publicou um relatório de entrevistas com mais de uma dúzia de startups de rápido crescimento sobre como operam usando o Claude Code, consolidado em cinco regras operacionais — ver [[wiki/concepts/sdlc-nativo-de-ia]]. A mesma fonte relata uma controvérsia pública entre a Anthropic e Tobi Lütke (CEO da [[wiki/entities/shopify]]) sobre o Claude Code não ler `AGENTS.md`, só `CLAUDE.md` — ver [[wiki/concepts/agents-md-vs-claude-md]], incluindo uma **contradição registrada** com uma menção anterior na wiki (via [[wiki/sources/ninguem-mais-revisa-codigo-ia-migracao-review-galego]]) de que a Anthropic teria preferência por `AGENTS.md`. Nenhuma das fontes é primária; tratado como contradição em aberto.

## Adoção do Modelo Forward Deployed Engineer

Segundo [[wiki/sources/forward-deployed-engineers-origem-palantir-onda-brasil]], a Anthropic é citada, junto com [[wiki/entities/openai]], [[wiki/entities/cohere]] e [[wiki/entities/cognition]], como uma das empresas de IA que adotaram o modelo [[wiki/concepts/forward-deployed-engineer]] (origem histórica: [[wiki/entities/palantir]], anos 2000) para integrar suas soluções em clientes Enterprise. Citado sem link/vaga específica — confiança média.

## Mudança de Spec no MCP: Fim do Handshake (2026)

Segundo [[wiki/sources/mcp-stateless-fim-do-handshake-server-discover-lucas-montano]], a Anthropic mudou a especificação core do [[wiki/concepts/model-context-protocol|MCP]] de stateful para stateless, removendo o handshake/sessão obrigatórios em favor de um método `server discover` e de handles de estado assinados pelo servidor — mudança relatada como recente ("semana anterior" ao vídeo), sem data exata confirmada nem link direto ao changelog oficial nesta ingestão. Ver [[wiki/concepts/mcp-stateless-server-discover]].

## Documentação do Claude Code e Blog de Engenharia

A documentação do Claude Code é a fonte declarada das dicas em [[wiki/sources/claude-code-dicas-worktrees-paralelismo-rotinas-sessoes-remotas-output-estruturado]]; o blog de engenharia é indicado como leitura de repertório: [[wiki/entities/anthropic-engineering-blog]]. Também oferece rotinas na nuvem ([[wiki/concepts/rotinas-agendadas-claude-code]]) e saída estruturada via SDK ([[wiki/concepts/saida-estruturada-llm]]).

## Claude Mythos (FrontPUSH, módulo de IA)

Em [[wiki/sources/frontpush-ia-o-que-sao-as-llms]], "o modelo Mythos lá da Anthropic" aparece como "o novo modelo que saiu", exemplo de que as IAs melhoram a cada versão. [external] Claude Mythos Preview, anunciado em abril de 2026 com acesso restrito (confiança média, sem fetch).

## Claude no Imaginário Popular: Segurança e Textos Longos

O vídeo de divulgação [[wiki/sources/principais-modelos-de-ia-e-o-que-diferencia-cada-um]] resume o Claude como foco em segurança e alinhamento, respostas "mais calmas e organizadas" em textos longos e capacidade de processar documentos muito longos. A ressalva `[skill: tech-mentor-ai]`: em 2026 o contexto do Claude (200K, 1M em beta) é menor que o do Gemini (1M a 2M) e o do Llama 4 Scout (10M), e o diferencial técnico que a referência destaca é uso de ferramentas e fluxos agênticos.

## MCP como infraestrutura de compra

[[wiki/sources/clientes-de-software-estao-virando-software-max-lorian]] cita o [[wiki/concepts/model-context-protocol|MCP]], criado pela Anthropic, como parte da base para agentes escolherem e operarem serviços.

## Key Sources

- [[wiki/sources/code-was-never-the-hard-part-reacao-lucas-montana]] — previsão de Dario Amodei sobre fim do código manual em ~6 meses, e hipótese não verificada de acesso interno antecipado a modelos mais avançados
- [[wiki/sources/html-vs-markdown-para-agentes-de-ia]]
- [[wiki/sources/kimi-k3-china-mercado-ia-open-source]] — venda Enterprise no Brasil, subsídio de produto como resposta à concorrência open source — citada de passagem como tendo "divulgado algo parecido" sobre preferir HTML a Markdown na saída de agentes; a fonte não linka o material original, então tratar como não verificado
- [[wiki/sources/formacao-ia-devs-aula-03-llm]]
- [[wiki/sources/prompt-caching-kv-cache-engenharia-de-contexto-ronald-hulk]] — descrita como caso especial de prompt caching: cache mais "forçado" (breakpoint explícito) que a OpenAI, com TTL configurável; números de mínimo de tokens por modelo citados na fonte não batem com o valor único documentado na skill e ficam como não verificados
- [[wiki/sources/formacao-ia-devs-aula-04-harness]]
- [[wiki/sources/formacao-ia-devs-aula-05-hands-on]]
- [[wiki/sources/claude-code-guia-pratico-full-cycle]]
- [[wiki/sources/custo-tokens-portugues-vs-ingles]]
- [[wiki/sources/subagentes-quando-vale-a-pena-custo-velocidade-tlc-spec-driven]] — pesquisa interna citada de segunda mão sobre custo 15× maior com multi-agente vs. 90% de respostas melhores; sem link, confiança baixa
- [[wiki/sources/palantir-ceo-token-tax-nvidia-scam-ia]] — claim não verificado de mudança de tokenizer no Sonnet 5; contexto do Departamento de Guerra dos EUA na crítica do CEO da Palantir
- [[wiki/sources/tokens-llm-fundamentos-typescript]]
- [[wiki/sources/multiplos-agentes-worktrees-subagentes-claude-code]]
- [[wiki/sources/vibe-coding-jogos-um-prompt-vs-varios-estagios-produto]] — Opus 5 e Fable 5 citados nos casos virais de one-shot (snowboarder test com física de deslizamento; jogo jogável em um passe)
- [[wiki/sources/observabilidade-ponta-a-ponta-opentelemetry-ia-amsterdam]] — citada de passagem: erros `503` frequentes da API do Claude ("modelo ocupado, tente novamente") como exemplo do "novo normal" de sistemas caindo, exigindo estratégias de retry no lado do cliente
- [[wiki/sources/quality-gate-ratchet-multiplos-agentes-ia]] — custo elevado do Ultra Review/Ultra Plan em teste pessoal, incluindo bug de crash que consumiu saldo sem entregar resultado
- [[wiki/sources/hermes-agent-open-claw-learning-loop]] — bug de billing no Claude Max 20 disparado pela string "hermes" no Git history; anúncio do Dreaming in Claude
- [[wiki/sources/jspace-cerebro-cloud-antropic]] — pesquisa de interpretabilidade (J-Space, Jacobian Lens): espaço interno de ativações vinculáveis a palavras nunca verbalizadas no output
- [[wiki/sources/mitos-fable-5-bloqueio-governo-eua-cyberseguranca]] — Mitos e Fable 5, modelos de cybersegurança bloqueados pelo governo dos EUA; consórcio Glasswing; jailbreak documentado do Fable 5
- [[wiki/sources/harness-engineering-voce-e-o-harness-nao-o-modelo]] — guia oficial "Getting Started with Loops" (quatro níveis de autonomia de loop)
- [[wiki/sources/claude-tag-slack-terceiro-paradigma-llm]] — lançamento do Claude Tag (Claude integrado ao Slack); dado de gasto em cartão corporativo ultrapassando a OpenAI em abril de 2026
- [[wiki/sources/gestao-de-custo-velocidade-modelos-de-ia-fable-sol]] — Fable como modelo mais forte no Artificial Analysis, mas ~70× mais caro por tarefa que o DeepSeek V4; caso de roteamento manual/automatizado no Claude Code
- [[wiki/sources/rotacao-de-contas-free-tier-llm-router-hostinger]] — formato da API Anthropic usado como "contrato" imitado por um AI Gateway de terceiros para redirecionar o Claude Code a modelos não-Anthropic sem login real
- [[wiki/sources/ninguem-mais-revisa-codigo-ia-migracao-review-galego]] — [[wiki/entities/boris]] (criador do Claude Code) sobre docs/`CLAUDE.md`/`review.md` como o novo trabalho de engenharia; preferência da Anthropic por `AGENTS.md` mencionada de passagem
- [[wiki/sources/comandos-basicos-linux-todo-dev-precisa-conhecer-galego]] — servidor da Anthropic como destino do conteúdo lido por `cat` pela harness do Claude Code (a harness lê o arquivo localmente e envia como parte do prompt)
- [[wiki/sources/precificacao-ancoragem-anthropic-opus-5-lancamento]] — ancoragem de preço no lançamento do Opus 5 (Fable como âncora, Opus como "novo Sonnet")
- [[wiki/sources/harness-explicado-function-calling-hag-evals]] — relato histórico de que o function calling nativo chegou depois da OpenAI; workaround via tags XML usado antes disso
- [[wiki/sources/ia-2026-nao-e-so-prompt-nem-so-agente-codigo-fonte-tv]] — distinção de memória em três partes (atribuição incerta); mensagens cruzadas entre subagentes via "list agents"; linha do tempo Claude lançado em 2023, "devagarzinho"
- [[wiki/sources/tokens-o-que-sao-e-por-que-custam-caro]] — tokenizer do Claude Opus 5 (privado, não divulgado) gastou quase o dobro de tokens que o GPT-4o na mesma frase em português; preços citados de Opus/Sonnet/Haiku (output ~5x mais caro que input)
- [[wiki/sources/levelsio-china-guardrails-multi-modelo-opus-5]] — caso Levelsio (downgrade Opus→Sonnet "por segurança", sermão de saúde) como fricção de guardrail; benchmarks de lançamento do Opus 5 (forte em Agentic Terminal Coding/Agent Search/Computer Use/Automation Bench, atrás do GPT 5.6 Sol em coding puro, sem avanço em dual-use de risco)
- [[wiki/sources/mcp-stateless-fim-do-handshake-server-discover-lucas-montano]] — mudança de spec do MCP: fim do handshake obrigatório, core stateless, método `server discover`, cross-call state via handle assinado
- [[wiki/sources/guia-claude-code-para-startups-anthropic-ai-native-sdlc]] — playbook "AI natives working at the frontier" com startups; controvérsia AGENTS.md vs. CLAUDE.md com Tobi Lütke/Shopify
- [[wiki/sources/forward-deployed-engineers-origem-palantir-onda-brasil]] — citada como uma das empresas de IA que adotam o modelo Forward Deployed Engineer
- [[wiki/sources/avaliacao-de-skills-skill-creator-description-e-benchmark]] — skill-creator como skill oficial de avaliação de skills; Haiku vs. Opus no benchmark
- [[wiki/sources/claude-code-dicas-worktrees-paralelismo-rotinas-sessoes-remotas-output-estruturado]] — documentação, blog de engenharia, rotinas e saída estruturada
- [[wiki/sources/frontpush-ia-o-que-sao-as-llms]]: FrontPUSH, módulo de IA, parte 2: Mythos como novo modelo

## Key sources (adição 2026-10-08)

- [[wiki/sources/por-que-programadores-tem-os-melhores-prompts-ia-amplia-distancia-balta]] — Artigo sobre prompting dos modelos Claude resumido por Balta (artigo não identificado).

## Atualização 2026-10-14

Citada em [[wiki/sources/5-modelos-economicos-para-vender-servicos-de-ia-ronald-hulk]] (grafada "Entropic" na legenda) junto à OpenAI como exemplo do modelo operação/FDE — afirmação do autor, não verificada. Ver [[wiki/concepts/operacao-como-servico-de-ia]].

- [[wiki/sources/5-modelos-economicos-para-vender-servicos-de-ia-ronald-hulk]]

## Key sources (adição 2026-10-26)

- [[wiki/sources/anthropic-code-review-por-agentes-sete-camadas]] — pipeline interno de revisão: ~30 mil mudanças/dia em setembro, ~90% escritas e revisadas pelo Claude, sete camadas, `REVIEW.md`, classificador de risco e evals de incidentes (números do post lidos de segunda mão). Ver [[wiki/concepts/revisao-em-camadas-queijo-suico]].
- [[wiki/sources/principais-modelos-de-ia-e-o-que-diferencia-cada-um]]: Claude visto como seguro, bom em texto longo e documento grande

## Claude no ArtCraft (2026-12-09)

O [[wiki/entities/artcraft]], suíte de alternativas à Adobe e ao Office, foi feito com ajuda do Claude ([[wiki/sources/nao-clonaram-a-adobe-artcraft-software-alem-do-codigo]]). O mesmo vídeo usa o Claude como piada sobre suporte: se o usuário tem uma dúvida, "hoje ele pode perguntar pro Claude", que "muitas vezes hoje tá sendo confundido com Deus".

## Key sources (adição 2026-12-09)

- [[wiki/sources/nao-clonaram-a-adobe-artcraft-software-alem-do-codigo]] — Claude usado no ArtCraft; o Claude como canal de dúvida do usuário

## Key sources (adição 2026-12-14)

- [[wiki/sources/mcp-o-que-e-como-funciona-e-mcp-gateway]]: MCP apresentado como protocolo aberto criado pela Anthropic
- [[wiki/sources/como-uma-llm-funciona-por-dentro]]: Claude como modelo fechado; alinhamento como "personalidade" (Claude responde diferente do GPT)
- [[wiki/sources/clientes-de-software-estao-virando-software-max-lorian]]: criadora do MCP, na economia de agentes
