---
title: "O que é API management?"
author: "Red Hat"
source_url: "https://www.redhat.com/en/topics/api/what-is-api-management"
date_published: 2019-01-08
date_modified: 2025-08-28
date_ingested: 2026-12-17
note: "Versão em PT-BR reescrita com palavras próprias e mais curta que o original (página de tópico da Red Hat, sem autor nomeado), por direitos autorais. Segue a ordem e os argumentos da página; não é tradução literal. Navegação, rodapé e cards de CTA ficaram de fora. Para o texto exato, consultar a source_url."
---

# O que é API management?

## Visão geral

API management (gerenciamento de APIs) é o conjunto de processos para distribuir, controlar e analisar as APIs que ligam aplicações e dados dentro de uma empresa e entre nuvens. Uma API, na definição da página, é o meio pelo qual duas aplicações trocam dados em tempo real, com um conjunto de ferramentas, definições e protocolos de integração.

O objetivo é que tanto quem cria APIs quanto quem usa as dos outros consiga acompanhar a atividade e garantir que desenvolvedores e aplicações consumidoras sejam bem atendidos. As ferramentas servem para compartilhar configurações, controlar acesso, coletar e analisar estatísticas de uso e aplicar políticas de segurança.

As empresas adotam essa gestão para responder rápido a mudanças de demanda, e quase sempre com uma arquitetura de microsserviços, que acelera o desenvolvimento.

Segundo a página, APIs baseadas em HTTP se tornaram a forma preferida de interação síncrona entre microsserviços, enquanto APIs REST facilitam recursos como API keys, throttling por cliente, validação de requisições e endpoints privados. As APIs são a cola entre os serviços. Gerenciá-las permite conferir se o uso segue as políticas da empresa e aplicar o nível certo de segurança a cada serviço, já que nem todos precisam das mesmas regras.

## O que API management pode fazer por você?

No fundo, trata-se de **centralizar o controle** do programa de APIs: analytics, controle de acesso, monetização e fluxos de trabalho dos desenvolvedores. A página apresenta o Red Hat 3scale API Management como exemplo de solução e cita quatro ganhos: confiabilidade, flexibilidade, qualidade e velocidade.

O mínimo que uma solução deve oferecer, para APIs públicas e internas, é **controle de acesso, rate limits e políticas de uso**. A maioria inclui também:

- **Portal do desenvolvedor.** Prática comum. Reúne a documentação e o processo de entrada do desenvolvedor, como cadastro e administração da conta.
- **API gateway.** Ponto único de entrada de todos os clientes. Define, por meio de políticas, como eles interagem com as APIs.
- **Gestão do ciclo de vida.** A API deve ser gerenciável do projeto à implementação e até a aposentadoria. Aqui a página descreve o 3scale como líder da categoria.
- **Analytics.** Saber qual consumidor ou aplicação chama qual API, com que frequência, quantas chamadas falharam e por quê.
- **Suporte à monetização.** Cobrar pelo acesso aos microsserviços por trás das APIs com contratos de uso baseados em métricas, como o número de chamadas. Os consumidores podem ser segmentados em faixas, com acesso e qualidade de serviço diferentes.

Essas capacidades entram em consideração já no design da API, para que ela possa usar componentes próprios ou de nuvem para controle de tráfego, segurança e aplicação de políticas de acesso.

## API management e microsserviços

Microsserviços e APIs são a base para criar componentes de aplicação com rapidez, a abordagem chamada de desenvolvimento cloud-native. Ela traz três desafios:

1. **Quebrar o sistema grande em partes.** É o principal desafio técnico. As APIs permitem que as partes se conectem entre si e às fontes de dados.
2. **Coordenar muitos serviços que mudam com frequência.** Service discovery ajuda. O serviço de API management oferece os mecanismos para que os microsserviços disponíveis sejam encontrados, e a documentação de uso fica no portal do desenvolvedor.
3. **Integrar a segurança.** O mecanismo depende do tipo de API: serviços expostos para fora pedem proteção diferente dos internos. Para APIs menos críticas, uma API key costuma bastar. Para APIs externas ou críticas, é preciso algo mais seguro, como OAuth.

## O que faz uma plataforma de API management?

A plataforma reúne componentes que cobrem integração, gestão, segurança e monitoramento de ponta a ponta:

- **API gateway:** intercepta as requisições dos clientes e as passa pelo sistema de gestão até os serviços de backend.
- **Portal do desenvolvedor:** painel web de autoatendimento com documentação, exemplos de código, SDKs e outros recursos.
- **Ferramentas de ciclo de vida:** design com especificações padrão do mercado, versionamento, controle de mudanças e acompanhamento de uso e desempenho ao longo do tempo.
- **Segurança e controle de acesso:** autenticação, autorização e políticas contra acesso indevido e abuso, com recursos como OAuth e OpenID para identidade.
- **Analytics e monitoramento:** volume de tráfego, tempo de resposta, taxa de erro e endpoints mais usados em tempo real, mais dados históricos e tendências para achar gargalos, otimizar o uso e medir o impacto no negócio.

Uma boa solução também permite crescer o ecossistema, integrando sistemas de parceiros ou da própria organização.

## Perguntas antes de projetar uma API para microsserviços

- Como vamos controlar o acesso à API?
- Como vamos coletar métricas e tratar alertas?
- Como vamos lidar com picos de uso?
- Quem responde pela disponibilidade da API?
- O que pensamos sobre uso indesejado da API?

## Como medir o sucesso?

Analytics mostra a atividade das APIs, mas cabe à empresa dizer o que é sucesso. A página sugere cinco objetivos de desempenho:

- **Confiabilidade** (*dependability*). É a disponibilidade da API para os desenvolvedores. Uma métrica útil é o tempo fora do ar. Outra é a cota: quantas chamadas um desenvolvedor pode fazer em certo período. A cota protege contra abuso, torna a gestão mais previsível e serve de base para os planos de preço de alguns provedores.
- **Flexibilidade.** As opções que o desenvolvedor tem ao adotar a API. Mais flexibilidade custa mais esforço e dinheiro a quem mantém a API.
- **Qualidade.** Quanto o comportamento da API corresponde, de forma consistente, ao que o desenvolvedor espera. É um modo de medir a satisfação dele.
- **Velocidade.** Latência de acesso e throughput. Técnicas como throttling e cache influenciam.
- **Custo.** A ideia é dar ao desenvolvedor o melhor valor pelo dinheiro. Os outros quatro objetivos contribuem para este de alguma forma.

## Por que a Red Hat?

A página termina apresentando os produtos da empresa: o **OpenShift**, plataforma de aplicações baseada em Kubernetes; o **OpenShift Service Mesh**, baseado no projeto open source Istio, para conectar, gerenciar e observar microsserviços; e o **Red Hat Application Foundations**, conjunto de ferramentas com o qual equipes podem compartilhar, proteger, distribuir e controlar APIs em todo o ciclo de vida, com gestão centralizada, controle de acesso, rate limiting, analytics e relatórios de uso.
