---
type: source
title: "Cross-site request forgery (CSRF) — PortSwigger Web Security Academy"
aliases: ["csrf portswigger", "web security academy csrf", "portswigger csrf"]
date_created: 2026-12-11
date_updated: 2026-12-11
source_file: /home/gabriel-martins/Documentos/dev-brain/raw/csrf-portswigger-web-security-academy.md
source_url: "https://portswigger.net/web-security/csrf"
author: "PortSwigger (Web Security Academy)"
date_published: ""
date_ingested: 2026-12-11
source_count: 0
tags: [csrf, csrf-token, samesite, referer, cookies, burp-suite, account-takeover, appsec, portswigger, browser-security]
skill: tech-mentor-security
status: stable
---

# Cross-site request forgery (CSRF) — PortSwigger Web Security Academy

## TL;DR

Página de abertura do tópico de [[wiki/concepts/csrf|CSRF]] na Web Security Academy da [[wiki/entities/portswigger|PortSwigger]], sem autor nem data. Define o ataque como induzir o usuário a uma ação que ele não pretendia, contornando "parcialmente" a [[wiki/concepts/same-origin-policy|same-origin policy]]. Fixa três condições (ação relevante, sessão só por cookie, nenhum parâmetro imprevisível), mostra o exploit com formulário autoenviado e a variante GET com `<img>`, ensina a gerar o PoC no [[wiki/entities/burp-suite|Burp Suite]] e lista três defesas: [[wiki/concepts/csrf-token|token CSRF]], [[wiki/concepts/samesite-cookie|`SameSite`]] e [[wiki/concepts/validacao-por-referer|validação por `Referer`]]. É a fonte primária que a wiki já citava como `[external]` em quatro páginas. Os bypasses e a prevenção ficam em subpáginas não ingeridas.

## Key Claims

**Claim:** CSRF permite ao atacante induzir usuários a realizar ações que não pretendiam, contornando parcialmente a same-origin policy.
**Evidence:** definição de abertura da página.
**Confidence:** alta. A palavra "parcialmente" importa: a política bloqueia a leitura da resposta, não a escrita. Ver a nota sobre o enquadramento em Open Questions.

**Claim:** O impacto vai de trocar e-mail, senha ou fazer transferência até o controle total da conta. Se a vítima tiver papel privilegiado, o atacante pode controlar todos os dados e funções da aplicação.
**Evidence:** seção de impacto. No exemplo, trocar o e-mail permite disparar a redefinição de senha e tomar a conta.
**Confidence:** alta. É o caminho de [[wiki/concepts/account-takeover]] por CSRF.

**Claim:** O ataque exige três condições: uma ação relevante, tratamento de sessão baseado só em cookie e nenhum parâmetro de requisição imprevisível.
**Evidence:** lista explícita. Contraexemplo: trocar a senha não é vulnerável se a função exige a senha atual.
**Confidence:** alta. Cada defesa da wiki ataca uma das condições: o [[wiki/concepts/csrf-token]] cria o parâmetro imprevisível, o [[wiki/concepts/samesite-cookie]] corta o cookie automático (inferência da wiki).

**Claim:** CSRF também surge com outras credenciais que a aplicação ou o navegador anexam sozinhos, como autenticação HTTP Basic e por certificado.
**Evidence:** nota após o exemplo.
**Confidence:** alta. Generaliza [[wiki/concepts/sessoes-http-cookies]]: o problema é a credencial ambiente, não o cookie em si. Inferência da wiki: um token enviado à mão no header `Authorization` não cai nessa categoria.

**Claim:** A entrega é essencialmente a mesma do XSS refletido: HTML malicioso num site do atacante, link por e-mail ou rede social, ou o ataque posto num site popular, como num comentário.
**Evidence:** seção de entrega, com link para a página *XSS vs CSRF*.
**Confidence:** alta. Confirma a ligação entre os dois ataques que [[wiki/sources/xss-attack-dicionario-programador-codigo-fonte-tv]] deixou como questão aberta.

**Claim:** Se a ação aceita GET, o exploit cabe numa única URL do domínio vulnerável, sem site externo: `<img src="https://vulnerable-website.com/email/change?email=...">`.
**Evidence:** exemplo autocontido da página.
**Confidence:** alta. Reforça a regra de não alterar estado com GET ([[wiki/concepts/metodos-http]]).

