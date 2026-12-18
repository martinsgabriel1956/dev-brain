---
title: "O que é serverless?"
author: "Red Hat"
source_url: "https://www.redhat.com/en/topics/cloud-native-apps/what-is-serverless"
date_published: 2024-11-20
date_modified: 2026-07-01
date_ingested: 2026-12-18
note: "Versão em PT-BR reescrita com palavras próprias e mais curta que o original (página de tópico da Red Hat, sem autor nomeado), por direitos autorais. Segue a ordem e os argumentos da página; não é tradução literal. Navegação, rodapé, CTAs e cards de 'continue lendo' ficaram de fora. A data de publicação vem dos metadados da página; a de modificação, do texto 'Updated'. Para o texto exato, consultar a source_url."
---

# O que é serverless?

## O que é serverless?

Serverless é um modelo de desenvolvimento cloud-native em que o desenvolvedor constrói e roda aplicações sem gerenciar servidores. A computação serverless é orientada a eventos, escala sozinha e costuma ser cobrada por uso. Já a arquitetura serverless é um jeito de projetar em que o app só é iniciado quando é preciso.

Segundo a página, o código é empacotado em contêineres para a implantação. Depois de implantado, o app responde à demanda e aumenta ou reduz a escala automaticamente. As ofertas das nuvens públicas são medidas sob demanda, num modelo de execução por evento: enquanto a função está parada, não custa nada.

"Serverless" não quer dizer que não há servidor. Quer dizer que o servidor some do horizonte de quem desenvolve. O provedor cuida do trabalho rotineiro de provisionar, manter e escalar a infraestrutura, roda as máquinas físicas e aloca os recursos em nome do usuário, que só manda o código para produção.

## Computação serverless × arquitetura serverless

Os dois termos costumam ser usados como sinônimos, mas são coisas diferentes: computação serverless é o modelo de desenvolvimento; arquitetura serverless é a abordagem de design da aplicação.

### Computação serverless

A diferença para outros modelos de nuvem é que o provedor cuida tanto da infraestrutura quanto da escala do app. Em vez de provisionar e manter servidores, a aplicação roda em recursos gerenciados automaticamente, em contêineres que sobem sob demanda quando são chamados.

No modelo IaaS tradicional, o usuário compra capacidade antecipadamente e paga por servidores sempre ligados. Aumentar a capacidade nos picos e reduzi-la depois é responsabilidade dele, e a infraestrutura fica ativa mesmo quando o app não está sendo usado.

A página divide a computação serverless em categorias:

- **Function-as-a-Service (FaaS):** funções disparadas por evento em contêineres de vida curta. Sem instância para gerenciar; só executa quando acionada.
- **Backend-as-a-Service (BaaS):** serviços de backend totalmente gerenciados para autenticação, banco de dados, mensageria e armazenamento. Comum em apps mobile e web.
- **Bancos de dados serverless:** escalam sozinhos e dispensam gestão de infraestrutura.
- **Contêineres serverless:** rodam sem provisionamento manual e escalam dinamicamente.
- **Edge computing serverless:** executa o código perto do usuário, com latência menor.

### Arquitetura serverless

Quando um evento dispara o código, o provedor aloca os recursos; quando a execução termina, a cobrança para. Tarefas como gerenciar sistema operacional e sistema de arquivos, aplicar patches de segurança, balancear carga e planejar capacidade passam para o provedor. Dá para fazer um app inteiramente serverless ou misturar componentes serverless com microsserviços tradicionais.

A combinação de arquitetura serverless com microsserviços recebe o nome de microsserviços serverless: o serverless deixa o desenvolvedor só escrever código, e os microsserviços quebram o app em partes menores e gerenciáveis. Segundo a página, isso pode acelerar desenvolvimento e implantação.

## Vantagens e desvantagens

**Vantagens:**

- **Menos gestão de servidor:** sem provisionar, manter ou escalar, sobra tempo para o app.
- **Custo:** paga-se só o tempo real de execução, o que reduz o custo de recurso ocioso.
- **Desenvolvimento e implantação mais rápidos:** menos infraestrutura para cuidar e deploy com pouca configuração.
- **Escala automática:** funções e serviços sobem e descem conforme a demanda.
- **Segurança embutida:** o provedor aplica atualizações e patches, o que reduz o risco de servidor mal configurado.

**Desvantagens:**

