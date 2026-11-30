---
type: entity
title: "Better Auth"
aliases: ["better-auth", "Better Auth"]
date_created: 2026-11-30
date_updated: 2026-11-30
source_count: 2
tags: [autenticacao, typescript, biblioteca, sessao, plugins, open-source]
skill: tech-mentor-security
status: stub
---

# Better Auth

Framework de autenticação em TypeScript que roda dentro da sua aplicação e grava no seu próprio banco. É o nível 2 da escada em [[wiki/concepts/identity-provider-terceirizacao-autenticacao]]: você não implementa hash de senha nem sessão à mão, mas também não entrega a identidade para um provider externo como Clerk ou Auth0.

- **Modelo:** sessão em cookie ([[wiki/concepts/sessoes-http-cookies]]), portanto stateful, com JWT opcional ([[wiki/concepts/jwt]], [[wiki/concepts/stateless]]).
- **Plugins:** login social, passkeys, OTP/2FA, anônimo, admin, organizações e times ([[wiki/concepts/rbac]], [[wiki/concepts/multi-tenancy]]) e pagamentos (Stripe, Polar). Cada plugin de servidor tem um par em `better-auth/client/plugins`.
- **Cliente:** `createAuthClient` com `baseURL` do backend. Traz métodos (`signIn.email`, `signIn.social`, `signUp.email`) e hooks (`useSession` e outros) prontos.
- **Proteção de origem:** valida o header `Origin` das requisições que mudam estado contra `trustedOrigins`. Um front em outra origem recebe 403 `invalid origin` até ser listado. Isso é independente do [[wiki/concepts/cors]] ([[wiki/concepts/csrf]]). `[external]` [docs: Security](https://better-auth.com/docs/reference/security).
- **Maturidade:** "ainda tá bem volátil", segundo [[wiki/entities/diego-fernandes]] (2026). A API de hooks cresceu muito desde as primeiras versões.

## Key Sources

- [[wiki/sources/armazenamento-seguro-de-senhas-hash-salt-pepper-galego]]: citado como framework de auth na escada de terceirização ("Better Off" no áudio).
- [[wiki/sources/better-auth-no-front-end-com-react-diego-fernandes]]: cliente React, login e cadastro, CORS + `trustedOrigins`, `credentials: 'include'`, plugin de organizações.
