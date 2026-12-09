# Apresentando a Domain-Oriented Microservice Architecture (DOMA)

Fichamento em português do post de Adam Gluck no blog de engenharia da Uber (22 jul. 2020): https://www.uber.com/us/en/blog/microservice-architecture/. Não é tradução integral: segue as seções do original com as ideias em paráfrase. Para o texto exato, ver a URL.

## Introdução

- Nos últimos anos cresceu a crítica a SOA e, em especial, a microsserviços. Antes eles eram adotados pelos benefícios: deploys independentes, dono claro, mais estabilidade, melhor separação de responsabilidades. Depois passaram a ser acusados de aumentar muito a complexidade, a ponto de features triviais ficarem difíceis.
- A Uber chegou a cerca de 2.200 microsserviços críticos e sentiu esses trade-offs. Nos dois anos anteriores tentou reduzir a complexidade sem perder os benefícios. O nome da abordagem: **Domain-Oriented Microservice Architecture (DOMA)**.
- Pouca gente defende abandonar microsserviços de vez: os benefícios operacionais pesam demais e as alternativas são poucas. O objetivo da DOMA é um caminho para quem quer menos complexidade mantendo a flexibilidade.
- O post cobre: o que é DOMA, por que a Uber adotou, os benefícios para times de plataforma e produto, e conselhos para quem quer adotar.

## O que é um microsserviço?

- Microsserviços são uma extensão da SOA. Em vez dos "serviços" grandes dos anos 2000, são aplicações com um escopo estreito de funcionalidade, hospedadas na rede, com interface bem definida, chamadas por RPC.
- O que caracteriza o estilo é como o código é hospedado, chamado e implantado. Um monolito grande também costuma ser dividido em componentes encapsulados com interfaces, mas chamados dentro do processo.
- Por isso dá para pensar num microsserviço como **uma biblioteca com custo de performance** (I/O de rede e serialização) em cada chamada.
- Então por que adotar? Pela independência de deploy e de escala. No monolito, tudo sai junto; cada versão carrega muitas mudanças; deploy é arriscado e demorado; qualquer um derruba o sistema.
- Ou seja, troca-se performance por benefício operacional, mais o custo da infraestrutura de suporte. Muitas vezes a troca compensa, mas é também um argumento forte contra adotar cedo demais.

## Motivações

- Por volta de 2012-2013 a Uber tinha basicamente dois serviços monolíticos e enfrentava os problemas que microsserviços resolvem:
  - **Risco de disponibilidade:** uma regressão no monolito derrubava a Uber inteira.
  - **Deploys arriscados e caros:** dolorosos, demorados, com rollbacks frequentes.
  - **Separação de responsabilidades fraca:** num codebase enorme e em crescimento exponencial, a pressa gerava fronteiras ruins entre lógica e componentes.
  - **Execução ineficiente:** somado, isso impedia os times de trabalhar com autonomia.
- Indo de dezenas para centenas de engenheiros, o monolito amarrava o destino dos times.
- Com microsserviços os sistemas ficaram mais flexíveis e os times mais autônomos. Ganhos listados: confiabilidade (um serviço cai e volta sem derrubar o resto), separação de responsabilidades (cada serviço obriga a responder "por que ele existe?"), dono claro (por pessoa, time ou org), execução autônoma (deploy independente + ownership claro) e velocidade de desenvolvimento.
- Segundo o autor, a Uber não teria chegado à escala e qualidade de execução que tem sem microsserviços.
- Mas indo de centenas para milhares de engenheiros, surgiram problemas de complexidade. Troca-se um codebase único por caixas-pretas cujo comportamento muda a qualquer momento.
- Exemplo: investigar a causa-raiz de um problema exigiu passar por cerca de 50 serviços de 12 times diferentes.
- Entender dependências fica difícil quando as chamadas têm muitas camadas de profundidade. Um pico de latência numa dependência distante gera uma cascata de problemas acima. Sem as ferramentas certas não há visibilidade, e o debug sofre.
- [Figura: a arquitetura de microsserviços da Uber em meados de 2018, vista no Jaeger.]
- Para uma feature simples, o engenheiro muitas vezes mexe em vários serviços de donos diferentes: reuniões, design, code review. A promessa de ownership claro se perde: times escrevem código no serviço alheio, mexem no modelo de dados alheio e até fazem deploy pelo dono. Surgem **monolitos em rede**: serviços aparentemente independentes que precisam ser implantados juntos para qualquer mudança segura.
- [Figura: um fluxo complexo da Uber em 2018 que exigia 10 pontos de contato para uma integração simples, antes da DOMA.]
- Resultado: experiência de desenvolvimento mais lenta, instabilidade para os donos dos serviços, migrações mais dolorosas. Para quem já adotou microsserviços, não há volta.