- **Arquitetura complexa:** fluxos orientados a eventos ficam complicados quando várias funções interagem de forma assíncrona.
- **Restrições de uso:** o provedor pode limitar como seus componentes são usados, o que tira flexibilidade.
- **Vendor lock-in:** serviços muito integrados ao ecossistema de um provedor dificultam a migração.

### Casos de uso

Os mais comuns, segundo a página: APIs de backend e apps web, automação de processos de negócio, sites serverless e integração entre vários sistemas.

A arquitetura serverless serve melhor a apps assíncronos e stateless que podem ser iniciados na hora, e a casos com picos de demanda raros e imprevisíveis. Exemplos dados: processar em lote arquivos de imagem que chegam de vez em quando, mas às vezes em grande quantidade de uma só vez; ou observar mudanças num banco de dados e aplicar uma série de funções a elas, como checar padrões de qualidade ou traduzir automaticamente.

Também cita fluxos de dados de entrada, chatbots, tarefas agendadas e lógica de negócio.

## O que é FaaS e qual o papel do provedor

FaaS é um modelo serverless comum, centrado em funções disparadas por evento: o desenvolvedor escreve lógica de servidor própria, implantada em contêineres totalmente gerenciados pelo provedor. Esses contêineres são:

- **Stateless**, o que simplifica a integração de dados.
- **Efêmeros**, rodam por pouquíssimo tempo.
- **Disparados por evento**, executam automaticamente quando necessário.
- **Totalmente gerenciados**, paga-se só pelo que se usa.

Com FaaS, o desenvolvedor tem mais controle e pode chamar as funções por APIs, que o provedor gerencia por meio de um API gateway.

Os grandes provedores têm suas ofertas de FaaS, entre elas AWS Lambda, Azure Functions, Google Cloud e IBM Cloud Functions. Há empresas que usam plataformas open source, como o Red Hat OpenShift Serverless (baseado em Knative), para rodar o próprio ambiente de FaaS.

O contraponto é o BaaS, que dá acesso a serviços de terceiros, como autenticação, criptografia e banco de dados, normalmente por API. Simplifica o backend, mas dá menos controle sobre a lógica própria da aplicação.

## O que é Knative?

O Kubernetes é uma plataforma popular para gerenciar apps em contêiner, mas não suporta workloads serverless nativamente. O Knative é um projeto open source que acrescenta os componentes necessários para implantar, rodar e gerenciar apps serverless no Kubernetes, em plataformas como o Red Hat OpenShift. O código é empacotado como imagem de contêiner, e o sistema liga e desliga instâncias conforme a demanda.

A página lista três componentes principais:

- **Build:** converte código-fonte em contêineres.
- **Serving:** implanta e escala contêineres automaticamente conforme a demanda de requisições.
- **Eventing:** gerencia eventos de várias origens (apps, serviços de nuvem, sistemas SaaS, streams do Apache Kafka) para disparar funções.

Diferente das soluções serverless tradicionais, o Knative aceita vários tipos de workload, de apps monolíticos a microsserviços e funções pequenas, e roda em qualquer plataforma com Kubernetes, inclusive on-premise.

Benefícios citados:

- **Microsserviços e workloads serverless:** funções stateless disparadas por evento dentro do Kubernetes, e também microsserviços de longa duração que escalam dinamicamente sem gestão manual de instâncias.
- **Custo e uso de recursos:** ao contrário de microsserviços tradicionais, em que os pods podem ficar sempre ligados, o Knative suporta scale-to-zero: sem requisições, libera os recursos.
- **APIs padronizadas e flexibilidade:** segue os padrões nativos do Kubernetes e funciona entre provedores de nuvem.

## Por que escolher a Red Hat?

A página apresenta o Red Hat OpenShift Serverless como plataforma serverless corporativa, com portabilidade e consistência entre ambientes híbridos e multicloud. Para desenvolvedores, permite criar aplicações cloud-native centradas no código-fonte por meio de custom resource definitions (CRDs) e controladores do Kubernetes. Para operações, promete instalação simples no OpenShift, testes com outros produtos Red Hat e suporte.

Também integra os apps a outros serviços do OpenShift Container Platform, como o OpenShift Service Mesh e o monitoramento do cluster. Assim, o desenvolvedor usaria uma só plataforma para microsserviços, legado e apps serverless, todos empacotados como contêineres Linux que rodam em qualquer lugar.
