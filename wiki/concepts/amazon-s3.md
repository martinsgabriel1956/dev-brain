---
type: concept
title: "Amazon S3"
aliases: ["S3", "Simple Storage Service"]
date_created: 2026-08-04
date_updated: 2026-12-09
source_count: 8
tags: ["aws", "s3", "storage", "cdn", "infra", "cloud"]
skill: tech-mentor-infra
status: stub
---

# Amazon S3 (Simple Storage Service)

Serviço de object storage da AWS — um "bucket" para armazenar dados de forma durável e altamente escalável. Casos de uso típicos: documentos, backups (inclusive de banco de dados), dados arquivados (archive), hospedagem de sites estáticos (um `index.html`, opcionalmente combinado com [[wiki/concepts/aws-cloudfront]] para CDN) e assets estáticos (imagens, logos).

## Prós

- Custo de armazenamento relativamente baixo para a maioria das utilizações.
- Escalabilidade praticamente sem limite prático de volume de dados.

## Contras

- **Não é banco de dados.** Existe latência que o torna inadequado para acesso transacional de baixa latência.
- **Custo por acesso** pode tornar o S3 caro para dados acessados com muita frequência — um backup de banco de dados acessado constantemente pode sair mais caro no S3 do que manter um banco de dados de verdade rodando.
- Não tem compute nativo nem file system nativo — não é possível "rodar um servidor" dentro de um bucket.

## Relação com outros conceitos

- [[wiki/concepts/aws-cloudfront]] — CDN comumente usada junto ao S3 para servir sites estáticos com baixa latência
- [[wiki/concepts/cache]] — trade-off custo/latência parecido com o de qualquer camada de armazenamento intermediária

## Storage Classes, Lifecycle e Event Notifications

Objetos podem ter até 5 TB (50 TB desde dez/2025 — ver "Limites de Upload" abaixo), durabilidade de 11 noves. Três storage classes principais: **Standard** (acesso frequente), **Standard-IA** (raramente acessado, mas precisa estar disponível rápido), **Glacier** (arquivo de longo prazo, recuperação em minutos a horas). **Lifecycle policies** movem objetos entre classes automaticamente (ex: 30 dias → IA, 90 dias → Glacier) sem intervenção manual — mitiga o contra de "custo por acesso" já registrado acima ao migrar dados frios automaticamente. **Versioning** protege contra deleção acidental; **Block Public Access** bloqueia acesso público mesmo com configuração errada. **S3 Event Notifications** disparam Lambda (upload) ou mandam mensagem para [[wiki/concepts/aws-sqs|SQS]] (deleção) — cola comum de arquiteturas event-driven. Ver [[wiki/sources/15-servicos-essenciais-aws-para-dominar-qualquer-arquitetura]].

## Caso: Bucket para Imagens Servidas via CDN

No Instagram simplificado, a imagem sai do disco local do back end para um bucket S3 com URL pública servida por CDN ([[wiki/concepts/cdn]]).

Em [[wiki/sources/nlw-1-diego-fernandes-dia-5-upload-validacao-github-deploy-ecoleta]], citado como hospedagem do front-end React "conforme a sua aplicação for crescendo".

## SPA Estática Para um Encurtador

Em [[wiki/sources/encurtador-de-url-do-brainstorm-ao-mvp-augusto-galego]], o front-end do encurtador seria um `index.html` no S3 (ou no Cloudflare Pages), sem framework, distribuído por CDN.

## Key Sources

- [[wiki/sources/toolkit-aws-servicos-essenciais-para-aplicacoes-escalaveis]]
- [[wiki/sources/15-servicos-essenciais-aws-para-dominar-qualquer-arquitetura]] — storage classes, lifecycle policies, versioning, Block Public Access e Event Notifications como gatilho de arquiteturas event-driven
- [[wiki/sources/enderecos-ip-dns-dominios-https-aws-fernanda-kipper]] — bucket S3 público hospedando site estático; o **endpoint de site estático é HTTP puro** (sem SSL → navegador marca "not secure"), motivando a camada [[wiki/concepts/aws-cloudfront|CloudFront]] + [[wiki/concepts/certificado-ssl-acm|ACM]] para obter HTTPS
- [[wiki/sources/como-estudar-system-design-building-blocks-instagram-simplificado]] — Instagram simplificado: bucket S3 + URL pública + CDN para imagens de perfil

## Limites de Upload (atualização 2026-10-30)

PUT único: até 5 GB; AWS recomenda [[wiki/concepts/multipart-upload]] a partir de 100 MB. Tamanho máximo de objeto passou de 5 TB para **50 TB** em dez/2025 [external: [anúncio AWS](https://aws.amazon.com/about-aws/whats-new/2025/12/amazon-s3-maximum-object-size-50-tb/)] — a menção a "5 TB" acima é anterior a isso. Acesso por clientes via [[wiki/concepts/presigned-url]]; categoria geral: [[wiki/concepts/object-storage]]. Ver [[wiki/sources/upload-download-arquivos-gigantes-presigned-url-multipart-tier-s]].

## Key sources (adição 2026-10-30)

- [[wiki/sources/upload-download-arquivos-gigantes-presigned-url-multipart-tier-s]] — presigned URL (PUT/GET), multipart até 50 TB, durabilidade, integração com SQS/CloudFront
- [[wiki/sources/nlw-1-diego-fernandes-dia-5-upload-validacao-github-deploy-ecoleta]]: hospedagem de front estático
- [[wiki/sources/encurtador-de-url-do-brainstorm-ao-mvp-augusto-galego]]: index.html no S3 como front-end mínimo

## Precisão: Durabilidade Não É de Cinco Noves (2026-12-09)

[[wiki/sources/criar-conteudo-tecnico-linkedin-carreira-a-prova-de-crises-renato-augusto]] mostra um post sobre "como a Amazon S3 alcança 99.999% de durabilidade" guardando metadados e arquivo separadamente. O número correto é 11 noves (99,999999999%), como esta página já registra. Cinco noves é ordem de grandeza de disponibilidade, não de durabilidade.

## Key sources (adição 2026-12-09)

- [[wiki/sources/criar-conteudo-tecnico-linkedin-carreira-a-prova-de-crises-renato-augusto]] — post citado com durabilidade errada (cinco noves em vez de 11)