**Claim:** O jeito mais fácil de montar o exploit é o *CSRF PoC generator* do Burp Suite Professional, que gera o HTML da requisição sem os cookies, que o navegador da vítima adiciona.
**Evidence:** passo a passo de cinco itens (Engagement tools / Generate CSRF PoC).
**Confidence:** alta, com viés de fornecedor: a PortSwigger vende o Burp. A geração é conveniência; o HTML é o mesmo do exemplo manual.

**Claim:** Hoje, explorar CSRF costuma exigir contornar defesas do site, do navegador ou de ambos. As mais comuns são token CSRF, cookies `SameSite` e validação por `Referer`, esta geralmente menos eficaz que o token.
**Evidence:** seção de defesas, com links para três páginas de bypass e uma de prevenção.
**Confidence:** alta. `[skill: tech-mentor-security]` `appsec-authn-authz.md` trata `SameSite=Lax` como mitigação "para a maioria dos casos" e o token como alternativa, sem mencionar `Referer`. O [cheat sheet da OWASP](https://cheatsheetseries.owasp.org/cheatsheets/Cross-Site_Request_Forgery_Prevention_Cheat_Sheet.html) `[external]` põe `SameSite` e verificação de origem em defesa em profundidade.

**Claim:** Desde 2021 o Chrome aplica `SameSite=Lax` por padrão; como é o padrão proposto, a PortSwigger espera que outros navegadores adotem.
**Evidence:** item de `SameSite` na lista de defesas.
**Confidence:** média. O fato do Chrome é consistente com o que a wiki já registra; a adoção pelos demais segue sem data na página e não foi conferida nesta ingestão.

## Entities

[[wiki/entities/portswigger]], [[wiki/entities/burp-suite]].

## Concepts

[[wiki/concepts/csrf]], [[wiki/concepts/csrf-token]], [[wiki/concepts/samesite-cookie]], [[wiki/concepts/validacao-por-referer]], [[wiki/concepts/same-origin-policy]], [[wiki/concepts/sessoes-http-cookies]], [[wiki/concepts/account-takeover]], [[wiki/concepts/metodos-http]], [[wiki/concepts/http-headers]], [[wiki/concepts/xss]], [[wiki/concepts/pentest]].

## Open Questions

- **"Contorna parcialmente" × "não quebra":** [[wiki/sources/csrf-cross-site-request-forgery]] insiste que o CSRF "não quebra a política de same origin em nenhum momento". Não é contradição de fato: as duas fontes concordam que a escrita passa e a leitura não. Muda o enquadramento: para a PortSwigger, impedir interferência entre sites é o objetivo da política, e o CSRF fura esse objetivo.
- **Subpáginas não ingeridas:** *XSS vs CSRF*, os três bypasses (token, `SameSite`, `Referer`) e *How to prevent CSRF vulnerabilities*. A wiki já cita o bypass de `SameSite` como `[external]`; os outros são candidatos a ingestão.
- **APIs JSON e preflight:** a página só trata de formulário e `<img>`. Continua aberta a questão herdada de [[wiki/sources/csrf-cross-site-request-forgery]].
- **Fetch Metadata** (`Sec-Fetch-Site`) não aparece entre as defesas comuns, embora a skill (`security/browser-security.md`) e a OWASP o tratem como opção. Pode estar na página de prevenção.
  - **Coberto em outra fonte (2026-12-11):** [[wiki/sources/csrf-mdn-web-docs]] põe `Sec-Fetch-Site` entre as três defesas principais e não cita `Referer` ([[wiki/concepts/fetch-metadata]]).
- **Data:** sem data de publicação nem de atualização no HTML. A frase sobre o Chrome "desde 2021" situa o texto depois disso.

## Quotes

> "Para que um ataque CSRF seja possível, três condições-chave precisam estar presentes."

> "Os mecanismos de entrega de ataques de cross-site request forgery são essencialmente os mesmos do XSS refletido."

## Key sources (páginas que citam esta fonte)

- [[wiki/concepts/csrf]]
- [[wiki/concepts/csrf-token]]
- [[wiki/concepts/samesite-cookie]]
- [[wiki/concepts/validacao-por-referer]]
- [[wiki/concepts/same-origin-policy]]
- [[wiki/concepts/sessoes-http-cookies]]
- [[wiki/concepts/account-takeover]]
- [[wiki/concepts/metodos-http]]
- [[wiki/concepts/http-headers]]
- [[wiki/concepts/xss]]
- [[wiki/concepts/pentest]]
- [[wiki/entities/portswigger]]
- [[wiki/entities/burp-suite]]
