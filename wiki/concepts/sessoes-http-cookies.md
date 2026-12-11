---
type: concept
title: "Sessões HTTP e Cookies"
aliases: ["sessão HTTP", "session ID", "cookie de sessão", "sessão stateful"]
date_created: 2026-07-27
date_updated: 2026-12-11
source_count: 15
tags: [sessao, cookie, autenticacao, stateless, http, seguranca]
skill: tech-mentor-security
status: draft
---

# Sessões HTTP e Cookies

Solução clássica para o problema de HTTP ser um protocolo **sem estado**: cada requisição é independente, o servidor não guarda contexto entre elas. Sem algum mecanismo, o servidor não sabe se a próxima requisição vem do mesmo usuário que acabou de fazer login.

O session ID/cookie de sessão é o exemplo mais comum de **[[wiki/concepts/token-opaco|token opaco]]**: uma string sem significado embutido, resolvida no servidor a cada requisição — daí a revogação instantânea (basta apagar a entrada) e o custo de exigir armazenamento central.

## Como funciona

```
1. Login: servidor verifica credenciais
2. Servidor cria uma entrada no banco (a sessão) — ID único + dados do usuário/permissões
3. Servidor envia o ID de volta ao cliente, guardado em um cookie
4. Toda requisição seguinte: browser envia o cookie automaticamente
5. Servidor pega o ID, consulta o banco/cache de sessões, descobre quem é o usuário
```

## O limite: dependência central

Em arquitetura com múltiplos servidores, todos precisam acessar o **mesmo** armazenamento de sessões (tipicamente Redis). Isso funciona, mas cria uma dependência central: se esse armazenamento cai, a autenticação de todo o sistema cai junto. É o motivo pelo qual arquiteturas distribuídas migram para tokens stateless como [[wiki/concepts/jwt]], que carregam a própria informação de identidade sem consulta central.

## Segurança do cookie

- **`HttpOnly`**: inacessível via JavaScript — protege contra roubo de sessão por XSS.
- **`Secure`**: só trafega em HTTPS.
- **`SameSite`**: mitiga CSRF (`Strict` bloqueia todo cross-site; `Lax` permite navegação top-level). Tem bypasses: ver [[wiki/concepts/samesite-cookie]].
- **Regenerar o ID após login**: previne [[wiki/concepts/session-fixation|session fixation]] (atacante força uma sessão conhecida antes do usuário autenticar).

## O Envio Automático Como Superfície de Ataque

O passo 4 acima é o que mantém a sessão autenticada e também o que torna [[wiki/concepts/csrf]] possível: o navegador anexa o cookie mesmo quando a requisição foi disparada por outro site ([[wiki/sources/csrf-cross-site-request-forgery]]). O problema não é o cookie em si, e sim a credencial anexada sozinha: autenticação HTTP Basic e por certificado têm o mesmo risco ([[wiki/sources/csrf-portswigger-web-security-academy]]).

## Invalidar Sessões Antigas ao Trocar a Senha

Trocar a senha não revoga automaticamente sessões já ativas. Se um atacante já tinha roubado uma sessão antes da troca, ela continua válida normalmente — a senha nova não afeta um session ID já emitido. Por isso, toda troca de senha precisa invalidar explicitamente **todas** as sessões existentes do usuário, forçando um novo login em qualquer dispositivo.

## Onde Armazenar a Sessão no Servidor

| Onde | Vantagem | Limite |
|---|---|---|
| Memória do processo | Mais rápido | Perdida se o servidor reiniciar; não funciona com múltiplas instâncias |
| Banco de dados | Persistente | Cada requisição vira uma consulta extra |
| Redis | Rápido e compartilhado entre servidores | Dependência central adicional (ver seção abaixo) |

Redis é o padrão de produção justamente por resolver o caso de múltiplos servidores atrás de um load balancer: sem um armazenamento compartilhado, a sessão só existe no servidor que a criou, e a próxima requisição — que pode cair em outro servidor do pool — não reconhece o usuário.

## Teste de CSRF em Autopentest

[[wiki/sources/testes-de-seguranca-pentest-com-claude-code-pulsar-saas]] enquadra o teste de CSRF como a pergunta "meu navegador pode me sacanear?": verificar que não é possível disparar uma ação autenticada no sistema a partir de um link ou botão malicioso hospedado fora do domínio da aplicação. É a contrapartida prática do atributo `SameSite` já documentado acima — o teste confirma que a defesa (`SameSite=Strict`/`Lax`, ou token CSRF explícito) realmente bloqueia a falsificação, em vez de assumir que está configurada corretamente.

## Relação com outros conceitos

- [[wiki/concepts/jwt]] — alternativa stateless que elimina a dependência central de armazenamento de sessão
- [[wiki/concepts/criptografia]] — cookie de sessão em si não é criptografado, apenas um identificador opaco; a segurança vem de HttpOnly/Secure/SameSite, não de criptografia do valor

