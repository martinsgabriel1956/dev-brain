---
type: concept
title: "Debugging"
aliases: ["depuração", "encontrar bugs"]
date_created: 2026-07-09
date_updated: 2026-12-15
source_count: 24
tags: [debugging, resolucao-de-problemas, pensamento-estruturado]
skill: tech-mentor-leadership
status: stub
---

## Definição

Processo de investigar um comportamento incorreto de um sistema até encontrar e corrigir sua [[causa-raiz]]. Na prática do dia a dia, debugging é a aplicação direta do método de [[pensamento-estruturado]] a um problema técnico concreto: entender o problema antes de mexer no código, decompor via [[arvore-de-decomposicao]], testar hipóteses ([[hipotese-e-validacao]]) em vez de assumir, e só então intervir no ponto exato do gargalo.

## Relação com outros conceitos

- [[pensamento-estruturado]] — o método geral do qual debugging é uma aplicação
- [[arvore-de-decomposicao]] — como quebrar um bug vago ("sistema lento") em perguntas específicas
- [[causa-raiz]] — o alvo final da investigação
- [[hipotese-e-validacao]] — validar suposições com dados antes de agir
- [[pensamento-regressivo]] — mapear o fluxo de trás para frente a partir do estado esperado

## Setup prático: debugger conectado desde o primeiro commit

Em vez de depurar via `console.log` + reiniciar servidor manualmente, [[wiki/concepts/setup-live-reload-debug-testes]] descreve como conectar o debugger do editor (`--inspect` do Node.js + `launch.json` do VS Code) direto ao ciclo de live reload e testes automatizados — permitindo breakpoints e inspeção de variáveis (inclusive via um "Debug Console" tipo REPL) sem sair do editor a cada hipótese testada.

## Quando Parar de Depurar Sozinho

[[wiki/sources/como-fazer-perguntas-certas-ciclo-de-2-horas]] propõe um limite prático: depois de ~2 h ([[wiki/concepts/ciclo-de-2-horas]]) sem sucesso, levar o que se investigou a alguém com uma [[wiki/concepts/pergunta-bem-formulada]] — o "erro exato + o que já tentei" é justamente o produto do processo de depuração.

## Na NLW #1, dia 3 (Mayk Brito)

Em [[wiki/sources/nlw-1-dia-3-itens-de-coleta-modal-pagina-de-resultados-ecoleta]], [[wiki/entities/mayk-brito|Mayk Brito]] corrige bugs ao vivo:
- **Cidades acumuladas** ("um erro de lógica").
- **`querySelectorAll` no lugar de `querySelector`**, achado pela mensagem do console de que `addEventListener` não é uma função.
- **Um `href` vazio** que recarregava a página.

Usa `console.log` em cada passo do algoritmo: "Console log tira todas as dúvidas da gente". Lembra que "a gente sempre tem bugs em nossas aplicações é normal".

## Na NLW #1, dia 5 (Mayk Brito)

Em [[wiki/sources/nlw-1-dia-5-banco-de-dados-sqlite-cadastro-pesquisa-ecoleta]], [[wiki/entities/mayk-brito|Mayk Brito]] rastreia o dado com `console.log` nas duas pontas: no navegador, com "Preserve log" para não perder no reload, e no terminal, para o servidor. Também simula um erro de propósito (`INSERT INT`) para testar o `res.send("Erro no cadastro")`, e usa a aba Network para ver as requisições.

## Na NLW #2, dia 5 (Mayk Brito)

Em [[wiki/sources/nlw-2-dia-5-banco-de-dados-sqlite-proffy]], Mayk lê os erros em voz alta: `near "Fernandes": syntax error` (faltavam aspas), uma vírgula sobrando, `no such column`, `filter is not defined`, "Cannot POST /save-classes" (rota com nome diferente) e um espaço solto na query. "Identificar, entender, resolver." O SQL "não fala exatamente onde tá o erro".

Em [[wiki/sources/frontpush-estruturas-condicionais-booleanos-comparadores-javascript]], [[wiki/entities/nasser|Násser]] faz do `console.log` um hábito: "o programador sempre tem que estar plotando no console para ver qual é a direção que o código está tomando" quando há "bifurcações". O depurador do DevTools faz o mesmo sem editar o código.

