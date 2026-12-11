---
title: "O que faz um API gateway?"
author: "Red Hat"
source_url: "https://www.redhat.com/en/topics/api/what-does-an-api-gateway-do"
date_published: 2019-01-08
date_ingested: 2026-12-10
note: "Tradução para PT-BR do artigo original (página de tópico da Red Hat, sem autor nomeado). Texto buscado via curl direto no HTML para preservar o conteúdo exato; navegação, rodapé e cards de CTA removidos. Para o texto exato em inglês, consultar a source_url."
---

# O que faz um API gateway?

## Visão geral

Um API gateway é uma ferramenta de gerenciamento de APIs que fica entre um cliente e um conjunto de serviços de backend. Nesse caso, o cliente é a aplicação no dispositivo do usuário e os serviços de backend são aqueles que ficam nos servidores de uma empresa. API significa *application programming interface* (interface de programação de aplicações), que é um conjunto de definições e protocolos para construir e integrar software de aplicação.

Um API gateway é um componente de *application delivery* (a combinação de serviços que entregam uma aplicação aos usuários) e atua como um proxy reverso para aceitar todas as chamadas de interface de programação de aplicações (API), agregar os vários serviços necessários para atendê-las e devolver o resultado apropriado. Em termos mais simples, um API gateway é um software que intercepta as chamadas de API de um usuário e as roteia para o serviço de backend apropriado.

## Por que usar um API gateway?

A maioria das APIs corporativas é implantada por meio de API gateways. É comum que API gateways cuidem de tarefas comuns usadas em todo um sistema de serviços de API, como autenticação de usuários, rate limiting e estatísticas.

No nível mais básico, um serviço de API aceita uma requisição remota e devolve uma resposta. Mas a vida real nunca é tão simples. Considere as várias preocupações que você tem quando hospeda APIs em larga escala.

- Você quer proteger suas APIs contra uso excessivo e abuso, então usa um serviço de autenticação e rate limiting.
- Você quer entender como as pessoas usam suas APIs, então adicionou ferramentas de analytics e monitoramento.
- Se você tem APIs monetizadas, vai querer se conectar a um sistema de cobrança (*billing*).
- Você pode ter adotado uma arquitetura de microsserviços, caso em que uma única requisição pode exigir chamadas a dezenas de aplicações distintas.
- Com o tempo, você vai adicionar alguns serviços de API novos e aposentar outros, mas seus clientes ainda vão querer encontrar todos os seus serviços no mesmo lugar.

O seu desafio é oferecer aos clientes uma experiência simples e confiável diante de toda essa complexidade. Um API gateway é uma forma de desacoplar a interface do cliente da sua implementação de backend. Quando um cliente faz uma requisição, o API gateway a quebra em múltiplas requisições, roteia cada uma para os lugares certos, produz uma resposta e mantém registro de tudo.

## O papel de um API gateway no gerenciamento de APIs

Um API gateway é uma parte de um sistema de gerenciamento de APIs. O API gateway intercepta todas as requisições recebidas e as envia pelo sistema de gerenciamento de APIs, que cuida de uma série de funções necessárias.

O que exatamente o API gateway faz varia de uma implementação para outra. Algumas funções comuns incluem autenticação, roteamento, rate limiting, cobrança, monitoramento, analytics, políticas, alertas e segurança. API gateways oferecem estes benefícios:

### Baixa latência

Ao distribuir as requisições recebidas e assumir tarefas comuns como terminação SSL e cache, os API gateways otimizam o roteamento de tráfego e o balanceamento de carga entre os serviços de backend, garantindo desempenho e uso de recursos ideais. Com isso, os API gateways minimizam a carga nos servidores e o uso de banda, reduzindo a necessidade de capacidade adicional de servidor e de banda de rede e melhorando a experiência do usuário.

### Gerenciamento de tráfego

API gateways limitam (*throttle*) e gerenciam o tráfego por meio de vários mecanismos projetados para controlar a taxa e o volume de requisições recebidas e garantir desempenho e uso de recursos ideais.

- **Políticas de rate limiting** especificam o número máximo de requisições permitidas dentro de um certo período de tempo (por exemplo, requisições por segundo, minuto, hora) para cada cliente ou chave de API, protegendo os serviços de backend contra sobrecarga.
- **Políticas de throttling de requisições** definem regras e limites para regular o tráfego de requisições, como taxas máximas de requisição, tolerância a rajadas (*burst allowances*) e cotas.
- **Políticas de controle de concorrência** especificam o número máximo de conexões ou requisições simultâneas que podem ser tratadas ao mesmo tempo pelos servidores de backend.
- **Políticas de circuit breaking** monitoram a saúde e a capacidade de resposta dos servidores de backend e bloqueiam ou redirecionam temporariamente o tráfego para longe de serviços com falha ou lentos, para evitar falhas em cascata e manter a estabilidade geral do sistema.
- **O balanceamento de carga dinâmico** dos API gateways monitora continuamente a saúde dos servidores e ajusta o roteamento de tráfego em tempo real para lidar com picos de demanda, minimizar tempos de resposta e maximizar o throughput.

### Aproveitando a infraestrutura de rede global

API gateways podem escalar dinamicamente os recursos de infraestrutura em resposta a mudanças nos padrões de tráfego e na demanda de carga de trabalho. Dessa forma, os API gateways ajudam as empresas a otimizar o uso de recursos e minimizar os custos de infraestrutura, garantindo que elas paguem apenas pelos recursos que realmente usam.