## Relação com outros conceitos (cont.)

- [[wiki/concepts/session-fixation]] — ataque específico contra a regeneração de session ID
- [[wiki/concepts/step-up-authentication]] — uma sessão válida não deve ser suficiente para ações sensíveis, mesmo sem session fixation

## Cookies rígidos + WebSocket sem cookie

[[wiki/sources/omxterm-terminal-web-pty-websocket-ssh-deploy-docker-traefik-otavio-miranda]] demonstra três cookies de sessão (`device-token`, `session-id`, `session-token`) com `HttpOnly`, `Secure` e `SameSite=Strict`, que somem ao fechar o navegador; o WebSocket, por ser stateful, autentica por [[wiki/concepts/ticket-de-uso-unico-websocket|ticket de uso único]] em vez de cookie, evitando [[wiki/concepts/cross-site-websocket-hijacking]] e [[wiki/concepts/csrf]].

## Envio Entre Origens Não É Automático

Em [[wiki/sources/better-auth-no-front-end-com-react-diego-fernandes]], o cookie do [[wiki/entities/better-auth|Better Auth]] é descrito como enviado "automaticamente". Numa SPA em outra origem, porém, o `fetch` só manda o cookie com `credentials: 'include'`, e o servidor precisa responder com a origem explícita e `Access-Control-Allow-Credentials: true`. No SSR, quem repassa os cookies é o servidor.

## Cookie Só É Problema Quando É a Única Prova

A MDN põe "usa apenas cookies para validar que a requisição veio de um usuário autenticado" entre as três condições do [[wiki/concepts/csrf]], e sugere separar papéis: cookie `Lax` para mostrar páginas ao usuário logado, cookie `Strict` para requisições que alteram estado ([[wiki/sources/csrf-mdn-web-docs]], [[wiki/concepts/samesite-cookie]]).

## Key Sources

- [[wiki/sources/omxterm-terminal-web-pty-websocket-ssh-deploy-docker-traefik-otavio-miranda]] — cookies HttpOnly/Secure/SameSite=Strict + WebSocket via ticket
- [[wiki/sources/historia-autenticacao-senha-mfa-oauth-jwt]]
- [[wiki/sources/testes-de-seguranca-pentest-com-claude-code-pulsar-saas]]
- [[wiki/sources/autenticacao-moderna-senha-sessao-jwt-oauth-mfa-passkeys]] — invalidação ao trocar senha; comparação memória vs. banco vs. Redis para armazenamento de sessão
- [[wiki/sources/refresh-token-pattern-access-token-de-curta-duracao]] — cookie `HttpOnly` recomendado especificamente para o refresh token, comparado com `localStorage` e armazenamento em memória/estado da aplicação
- [[wiki/sources/xss-cross-site-scripting-luiz-viana]] — `document.cookie` citado como alvo direto de exfiltração num payload de XSS bem-sucedido, reforçando por que `HttpOnly` é a defesa específica contra esse vetor
- [[wiki/sources/xss-attack-dicionario-programador-codigo-fonte-tv]] — estudo de caso do "roubo de cookie de autenticação" via script hospedado em domínio externo (reflected XSS); marca `HttpOnly` como item de checklist de mitigação, sem detalhar o mecanismo
- [[wiki/sources/anatomia-de-um-token-1-opaco-vs-autocontido-bernardo-lobato]] — session token formalizado como o caso clássico de token opaco, dentro da distinção arquitetural opaco vs. autocontido
- [[wiki/sources/historia-do-captcha-do-teste-de-turing-ao-turnstile]] — idade do cookie como sinal do [[wiki/concepts/recaptcha]]: cookie maduro (>9 dias) garantia passar; geração massiva de cookies por um IP
- [[wiki/sources/requisicao-http-anatomia-metodos-headers-body-status-code-middleware]] — `Cookie` como header de sessão entre os metadados da requisição (ver [[wiki/concepts/http-headers]])
- [[wiki/sources/csrf-cross-site-request-forgery]] — o envio automático de cookies como peça central do CSRF
- [[wiki/sources/better-auth-no-front-end-com-react-diego-fernandes]]: cookie do Better Auth; `credentials: 'include'` em SPA de outra origem
- [[wiki/sources/nextjs-16-cache-components-use-cache-diego-fernandes]]: `'use cache: private'` para ler cookies em escopo cacheado; `cookieStore.set` numa Server Action re-renderiza o dependente
- [[wiki/sources/csrf-portswigger-web-security-academy]]: sessão só por cookie como uma das três condições do CSRF; Basic e certificado também
- [[wiki/sources/csrf-mdn-web-docs]]: cookie como única prova de autenticação; `Lax`/`Strict` por papel