## Logs que ficam no código, desligados (Node.js)

Em [[wiki/sources/alternativa-ao-console-log-nodejs-pacote-debug-erick-wendel]], em vez de espalhar e apagar `console.log`, cada módulo ganha um namespace no [[wiki/entities/debug-npm|debug]] (`api:main`, `api:math`). Para investigar, liga-se só o módulo suspeito com `DEBUG=api:math`. Também serve para ver por dentro de bibliotecas como o [[wiki/entities/express]].

## Key Sources

- [[wiki/sources/pensamento-estruturado-resolucao-de-problemas]]
- [[wiki/sources/3-pilares-testes-automatizados-produtividade]] — setup de debugger integrado a live reload e testes via Node.js `--inspect` + VS Code `launch.json`
- [[wiki/sources/como-fazer-perguntas-certas-ciclo-de-2-horas]] — limite de tempo e como transformar a investigação em pergunta
- [[wiki/sources/requisicao-http-anatomia-metodos-headers-body-status-code-middleware]] — aplicação a APIs: conferir as peças da requisição no DevTools em vez de tentar de novo (ver [[wiki/concepts/debug-de-requisicao-http]])
- [[wiki/sources/nlw-1-dia-3-itens-de-coleta-modal-pagina-de-resultados-ecoleta]]: três bugs ao vivo; console.log como sonda
- [[wiki/sources/nlw-1-dia-5-banco-de-dados-sqlite-cadastro-pesquisa-ecoleta]]: console.log nas duas pontas; erro simulado; Network
- [[wiki/sources/nlw-2-dia-5-banco-de-dados-sqlite-proffy]]: NLW #2, dia 5: lendo erros de SQL e de rota
- [[wiki/sources/alternativa-ao-console-log-nodejs-pacote-debug-erick-wendel]]: namespaces do `debug` para investigar um módulo por vez

## No JavaScript Ninja, semana 7, vídeo 01 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-operador-modulo]], [[wiki/entities/fernando-daciuk|Fernando Daciuk]] erra ao vivo (o loop mostra ímpares em vez de pares) e mantém o erro na gravação: "é isso que vai acontecer no seu dia a dia [...] você vai errar e você vai precisar analisar e entender aquilo que está sendo feito". O diagnóstico é ler o código e a saída, sem ferramenta: o incremento vinha antes do teste.

## No JavaScript Ninja, semana 8, vídeo 01 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-a-importancia-de-nomear-funcoes]], [[wiki/entities/fernando-daciuk|Fernando Daciuk]] justifica nomear funções pelo debug: "o debug, normalmente, ou do Node, ou do navegador, ele vai utilizar o nome da função". `[external]` É o nome que aparece em cada linha do stack trace e na pilha de chamadas do debugger; um callback anônimo sai só como `arquivo:linha:coluna` (verificado no Node 22). Desde o ES2015, a anônima atribuída a variável já herda o nome, então o ganho hoje está em callbacks, IIFEs e handlers.

## No JavaScript Ninja, semana 23 (Fernando Daciuk)

A semana inteira é sobre debug no navegador ([[wiki/sources/javascript-ninja-debug-parte-1]] a [[wiki/sources/javascript-ninja-debug-parte-4]]). Debugar é "pegar o teu código e entender o que está acontecendo [...] em cada linha", e "serve para [...] qualquer linguagem de programação". Duas ferramentas: o [[wiki/concepts/breakpoint-de-depuracao]], que pausa e mostra Call Stack e escopo, e a [[wiki/concepts/console-api]], que mostra valores sem pausar. Conclusão do instrutor: "o que você vai precisar mesmo é dos breakpoints". O exemplo é ver o que o `reduce` faz "por conta própria" a cada volta.

## Código minificado (JavaScript Ninja, aula bônus)

Em [[wiki/sources/javascript-ninja-uglifyjs-parte-2]], o erro aponta para a linha 1 de um arquivo de uma linha só; o pretty print ajuda pouco porque os nomes foram trocados. Em [[wiki/sources/javascript-ninja-sourcemaps-e-uso-correto-do-ternario]], o [[wiki/concepts/source-map]] devolve o fonte original ao DevTools. Em [[wiki/sources/javascript-ninja-diferencas-entre-console-log-e-return]], `console.log` é ferramenta de debug, não de retorno.

