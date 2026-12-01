---
type: concept
title: "Domínio (nome + TLD)"
aliases: ["domínio", "domain", "TLD", "top level domain", "nome de domínio"]
date_created: 2026-08-12
date_updated: 2026-12-01
source_count: 5
tags: [rede, dominio, dns, tld, web]
skill: tech-mentor-networking
status: stub
---

# Domínio (nome + TLD)

**Nome legível pelos humanos para o endereço de um servidor na internet.** Existe para não precisarmos decorar um [[wiki/concepts/endereco-ip|endereço IP]] (ex.: `192.178.255.212`); digitamos `fernandakipper.com`. É, na prática, o que o [[wiki/concepts/dns|DNS]] **traduz** de volta para IP.

## Anatomia: nome personalizado + TLD

```
fernandakipper . com
└─ nome        └─ TLD (Top Level Domain / extensão)
   personalizado
```

O ponto separa as duas partes. Consequência importante: **mesmo nome + TLD diferente = domínio diferente**, podendo ter donos diferentes.

- `fernandakipper.com` ≠ `fernandakipper.com.br` — domínios distintos.
- Ao registrar, `fernandakipper.com` pode estar indisponível ("already taken") enquanto `.net`, `.info`, `.xyz` estão livres.
- TLDs mais populares: `.com` e `.com.br`; `.org` é muito usado por órgãos governamentais/regulamentados.

Domínios são comprados em **registradores** (ex.: [[wiki/entities/godaddy]], [[wiki/entities/hostinger]]), onde também se configuram os **name servers** que decidem para qual DNS o domínio aponta.

## FrontPUSH, hospedagem aula 01

Em [[wiki/sources/frontpush-introducao-hospedagem-de-websites-url-localhost-porta]], "contrata o domínio, vincula" faz parte do método tradicional; o autor tem FrontPUSH, CreatorPUSH e portfólio "tudo no mesmo servidor, só que com três domínios diferentes" (provável virtual host; a aula só anuncia).

## FrontPUSH, hospedagem aula 02

Em [[wiki/sources/frontpush-ip-e-dns-ipv4-ipv6-ip-publico-privado-registro-br]], [[wiki/entities/registro-br]] é "o órgão para [...] registrar o domínio no Brasil"; frontpush.com.br "já está registrado no meu nome". Vale só para `.br`; `.com` e outros vão por registradores como a [[wiki/entities/godaddy]].

## FrontPUSH, hospedagem aula 04

Em [[wiki/sources/frontpush-hostgator-parte-1-plano-turbo-name-servers-registro-br]]: o autor prefere "sempre pagar o meu domínio na Registro.br" (R$ 40/ano na tela), com titularidade por CPF ou CNPJ, e aponta os servidores DNS para o host. Domínio grátis do host: conferir titular e preço de renovação ([[wiki/concepts/name-server]]).

## No JavaScript Ninja, semana 18, vídeo 03 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-regex-repetidores]], a regex de URL trata o domínio como `\w+` separados por pontos, com sufixo de "até três caracteres" (".com", ".org") e um `.br` opcional. `[external]` `\w` não tem hífen nem acento, e há TLDs longos (`.museum`); formato válido não diz se o domínio existe (isso é DNS).

## Key sources
- [[wiki/sources/enderecos-ip-dns-dominios-https-aws-fernanda-kipper]] — domínio como tradução de IP; composição nome + TLD; TLD diferente = domínio diferente
- [[wiki/sources/frontpush-introducao-hospedagem-de-websites-url-localhost-porta]]: FrontPUSH, hospedagem aula 01: três domínios no mesmo servidor
- [[wiki/sources/frontpush-ip-e-dns-ipv4-ipv6-ip-publico-privado-registro-br]]: FrontPUSH, hospedagem aula 02: Registro.br para domínios .br
- [[wiki/sources/frontpush-hostgator-parte-1-plano-turbo-name-servers-registro-br]]: FrontPUSH, hospedagem aula 04: registrar direto e delegar ao host
- [[wiki/sources/javascript-ninja-regex-repetidores]]: JavaScript Ninja, semana 18, vídeo 03: domínio por regex
