---
type: concept
title: "XSS (Cross-Site Scripting)"
aliases: ["xss", "cross-site scripting", "injeção javascript", "script injection"]
date_created: 2026-06-10
date_updated: 2026-12-11
source_count: 18
tags: [security, xss, owasp, appsec, input-sanitization, attack-surface, dvwa, csp]
skill: tech-mentor-security
status: draft
---

# XSS (Cross-Site Scripting)

Vulnerabilidade que permite injetar código JavaScript malicioso em páginas servidas a outros usuários. O atacante aproveita que a aplicação renderiza input sem sanitizar, executando scripts no contexto do browser da vítima.

## Tipos

| Tipo | Mecanismo |
|---|---|
| **Reflected** | Payload na URL/request; executado na resposta imediata |
| **Stored** | Payload armazenado no banco; executado para todos que visitam a página |
| **DOM-based** | Manipulação do DOM via JavaScript sem passar pelo servidor |

## O Que um Atacante Consegue

- Roubar cookies de sessão (`document.cookie`)
- Fazer requisições autenticadas em nome da vítima (CSRF via XSS). [external] Segundo o [cheat sheet da OWASP](https://cheatsheetseries.owasp.org/cheatsheets/Cross-Site_Request_Forgery_Prevention_Cheat_Sheet.html), XSS derruba todas as mitigações de [[wiki/concepts/csrf]], incluindo o [[wiki/concepts/csrf-token]]
- Redirecionar para sites de phishing

O caminho inverso também vale: a entrega de um CSRF é "essencialmente a mesma" do XSS refletido, por link ou HTML num site popular ([[wiki/sources/csrf-portswigger-web-security-academy]]).

- Keylogging, captura de formulários

## Como Prevenir

- **Output encoding:** escapar `<`, `>`, `"`, `'`, `&` antes de renderizar no HTML
- **Content Security Policy (CSP):** restringir quais scripts podem executar
- **Frameworks modernos:** React, Vue, Angular escapam por padrão — evitar `dangerouslySetInnerHTML` ou `v-html` com dados externos
- **Sanitização de input:** validar e limpar na fronteira do sistema

## Blocklist de Tag é Frágil — Demonstração Prática em [[wiki/concepts/dvwa]]

Um filtro que remove só a substring `<script>` não neutraliza XSS: qualquer tag com atributo de evento (`<img src=x onerror=alert(1)>`, `<body onload=alert(1)>`, `onmouseover`) executa JavaScript sem nunca usar a palavra "script". Em [[wiki/sources/xss-cross-site-scripting-luiz-viana]], esse padrão se repete nos níveis "medium" e "high" do DVWA (Damn Vulnerable Web Application) — reflected, stored e DOM-based — mesmo com o filtro de servidor ativo, porque ele foi escrito como blocklist de uma tag específica, não como allowlist/output encoding. Só no nível "impossible" a sanitização de fato funciona, porque o navegador passa a receber texto encodado em vez de HTML interpretável.

## Restrição Client-Side Não é Defesa

O DVWA nível "medium"/"high" do Stored XSS ilustra um caso concreto do princípio de [[wiki/concepts/confiar-no-frontend]]: o campo de nome tem `maxlength="10"` no HTML, mas isso é só uma restrição de UI — removendo o atributo via DevTools, um payload maior é digitado normalmente e segue para validação real (do lado do servidor). O `maxlength` nunca foi a defesa; era apenas conveniência de formulário.

## DOM-Based XSS Não Passa Pelo Servidor — Nem Logs, Nem WAF Veem

No DOM-based XSS, o JavaScript client-side lê dados (ex.: `location.hash`, um parâmetro de URL) e escreve isso direto no DOM sem nenhum salto pelo servidor. Isso tem uma implicação defensiva relevante: um [[wiki/concepts/waf]] inspeciona tráfego HTTP entre cliente e servidor — se o payload nunca é enviado ao servidor (por exemplo, indo depois de uma hashtag `#` na URL, que por definição do protocolo nunca é transmitida na requisição), o WAF não tem nada para inspecionar. A defesa nesse caso tem que estar no próprio código client-side (usar `textContent` em vez de `innerHTML`, nunca montar HTML a partir de `location.hash` sem sanitizar).

## Relação com SQL Injection

XSS e [[sql-injection]] são instâncias do mesmo padrão: input não sanitizado injetado em um contexto interpretável (SQL no caso do SQLi, HTML/JS no caso do XSS). A mitigação também segue o mesmo princípio: separar dados de código, nunca confiar em input externo. [[wiki/sources/sql-injection-sqlmap-luiz-viana]], do mesmo autor de [[wiki/sources/xss-cross-site-scripting-luiz-viana]], aplica exatamente esse paralelo: mesmo formato de curso (mecanismo manual → automação com ferramenta), trocando XSS/DVWA por [[wiki/concepts/sql-injection]]/[[wiki/concepts/sqlmap]].

## Roubo de Token Via XSS: Motivo Prático Para Cookie `HttpOnly`

Se um token de autenticação (sessão ou [[wiki/concepts/jwt|JWT]]) está guardado em `localStorage`, um script injetado via XSS lê `localStorage` diretamente e exfiltra o token para um servidor externo. Um cookie `HttpOnly` neutraliza esse vetor específico — o script injetado não consegue ler o valor do cookie, mesmo com execução JS completa na página.

## O Mesmo Mecanismo, Sem Intenção Maliciosa: Site Inteiro no Fragment

[[wiki/sources/hospedando-site-completo-em-url-fragment-brotli-webassembly]] parte da mesma observação central do DOM XSS descrita acima — que o [[wiki/concepts/fragment-identifier-url]] nunca é enviado ao servidor e é lido só pelo navegador da vítima — e a leva a um uso não-malicioso: em vez de injetar um payload curto malicioso, guardar ali um site inteiro (minificado, comprimido em [[wiki/concepts/brotli]], decodificado no cliente via [[wiki/concepts/webassembly]]). É a mesma superfície técnica (dados fora do alcance de qualquer filtro server-side), usada como mecanismo de hospedagem em vez de vetor de ataque — reforça que a defesa contra DOM XSS tem que estar necessariamente no código client-side, já que nem [[wiki/concepts/waf]] nem log de servidor têm visibilidade sobre esse canal.

## Reflected XSS Como Engenharia Social: o Caso da Loja do Bob

[[wiki/sources/xss-attack-dicionario-programador-codigo-fonte-tv]] ilustra o reflected XSS com um estudo de caso narrativo: um site de e-commerce reflete o termo de busca sem sanitização na página de "nenhum resultado encontrado". A atacante confirma a execução com um payload simples, hospeda um script de roubo de cookie em domínio próprio, ofusca o código, encurta o link apontando para a busca vulnerável e o distribui em comunidades temáticas para induzir cliques — sequestrando as sessões de quem clica. O ponto central: reflected XSS não fica armazenado em lugar nenhum do servidor, então **precisa de um vetor humano** para chegar até a vítima; isso o diferencia estruturalmente do stored XSS, que dispensa esse passo porque o próprio site entrega o payload a quem visualiza o conteúdo afetado (exemplo clássico: um tópico de fórum com `<script>` embutido no corpo, executado automaticamente para todo visitante).

## Estatística de Mercado (Não Verificada)

A mesma fonte cita que, de todos os ataques documentados em 2019, cerca de 74% estariam de alguma forma relacionados a XSS, e que mais de 60% dos sites existentes permaneceriam vulneráveis a algum ataque desse tipo — sem citar a fonte primária do dado. Direcionalmente consistente com XSS aparecer historicamente no OWASP Top 10, mas registrado aqui como claim de confiança baixa/média, não triangulado.

## Relação com Outros Conceitos

- [[attack-surface]] — qualquer ponto que renderiza input do usuário é superfície de ataque para XSS
- [[sql-injection]] — mesma classe de vulnerabilidade (code injection), contexto diferente
- [[sast]] — SAST detecta padrões de XSS estaticamente no código
- [[wiki/concepts/sessoes-http-cookies]] / [[wiki/concepts/jwt]] — flag `HttpOnly` como defesa direta contra roubo de token via XSS
- [[wiki/concepts/cors-misconfiguration]] — falha correlata: ambas exploram confiança excessiva em origem/input não validado
- [[wiki/concepts/dvwa]] — laboratório usado para demonstrar bypass de blocklist e restrição client-side na prática
- [[wiki/concepts/confiar-no-frontend]] — `maxlength` de formulário é o mesmo anti-padrão de validação só no cliente
- [[wiki/concepts/waf]] — não detecta DOM XSS quando o payload nunca passa pelo servidor
- [[wiki/concepts/bug-bounty]] — XSS é uma das falhas mais comuns reportadas em programas de bug bounty
- [[wiki/concepts/fragment-identifier-url]] — canal que nunca chega ao servidor; base tanto do DOM XSS quanto da técnica de hospedagem sem servidor

## Relação com HttpOnly

[[wiki/sources/omxterm-terminal-web-pty-websocket-ssh-deploy-docker-traefik-otavio-miranda]] lista XSS junto a CSRF e cookies como base "básica" da segurança web; o `HttpOnly` dos cookies de sessão impede que um XSS os leia via JavaScript ([[wiki/concepts/sessoes-http-cookies]], [[wiki/concepts/csrf]]).

Em [[wiki/sources/nlw-1-diego-fernandes-dia-5-upload-validacao-github-deploy-ecoleta]], o upload sem `fileFilter`, servido pelo `express.static` no mesmo domínio da API, permite subir um HTML/SVG com script e gerar XSS armazenado.

## URL refletida no 404 (JStack, aula 05)

Em [[wiki/sources/jstack-criando-a-primeira-rota-da-api]], o 404 responde `text/html` com `` `Cannot ${request.method} ${request.url}` ``, devolvendo na página um texto controlado pelo cliente sem escapar. O navegador codifica `<` e `>` no path pela barra de endereço, mas não dá para contar com isso; o Express escapa esse texto. Responder `text/plain` ou escapar o HTML resolve.

Em [[wiki/sources/frontpush-dom-parte-2-criar-elementos-createelement-appendchild]], o elemento é criado com `createElement` e o texto com `createTextNode`, a forma segura de inserir conteúdo de fora. Com `innerHTML`, o mesmo texto viraria HTML executável ([[wiki/concepts/criacao-de-elementos-dom]]).

## No JavaScript Ninja, semana 26 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-dom-metodos-parte-2]], texto entra por `document.createTextNode`, que não interpreta HTML; é a forma segura, como `textContent` ([[wiki/concepts/criacao-de-elementos-dom]]).

## No JavaScript Ninja, semana 31 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-innerhtml-problemas-de-seguranca]], o `value` de um `textarea` vai direto para o [[wiki/concepts/innerhtml|innerHTML]] e `<img src="x" onerror="...">` executa código (um `alert`, depois `document.body.innerHTML = ''`); o `<script>` inserido não roda, mas o atributo de evento sim. O caso armazenado (script salvo no banco) aparece na fala; a regra é tratar no front e no back-end. Em [[wiki/sources/javascript-ninja-insertadjacenthtml]], o [[wiki/concepts/insertadjacenthtml|insertAdjacentHTML]] tem "exatamente os mesmos problemas". Verificado no Chrome 156, que também tem `Element.setHTML` (Sanitizer API).

## Key Sources

- [[wiki/sources/omxterm-terminal-web-pty-websocket-ssh-deploy-docker-traefik-otavio-miranda]] — XSS na lista de estudo; HttpOnly como mitigação
- [[wiki/sources/browser-security]] — Browser Security: Same-Origin Policy é a base (scheme+host+port). CORS habilita cross-origin controlado. CSP com nonces previne XSS mesmo após injeção. COEP + COOP habilitam `SharedArrayBuffer` e...
- [[wiki/sources/cinco-praticas-seguranca-pragmatic-programmer]] — mencionado como exemplo de vulnerabilidade detectada por SAST (SonarQube)
- [[wiki/sources/testes-de-seguranca-pentest-com-claude-code-pulsar-saas]] — teste manual de injeção de script como parte de checklist de autopentest assistido por IA
- [[wiki/sources/autenticacao-moderna-senha-sessao-jwt-oauth-mfa-passkeys]] — roubo de token via localStorage vs. proteção de cookie HttpOnly; CSP como camada de defesa
- [[wiki/sources/codigo-gerado-por-ia-mais-falhas-seguranca-degradacao-iterativa]] — citado, junto de [[sql-injection]], como padrão inseguro comum em projetos públicos usados como dado de treinamento de LLMs de código
- [[wiki/sources/refresh-token-pattern-access-token-de-curta-duracao]] — motivo central de excluir `localStorage` como opção de armazenamento do refresh token
- [[wiki/sources/xss-cross-site-scripting-luiz-viana]] — demonstração prática no DVWA: bypass de blocklist de tag, restrição client-side (`maxlength`) contornável, e limite do WAF contra DOM XSS
- [[wiki/sources/hospedando-site-completo-em-url-fragment-brotli-webassembly]] — extensão criativa (não-maliciosa) do mesmo mecanismo de DOM XSS: usa o fragment identifier como canal de dados invisível ao servidor para hospedar um site inteiro sem servidor
- [[wiki/sources/xss-attack-dicionario-programador-codigo-fonte-tv]] — introdução didática com estudo de caso narrativo (loja do Bob): reflected XSS como ataque que exige engenharia social vs. stored XSS entregue automaticamente pelo próprio site; estatísticas de mercado não verificadas (74%/60%)
- [[wiki/sources/sql-injection-sqlmap-luiz-viana]] — citado como par estrutural (mesmo autor, mesmo formato pedagógico) aplicado a SQL Injection em vez de XSS
- [[wiki/sources/nlw-1-diego-fernandes-dia-5-upload-validacao-github-deploy-ecoleta]]: XSS armazenado via upload sem filtro
- [[wiki/sources/jstack-criando-a-primeira-rota-da-api]]: 404 em text/html refletindo request.url
- [[wiki/sources/frontpush-dom-parte-2-criar-elementos-createelement-appendchild]]: FrontPUSH, JavaScript aula 09: createTextNode em vez de innerHTML
- [[wiki/sources/javascript-ninja-dom-metodos-parte-2]]: JavaScript Ninja, semana 26, vídeo 05: createTextNode como texto literal
- [[wiki/sources/javascript-ninja-innerhtml-problemas-de-seguranca]]: JavaScript Ninja, semana 31, vídeo 02: img onerror via innerHTML; script não executa; tratar no back-end
- [[wiki/sources/javascript-ninja-insertadjacenthtml]]: JavaScript Ninja, semana 31, vídeo 03: insertAdjacentHTML com os mesmos riscos
- [[wiki/sources/csrf-portswigger-web-security-academy]]: entrega de CSRF igual à do XSS refletido