## Domain-Oriented Microservice Architecture

- Se microsserviços são bibliotecas limitadas por I/O e a arquitetura de microsserviços é uma grande aplicação distribuída, dá para usar arquiteturas conhecidas para organizar o código.
- A DOMA se apoia em DDD, Clean Architecture, SOA e padrões de design orientados a objeto e a interface. O autor diz que ela só é inovadora como forma relativamente nova de aplicar princípios estabelecidos em sistemas distribuídos grandes, em organizações grandes.
- Princípios e termos:
  1. Em vez de pensar em microsserviços isolados, pensar em coleções de microsserviços relacionados: **domínios**.
  2. Agrupar domínios em **camadas**. A camada de um domínio define de quais outros seus serviços podem depender: **layer design**.
  3. Dar a cada domínio uma interface limpa, ponto único de entrada da coleção: **gateways**.
  4. Cada domínio deve ser agnóstico aos outros: não ter lógica de outro domínio embutida no código ou no modelo de dados. Como times precisam, com frequência, pôr lógica no domínio de outro (validação customizada, metadados num modelo), existe uma arquitetura de **extensões** com pontos de extensão bem definidos.
- Com arquitetura sistemática, gateways e pontos de extensão predefinidos, a DOMA quer transformar algo complexo em algo compreensível: um conjunto estruturado de componentes flexíveis, reutilizáveis e em camadas.

## Implementação na Uber

### Domínios

- Um domínio é uma coleção de um ou mais microsserviços ligados a um agrupamento lógico de funcionalidade.
- Qual o tamanho de um domínio? O post não dá regra: há domínios com dezenas de serviços e domínios com um só. O que importa é pensar no papel lógico de cada coleção.
- Exemplos: busca no mapa, tarifas, plataforma de matching (passageiro ↔ motorista).
- Domínios nem sempre seguem o organograma: a org Uber Maps tem três domínios, com 80 microsserviços atrás de 3 gateways.

### Layer design

- Responde "que serviço pode chamar qual?". É "separação de responsabilidades em escala" ou "gestão de dependências em escala".
- É também um jeito de pensar no **raio de impacto** (blast radius) de uma falha e na especificidade de produto. Subindo de camada, um domínio afeta menos serviços quando cai e representa casos de uso mais específicos. Embaixo, a funcionalidade tem mais dependentes, raio de impacto maior e é mais genérica.
- Camadas de cima são experiências específicas (features do app); as de baixo, funcionalidade de negócio genérica (contas, viagens do marketplace). **Cada camada só depende das camadas abaixo.**
- Funcionalidade costuma migrar para baixo, do específico ao genérico: uma feature vira plataforma à medida que os requisitos evoluem. Isso é esperado; muitas plataformas centrais da Uber nasceram como algo específico de passageiro ou motorista e se generalizaram com novas linhas de negócio (Uber Eats, Uber Freight).
- As cinco camadas da Uber:
  - **Infraestrutura:** o que qualquer organização de engenharia usaria (armazenamento, rede).
  - **Negócio:** o que a Uber como organização usaria, sem ser de uma categoria de produto ou linha de negócio (LOB) como Rides, Eats ou Freight.
  - **Produto:** o que é de uma categoria de produto ou LOB, mas agnóstico ao app, como a lógica de "pedir uma corrida" usada por vários apps de passageiro.
  - **Apresentação:** o que se liga diretamente a features de um app voltado ao consumidor (mobile/web).
  - **Edge:** expõe os serviços da Uber ao mundo externo com segurança; conhece o app mobile.
