---
type: entity
title: "AWS"
aliases: ["amazon web services"]
date_created: 2026-09-15
date_updated: 2026-12-12
source_count: 10
tags: [empresa, cloud, forward-deployed-engineer, solutions-architect]
skill: tech-mentor-leadership
status: stub
---

# AWS

Provedor de nuvem citado como um dos primeiros a adotar o modelo Forward Deployed Engineer fora do contexto original da [[wiki/entities/palantir]], sob o nome de **Solutions Architect** — ver [[wiki/concepts/arquiteto-de-solucoes]]. Quando bancos, empresas de energia e varejo começaram a migrar para a nuvem, a AWS percebeu que vender o serviço de computação/banco de dados sozinho não bastava para viabilizar a migração de clientes Enterprise com dados e aplicações legadas — passou a alocar especialistas próprios dentro do dia a dia desses clientes.

## Caso Relatado: Itaú

Segundo [[wiki/sources/forward-deployed-engineers-origem-palantir-onda-brasil]], relato pessoal do autor da fonte: ao trabalhar no [[wiki/entities/itau]], viu funcionários da AWS atuando diretamente no dia a dia do banco, próximos dos desafios e features sendo construídas, guiando o uso correto dos recursos AWS para migração. O incentivo é duplo: ajuda o cliente a migrar com segurança e aumenta a conta que ele paga à AWS à medida que adota mais serviços.

**Confidence:** Média — relato pessoal e específico do autor da fonte, não verificado externamente nesta ingestão.

## Contraponto: hyperscaler

Citada como exemplo do modelo em que se compra **capacidade, não hardware**; a fonte diz que a virtualização não nasceu com ela ([[wiki/concepts/virtualizacao]]).

**Atualização 2026-10-26:** Provider AWS do Terraform: [[wiki/concepts/terraform-provider]], [[wiki/concepts/ec2]].

Em [[wiki/sources/nlw-1-diego-fernandes-dia-5-upload-validacao-github-deploy-ecoleta]], AWS, GCP e Azure são o destino quando a aplicação cresce, "com uma pessoa [...] de SRE". O S3 aparece para hospedar o front-end estático.

## Frequência em vagas de fintech

Em [[wiki/sources/mapear-requisitos-de-multiplas-vagas-galego]], AWS aparece nas vagas do [[wiki/entities/nubank]] e do [[wiki/entities/itau]], com prioridade alta: "AWS, acho que sempre precisa saber" ([[wiki/concepts/mapeamento-de-requisitos-de-vagas]]).

## Key Sources

- [[wiki/sources/mainframe-as-a-service-casas-bahia-sulamerica-kyndryl]] — hyperscaler como referência do modelo de consumo
- [[wiki/sources/cloud-security]] — Cloud Security: IAM com least privilege, Permission Boundaries para delegação segura, SCPs para guardrails em toda a org AWS. CSPM (Prowler, Security Hub) audita misconfigurations continuamente....
- [[wiki/sources/dynamodb]] — DynamoDB: NoSQL serverless AWS com escala ilimitada. Single-Table Design: todos os tipos de entidade em uma tabela, acesso por PK+SK patterns. GSI (Global Secondary Index) permite queries por outras...
- [[wiki/sources/sqs-sns]] — SQS é uma fila gerenciada AWS (zero operação). Standard: alta throughput, ordenação best-effort. FIFO: ordering garantido por MessageGroupId, deduplicação nativa (5 min window), limitado a 3k msg/s...
- [[wiki/sources/forward-deployed-engineers-origem-palantir-onda-brasil]] — relato de engenheiros AWS atuando dentro do Itaú, modelo Solutions Architect como precursor do FDE em cloud
- [[wiki/sources/introducao-ao-terraform-iac-devops]] — Introdução ao Terraform: provider oficial AWS e EC2

## Key sources (adição 2026-10-30)

- [[wiki/sources/upload-download-arquivos-gigantes-presigned-url-multipart-tier-s]] — S3 (presigned URL, multipart até 50 TB), SQS para evento de conclusão, CloudFront com egress S3→CF gratuito
- [[wiki/sources/nlw-1-diego-fernandes-dia-5-upload-validacao-github-deploy-ecoleta]]: escala e S3 para front estático
- [[wiki/sources/mapear-requisitos-de-multiplas-vagas-galego]] — AWS como requisito de vagas de dev em fintech

## Tema de conteúdo (2026-12-12)

[[wiki/sources/aula-bonus-como-criar-conteudo-pode-te-ajudar-guilherme-pc-galego]]: AWS aparece como exemplo de tema que obriga quem cria conteúdo a estudar mais.

- [[wiki/sources/aula-bonus-como-criar-conteudo-pode-te-ajudar-guilherme-pc-galego]]
