---
type: source
title: "Better Auth no front-end com React: login, cadastro e sessão (Diego Fernandes)"
aliases: ["better auth react rocketseat", "better auth front-end vite", "createAuthClient react", "better auth cors trustedOrigins"]
date_created: 2026-11-30
date_updated: 2026-11-30
source_file: /home/gabriel-martins/Documentos/dev-brain/raw/better-auth-no-front-end-com-react-diego-fernandes.md
source_url: ""
author: "Diego Fernandes (Rocketseat)"
date_published: ""
date_ingested: 2026-11-30
source_count: 0
tags: [better-auth, autenticacao, sessao, cookies, cors, csrf, trusted-origins, react, vite, tailwind, react-hook-form, zod, tanstack-query, bun, elysia, stateful-vs-stateless, rocketseat, frontend, backend]
skill: tech-mentor-security
status: stable
---

## TL;DR

Tutorial de [[wiki/entities/diego-fernandes|Diego Fernandes]] ([[wiki/entities/rocketseat|Rocketseat]]) que continua um vídeo anterior, ainda fora da wiki, em que ele montou o backend com [[wiki/entities/better-auth|Better Auth]] sobre Bun e Elysia. Agora ele liga um front-end React a esse backend separado.

**A tese:** o Better Auth mantém toda a autenticação dentro da sua aplicação (sem um provider como Clerk ou Auth0) e acrescenta login social, passkeys, OTP, 2FA, RBAC, organizações e pagamentos por meio de plugins.

**O front:** app Vite + React + Tailwind. Em `lib/auth.ts` fica o cliente do Better Auth, com `baseURL` apontando para o backend. Os formulários de login e cadastro usam React Hook Form e Zod v4 e chamam `signIn.email` e `signUp.email`, com `callbackURL` e `onError`.

**Os tropeços, que são a melhor parte do vídeo:**
1. O primeiro erro é de [[wiki/concepts/cors|CORS]]. `origin: '*'` não resolve.
2. Depois de liberar credentials no CORS, o backend responde 403 `invalid origin`: o front precisa estar em `trustedOrigins` no Better Auth.
3. A rota protegida `/users/:id` responde unauthorized até o `fetch` ganhar `credentials: 'include'`.

**A sessão:** o login grava um cookie de sessão do Better Auth, que o navegador manda sozinho. A autenticação é [[wiki/concepts/stateless|stateful]], com [[wiki/concepts/csrf|CSRF]] como custo, e JWT fica disponível como opção. Com SSR (Next, TanStack Start), os headers da requisição precisam ser repassados à mão.

**O fechamento:** num projeto pessoal, ele mostra o plugin de organizações, `inferAdditionalFields` e os hooks prontos (`useSession` e outros). Ele avisa que a lib "ainda tá bem volátil".

## Key Claims

**Claim:** O Better Auth é uma alternativa a providers externos (Clerk, Auth0). A autenticação "fica na sua aplicação", e ainda assim você tem login social, passkeys, OTP, 2FA, RBAC, organizações, times e convites, mais integração com Stripe e Polar para mudar o cargo de quem paga. Tudo isso vem em plugins.
**Evidence:** Abertura do vídeo. O fechamento mostra o plugin de organizações num projeto real.
**Confidence:** alta para a proposta. É o nível 2 da escada em [[wiki/concepts/identity-provider-terceirizacao-autenticacao]]: framework de auth rodando na sua infraestrutura e no seu banco.

**Claim:** No front, o cliente é criado uma vez em `lib/auth.ts`, e o parâmetro mais importante é o `baseURL` do backend. A maioria dos plugins de servidor tem uma versão de cliente em `better-auth/client/plugins` (`anonymousClient`, admin, `organizationClient`).
**Evidence:** Código no vídeo; nenhum plugin foi usado na demo.
**Confidence:** alta. `[external]` Para React, a fábrica é `createAuthClient` de `better-auth/react`. A transcrição só captou "create auth... ah, react".

**Claim:** `signIn` tem dois métodos padrão, `email` e `social`. Os outros chegam por plugin. `signIn.email` aceita `email`, `password` e `callbackURL` (para onde redirecionar depois do login), além de um objeto de callbacks como `onError(context)`, em que `context` traz `error`, `request` e `response`.
**Evidence:** Demo com `alert(context.error.message)`. As mensagens do backend ("password too short", "User already exist", "invalid email or password") aparecem sem tratamento extra.
**Confidence:** alta.

**Claim:** Para o login entre origens funcionar, o backend precisou de três ajustes:
1. Instalar `@elysiajs/cors`.
2. Permitir `credentials` e o header `Authorization`.
3. Incluir o front (`http://localhost:5173`) nas origens confiáveis do Better Auth. Sem isso, a resposta é 403 `invalid origin`.