### Custo-benefício

API gateways têm um papel na gestão do custo-benefício da entrega de aplicações e da integração de APIs ao oferecer uma plataforma centralizada para lidar com o tráfego de API, aplicar políticas de segurança, implementar regras de gerenciamento de tráfego e facilitar a integração com serviços de backend. API gateways também permitem consumo de serviços em camadas (*tiered consumption*) para manter o custo-benefício. Diferentes tipos de APIs podem impactar o custo-benefício de uma aplicação de várias formas.

- **Flexibilidade.** APIs HTTP, que são mais gerais e podem usar qualquer método HTTP, oferecem simplicidade e flexibilidade no desenvolvimento, potencialmente reduzindo os custos de desenvolvimento. APIs REST, que seguem princípios e convenções arquiteturais específicos, podem exigir esforço e expertise adicionais para serem projetadas e implementadas corretamente, potencialmente aumentando os custos de desenvolvimento.
- **Infraestrutura.** Por causa da sua flexibilidade, APIs HTTP podem ter custos de infraestrutura menores. APIs REST podem exigir componentes ou serviços de infraestrutura adicionais para suportar esses recursos, potencialmente aumentando os custos de infraestrutura.
- **Escalabilidade.** APIs HTTP, que podem ser escaladas horizontalmente adicionando mais servidores ou instâncias, podem oferecer opções de escalabilidade com melhor custo-benefício, particularmente em ambientes de nuvem com capacidade de auto-scaling. APIs REST podem ter requisitos de escala mais complexos por causa de considerações sobre ausência de estado (*statelessness*), cache e arquitetura distribuída, e podem exigir recursos ou serviços de infraestrutura adicionais para alcançar escalabilidade horizontal, potencialmente aumentando os custos.

## Como API gateways funcionam com Kubernetes

Como uma solução baseada em Kubernetes, como o Red Hat OpenShift, é a forma mais eficiente de conteinerizar e orquestrar aplicações, um API gateway pode ser um componente-chave para gerenciar e rotear tráfego para serviços em um cluster Kubernetes. Ele faz isso cumprindo estas tarefas:

- atuando como um Ingress controller, interceptando o tráfego HTTP que chega ao cluster e roteando-o para os serviços apropriados com base em regras e configurações definidas.
- aproveitando a service discovery baseada em DNS do Kubernetes para descobrir e rotear tráfego para os serviços de backend sem configuração manual. Isso permite integração transparente com serviços nativos do Kubernetes e facilita o escalonamento dinâmico, a service discovery e o tratamento de failover dentro do cluster.
- implementando políticas avançadas de gerenciamento de tráfego para controlar o fluxo de tráfego para os serviços implantados no Kubernetes.
- aplicando políticas de segurança como autenticação, controles de acesso, autorização e criptografia para proteger os serviços implantados no Kubernetes contra acesso não autorizado e ameaças cibernéticas.
- oferecendo observabilidade e monitoramento ao criar visibilidade sobre padrões de tráfego, métricas de desempenho e taxas de erro dos serviços implantados no Kubernetes, como log de requisições, coleta de métricas e tracing distribuído.
- integrando-se com service meshes, como Istio e Linkerd, para estender suas capacidades e oferecer recursos adicionais como ingress externo, segurança de borda e gerenciamento global de tráfego, garantindo interoperabilidade transparente entre os serviços do Kubernetes e clientes externos.

## Como um API gateway apoia ambientes DevOps e serverless

Em organizações que seguem uma abordagem DevOps, os desenvolvedores usam microsserviços para construir e implantar aplicações de forma rápida e iterativa. APIs são uma das formas mais comuns de comunicação entre microsserviços.

Além disso, o desenvolvimento moderno em nuvem, incluindo o modelo serverless, depende de APIs para provisionar infraestrutura. Você pode implantar funções serverless e gerenciá-las usando um API gateway.

Em geral, à medida que integração e interconectividade ficam mais importantes, as APIs também ficam. E à medida que a complexidade das APIs aumenta e o uso cresce, o valor de um API gateway também cresce.

## Como a Red Hat pode ajudar com gerenciamento de APIs

As soluções de gerenciamento de APIs da Red Hat, modulares, leves e abrangentes, são exclusivamente open source, usam padrões abertos e estão disponíveis on-premise, na nuvem ou em ambientes híbridos. Por causa do compromisso da Red Hat com tecnologias open source — e do nosso modelo de desenvolvimento único —, nosso portfólio passa por testes extensivos de uma comunidade diversa, incluindo engenheiros da Red Hat, clientes, fornecedores independentes de software e hardware, e parceiros. Temos 2 soluções de gerenciamento de APIs:

- **Red Hat OpenShift API Management** é um serviço de gerenciamento de APIs hospedado e gerenciado, entregue como produto add-on do Red Hat OpenShift Dedicated, um serviço totalmente gerenciado da plataforma de aplicações Kubernetes corporativa Red Hat OpenShift.
- **Red Hat® 3scale API Management** é uma plataforma de gerenciamento de APIs que facilita compartilhar, proteger, distribuir, controlar e monetizar suas APIs. O 3scale API Management foi projetado para escalar e suportar arquitetura híbrida (on-premise, na nuvem ou qualquer combinação das 2).