## Key sources (adição 2026-10-14)

- [[wiki/sources/como-sair-do-ciclo-de-bugs-e-retrabalho-andre-casciotti]] — debug diagnostica mas **não prova** a correção; evidenciar o erro antes e repetir o mesmo teste depois ([[wiki/concepts/evidenciar-o-problema]], [[wiki/concepts/provar-que-corrigiu]])
- [[wiki/sources/frontpush-estruturas-condicionais-booleanos-comparadores-javascript]]: FrontPUSH, JavaScript aula 03: console.log em cada bifurcação
- [[wiki/sources/javascript-ninja-operador-modulo]]: JavaScript Ninja, semana 7, vídeo 01: erro mantido ao vivo; analisar a saída para achar o incremento fora de ordem
- [[wiki/sources/javascript-ninja-a-importancia-de-nomear-funcoes]]: JavaScript Ninja, semana 8, vídeo 01: nomear funções para o stack trace
- [[wiki/sources/javascript-ninja-debug-parte-1]]: JavaScript Ninja, semana 23, vídeo 01: console, Network, breakpoints, Call Stack e Scope
- [[wiki/sources/javascript-ninja-debug-parte-2]]: JavaScript Ninja, semana 23, vídeo 02: reduce acompanhado volta a volta
- [[wiki/sources/javascript-ninja-debug-parte-3]]: JavaScript Ninja, semana 23, vídeo 03: step into/out, API de console, debugger
- [[wiki/sources/javascript-ninja-debug-parte-4]]: JavaScript Ninja, semana 23, vídeo 04: console.time e console.table
- [[wiki/sources/javascript-ninja-uglifyjs-parte-2]]: JavaScript Ninja, aula bônus, vídeo 03: debugar código minificado
- [[wiki/sources/javascript-ninja-sourcemaps-e-uso-correto-do-ternario]]: JavaScript Ninja, aula bônus, vídeo 04: source map
- [[wiki/sources/javascript-ninja-diferencas-entre-console-log-e-return]]: JavaScript Ninja, aula bônus, vídeo 05: console.log só para debugar

## No React: The Complete Guide, módulo 06 (Maximilian Schwarzmüller)

Módulo inteiro sobre debugging em React: ler a mensagem de erro do topo e ir à linha ([[wiki/sources/react-the-complete-guide-modulo-06-02-entendendo-mensagens-de-erro]]), achar [[wiki/concepts/erro-logico|erros lógicos]] com [[wiki/concepts/breakpoint-de-depuracao|breakpoints]] e [[wiki/concepts/source-map|source maps]] ([[wiki/sources/react-the-complete-guide-modulo-06-03-encontrando-erros-logicos]]), inspecionar e editar props e state com o [[wiki/entities/react-developer-tools]] ([[wiki/sources/react-the-complete-guide-modulo-06-04-trabalhando-com-o-react-developer-tools]]) e conter falhas de runtime com [[wiki/concepts/error-boundary]] ([[wiki/sources/react-the-complete-guide-modulo-06-05-usando-error-boundaries]]). "Não fique com medo, não entre em pânico": a mensagem diz o quê e onde, a correção é sua.

### Key sources (adição 2026-12-04, módulo 06)

- [[wiki/sources/react-the-complete-guide-modulo-06-01-introducao]]
- [[wiki/sources/react-the-complete-guide-modulo-06-02-entendendo-mensagens-de-erro]]
- [[wiki/sources/react-the-complete-guide-modulo-06-03-encontrando-erros-logicos]]
- [[wiki/sources/react-the-complete-guide-modulo-06-04-trabalhando-com-o-react-developer-tools]]

## Depuração como função da IDE (Curso Java COMPLETO)

Nelio Alves lista "depuração e testes" entre as funcionalidades de uma [[wiki/concepts/ide]], ao lado de edição, build e templates ([[wiki/sources/curso-java-completo-cap-02-04-ide-ambiente-integrado-de-desenvolvimento]]).

## Key sources (adição 2026-12-07)

- [[wiki/sources/curso-java-completo-cap-02-04-ide-ambiente-integrado-de-desenvolvimento]]