- Cada camada acima é mais específica e tem raio de impacto menor (menos componentes dependem dela).
- [Figura: diagrama das camadas.]

### Gateways

- "Gateway API" já é conceito estabelecido em microsserviços. A diferença na DOMA é tratar o gateway exclusivamente como ponto único de entrada de um domínio. O sucesso do gateway depende do design da API.
- O gateway esconde os detalhes internos do domínio (vários serviços, tabelas, pipelines de ETL). Só expõe interfaces: APIs RPC, eventos de mensageria e consultas.
- Como o consumidor depende de um único serviço, ganham-se migrações futuras, descoberta e menos complexidade: uma dependência em vez de várias.
- Em termos de OO, o gateway é a definição de interface; os microsserviços por trás são a implementação, livre para mudar.
- [Figura: diagrama de alto nível de um gateway.]

### Extensões

- Extensões permitem estender a funcionalidade de um serviço sem mudar sua implementação e sem afetar sua confiabilidade. Há dois modelos: extensões de lógica e de dados. Foi isso que permitiu muitos times trabalharem sem depender uns dos outros.

#### Extensões de lógica

- Variação do padrão provider/plugin, com interface definida serviço a serviço. O time que estende implementa contra a interface sem mexer no código central da plataforma.
- Exemplo: um motorista fica online. Há várias checagens (segurança, compliance etc.), cada uma de um time. Pôr toda essa lógica no mesmo endpoint traz complexidade, já que cada checagem é lógica não relacionada.
- Com extensões, o endpoint "ficar online" define a interface (tipo de request e de response). Cada time registra uma extensão que recebe contexto do motorista e devolve um booleano. O endpoint percorre as respostas e verifica se alguma é falsa.
- Isso desacopla o núcleo das extensões e isola as extensões entre si (uma não sabe das outras). Fica fácil acrescentar observabilidade ou feature flags em volta.

#### Extensões de dados

- Permitem anexar dados arbitrários a uma interface sem inchar os modelos de dados da plataforma central.
- A Uber usa o tipo `Any` do Protobuf para que times anexem dados arbitrários a requests. Os serviços guardam esse dado ou o repassam a uma extensão de lógica, de modo que a plataforma nunca precisa desserializá-lo (e portanto "saber" dele).
- O `Any` traz algum custo de infraestrutura em troca de tipagem mais forte; uma alternativa mais simples seria uma string JSON.
- [Figura: dois diagramas de extensões de dados.]

#### Customizadas

- Vários times criaram padrões de extensão próprios para seu domínio. Exemplo: boa parte das integrações da arquitetura de apresentação usa execução de tarefas baseada em DAG.

## Benefícios

- Quase todo domínio relevante da Uber foi influenciado pela DOMA. No último ano o foco foi a camada de negócio, que dá a lógica genérica a cada linha de negócio.
- A DOMA ainda é nova na Uber; os sinais iniciais são de experiência de desenvolvimento mais simples e menos complexidade. O autor promete mais dados no futuro.

### Produtos e plataformas

- A DOMA saiu de um consenso entre times de produto e de plataforma. O custo de suporte das plataformas muitas vezes caiu uma ordem de grandeza; os times de produto ganharam guard rails e velocidade.
- Exemplo: um dos primeiros consumidores da arquitetura de extensões reduziu o tempo de priorizar e integrar uma feature nova de três dias para três horas, com menos code review, planejamento e curva de aprendizado.

### Menos complexidade

- Antes, o time de produto chamava vários serviços downstream para usar um domínio; agora chama um. Com menos pontos de contato, o onboarding de uma feature nova caiu 25-50%.
- Os 2.200 microsserviços foram classificados em 70 domínios; cerca de metade já implementada, e a maioria do resto com plano de adoção.