**Evidence:** Sequência de erros gravada: CORS → network error → 403 `invalid origin` → "invalid email or password", que é o sinal de que passou.
**Confidence:** alta para a sequência. O vídeo não explica *por que* `origin: '*'` falhou, e há duas camadas diferentes aqui:
- `[external]` O navegador recusa `Access-Control-Allow-Origin: *` em requisição com credenciais. O servidor precisa devolver a origem explícita e `Access-Control-Allow-Credentials: true` ([MDN](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/CORS/Errors/CORSNotSupportingCredentials)). Ver [[wiki/concepts/cors-misconfiguration]].
- `[external]` O 403 não é CORS. É a proteção anti-CSRF do próprio Better Auth, que valida o header `Origin` das requisições que mudam estado contra `trustedOrigins`. Por padrão, só a `baseURL` do servidor é confiável. Desligar com `disableCSRFCheck` ou `disableOriginCheck` é desaconselhado ([Better Auth, Security](https://better-auth.com/docs/reference/security); [Options](https://better-auth.com/docs/reference/options)).
- Logo, a allowlist precisa aparecer em dois lugares, no CORS e no `trustedOrigins`, e deixar `origin: '*'` "por enquanto" não funciona com cookies.

**Claim:** Depois do login, o Better Auth deixa um cookie de sessão que vai "automaticamente" para o backend. A autenticação já está feita.
**Evidence:** Aba Application → Cookies, com o cookie do Better Auth.
**Confidence:** média. O cookie é gravado, mas o envio entre origens não é automático no `fetch`: exige `credentials: 'include'`, como o próprio vídeo descobre minutos depois (ver a claim seguinte). Mecanismo em [[wiki/concepts/sessoes-http-cookies]]. `[skill: tech-mentor-security]` A recomendação para cookie de sessão é `HttpOnly`, `Secure` e `SameSite=Lax`/`Strict`. O vídeo não mostra os atributos do cookie.

**Claim:** A autenticação do Better Auth é por sessão, não JWT. É stateful e traz "alguns desafios a mais", como lidar com CSRF, mas tem benefícios. A lib também suporta JWT.
**Evidence:** Afirmação do autor, que remete ao vídeo anterior.
**Confidence:** alta. O benefício não citado é a revogação imediata, contra o JWT, que não pode ser revogado antes do TTL ([[wiki/concepts/jwt]], [[wiki/concepts/stateless]]). O "desafio" de CSRF já vem tratado pela checagem de origem descrita acima ([[wiki/concepts/csrf]]).

**Claim:** Para uma requisição comum (fora do cliente do Better Auth) chegar autenticada, basta `credentials: 'include'` no `fetch`. No Axios, "é true", isto é, `withCredentials: true`.
**Evidence:** Componente `Me` com [[wiki/concepts/tanstack-query|TanStack Query]]: unauthorized sem a opção, dados do usuário com ela.
**Confidence:** alta. Ver [[wiki/concepts/fetch-api]] e [[wiki/entities/axios]].

**Claim:** No SSR (Next, TanStack Start), quem faz a requisição é o servidor, então os headers da requisição original (os cookies) precisam ser repassados, por exemplo com `headers()` de `next/headers`.
**Evidence:** Explicação verbal, sem demo ("não é bem assim exatamente").
**Confidence:** média-alta para a ideia. O código não foi mostrado. Ver [[wiki/concepts/renderizacao-ssr-vs-csr]].

**Claim:** O cliente expõe hooks prontos (`useSession`, organização ativa, membros, listagem), e você não escreve as requisições. Campos extras do servidor chegam tipados ao cliente via `inferAdditionalFields`.
**Evidence:** Projeto pessoal com `OrganizationSwitcher`. Ele diz que na época eram seis hooks e que hoje há "uma porrada" a mais.
**Confidence:** média. A existência é certa, a lista exata não foi verificada. Ver [[wiki/concepts/rbac]] e [[wiki/concepts/multi-tenancy]].

## O que o tutorial não mostra

- **Autorização:** a rota `/users/:id` devolve o usuário pelo id da URL. O vídeo não mostra se o backend confere que o id é o da sessão. Se não conferir, é IDOR/BOLA.
- **Atributos do cookie:** `HttpOnly`, `Secure` e `SameSite` não aparecem.
- **CORS em produção:** o código termina com `origin: '*'` "por enquanto".
- **Logout e expiração da sessão:** não são abordados.

## Detalhes de ferramenta (contexto)

- O projeto foi criado com `create-vite@latest` e Bun. O wizard oferece React Compiler, TanStack e rolldown-vite. O autor chama o Rolldown de "um novo compiler" que converte TypeScript em JavaScript. `[external]` O Rolldown é um bundler em Rust (sucessor do Rollup no Vite), não um compilador TS. Ver [[wiki/concepts/bundler]].
- Editor: Zed, com Claude Code integrado.
- O "create sign-in box" do site do Better Auth gera o formulário pronto, com padrão para Next.

## Entities & Concepts Touched

- [[wiki/entities/better-auth]] (novo)
- [[wiki/entities/diego-fernandes]]: autor.
- [[wiki/entities/rocketseat]]: canal.
- [[wiki/entities/react]]: cliente React do Better Auth.
- [[wiki/entities/axios]]: `withCredentials`.
- [[wiki/concepts/identity-provider-terceirizacao-autenticacao]]
- [[wiki/concepts/sessoes-http-cookies]]
- [[wiki/concepts/cors]]
- [[wiki/concepts/cors-misconfiguration]]
- [[wiki/concepts/csrf]]
- [[wiki/concepts/stateless]]
- [[wiki/concepts/jwt]]
- [[wiki/concepts/fetch-api]]
- [[wiki/concepts/tanstack-query]]
- [[wiki/concepts/renderizacao-ssr-vs-csr]]
- [[wiki/concepts/rbac]]

## Open Questions

- **Vídeo anterior:** o backend com Better Auth, Bun e Elysia, com a comparação stateful × stateless, não está na wiki.
- **Porta do backend:** a transcrição diz "localhost 333" duas vezes. É provavelmente 3333, mas ficou literal.
- **"nivo":** nome do projeto pessoal com organizações. Ficou literal.
- **"vamos jogar um tail":** pode ser `teal`. Ficou literal.
- **Como o `@elysiajs/cors` trata `origin: '*'` com credentials:** se ele devolve `*` ou reflete a origem, isso não foi verificado nesta sessão.

## Raw Quotes

> "Toda a parte de autenticação ela fica na sua aplicação. Então você não usa um provider externo."

> "É uma autenticação stateful, mas que traz benefícios também."