### Migrações futuras

- A Uber calculou a **meia-vida de um microsserviço em 1,5 ano**: a cada 1,5 ano, metade dos microsserviços muda (churn). Sem gateways, isso vira um "inferno de migração", com consumidores migrando o tempo todo. Com gateways, os serviços internos mudam sem forçar migração de quem está acima.
- Duas das maiores reescritas de plataforma do último ano aconteceram atrás de gateways. Essas plataformas tinham centenas de serviços dependentes; sem gateway, o custo de migrar os consumidores tornaria a reescrita inviável.

### Novas linhas de negócio e produtos

- Plataformas desenhadas com DOMA se mostraram mais extensíveis e fáceis de manter. A maioria dos times que adotou o fez porque suportar novas linhas de negócio tinha ficado caro demais.

## Conselhos práticos

- Na experiência deles, uma arquitetura de microsserviços madura vem de pequenos empurrões na direção certa na hora certa. Uma reescrita de toda a arquitetura nunca é possível de fato.
- Evoluir microsserviços é como **podar uma cerca viva** para que cresça direito, não um esforço único de cima para baixo. É progressivo.

### Startups

- As perguntas são "quando adotar microsserviços?" e "faz sentido para nós?". O benefício operacional vale para organizações com muitos engenheiros; em troca, a complexidade cresce.
- Em organizações pequenas, o benefício provavelmente não compensa. Microsserviços também pedem gente dedicada à infraestrutura, o que pode estar fora do orçamento ou não ser prioridade.
- Não é absurdo adiar microsserviços por um tempo. Se adotar, pensar na analogia "microsserviços como uma grande aplicação distribuída" e na separação de responsabilidades. Os primeiros microsserviços tendem a ser os mais importantes e duradouros, porque descrevem o núcleo do negócio.

### Médio porte

- Com vários times e fronteiras ficando turvas entre features e plataformas, microsserviços ficam mais claramente úteis.
- É hora de pensar em hierarquia entre serviços. Gestão de dependências ganha peso à medida que alguns serviços viram críticos e mais times dependem deles.
- Investir cedo em plataformização pode render: dá para evitar dívida técnica criando plataformas de negócio agnósticas a produto e sem lógica de produto arbitrária nos serviços centrais. Extensões podem fazer sentido aqui.
- Com poucos microsserviços, agrupá-los talvez não compense, mas como um domínio pode ter um serviço só, ainda vale pensar "orientado a domínio".

### Grande porte

- Com centenas de engenheiros e microsserviços, a DOMA atinge utilidade plena. Haverá grupos óbvios de serviços para virar domínios com gateway na frente. Serviços legados vão precisar ser refatorados ou reescritos e migrados, e gateways já instalados facilitam isso.
- Hierarquia clara fica importante: alguns serviços são de "produto", outros atendem vários produtos e viram "plataformas". É crítico manter lógica de produto fora das plataformas, para não sobrecarregar os times de plataforma nem desestabilizar o sistema.

## Considerações finais

- A DOMA continua evoluindo conforme mais times a adotam.
- A ideia central: uma arquitetura de microsserviços é, no fundo, um único programa distribuído grande, e os princípios que valem para evoluir qualquer software valem para ela. A DOMA é um jeito de pensar esses princípios na prática.
- O esforço envolveu quase 60 engenheiros de todas as orgs da Uber, listados nominalmente no original.
- Agradecimentos: o trabalho combina padrões já existentes na indústria e propõe outros novos, como as extensões. Os autores agradecem a engenheiros do LinkedIn que trabalharam no Superblocks e compartilharam a experiência.

## Sobre o autor

- Adam Gluck, Sr. Software Engineer II na Uber. Passou os primeiros 3,5 anos estruturando o time de Driver Platform e escalando o produto do motorista; depois foi para o time de estratégia de engenharia, focado em arquitetura de alto nível e nos esforços de plataformização da Uber.
