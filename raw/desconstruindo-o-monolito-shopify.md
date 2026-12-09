# Desconstruindo o monolito: projetar software que maximiza a produtividade do desenvolvedor

Fichamento em português do post de Kirsten Westeinde no blog de engenharia da Shopify (21 fev. 2019): https://shopify.engineering/deconstructing-monolith-designing-software-maximizes-developer-productivity. Não é tradução integral: segue as seções do original com as ideias em paráfrase. Para o texto exato, ver a URL.

## Contexto

- A Shopify é uma das maiores bases de código Ruby on Rails do mundo: mais de dez anos de desenvolvimento e mais de mil desenvolvedores.
- O sistema cobre cobrança de lojistas, apps de terceiros, produtos, frete e muito mais. Nasceu como monolito: tudo no mesmo codebase, sem fronteiras entre as funcionalidades.
- Funcionou por anos, até que os custos passaram a superar os benefícios.
- Microsserviços estavam em alta e eram vendidos como solução para tudo. A experiência do time dizia que não existe solução única e que microsserviços trariam seus próprios problemas.
- Escolha: evoluir para um **monolito modular**. O código continua num codebase só, mas com fronteiras definidas e respeitadas entre componentes.
- Cada arquitetura tem prós e contras, e a certa depende da fase de crescimento da aplicação. Para eles, monolito → monolito modular era o passo lógico seguinte.

## Arquitetura monolítica

- Definição usada (via Wikipedia): sistema em que aspectos funcionalmente distintos estão entrelaçados, em vez de separados em componentes arquiteturais.
- Na Shopify: o código de cálculo de frete morava ao lado do de checkout, e quase nada impedia um de chamar o outro. Com o tempo, o acoplamento entre processos de negócio ficou altíssimo.

## Vantagens do monolito

- É a arquitetura mais fácil de implementar. Sem arquitetura imposta, o resultado tende a ser um monolito, ainda mais em Rails, onde todo o código fica disponível globalmente na aplicação.
- Leva uma aplicação longe e deixa o time andar rápido no começo, colocando o produto na frente do cliente mais cedo.
- Um repositório só, busca fácil por toda a funcionalidade.
- Uma pipeline de teste e deploy só. Pipelines são caras de criar, customizar e manter consistentes entre si.
- Um banco compartilhado: precisou de um dado, é uma query.
- Um conjunto de infraestrutura para gerenciar (banco, servidor web, jobs, talvez Redis, Kafka, Elasticsearch). Cada infraestrutura a mais é tempo "de chapéu de DevOps" em vez de construindo, e mais pontos de falha, o que reduz resiliência e segurança.
- Talvez o maior benefício: chamar outros componentes diretamente, sem API de rede. Não há versionamento de API, compatibilidade retroativa nem chamadas lentas.

## Desvantagens do monolito

- Com certa escala da aplicação ou do time, o monolito fica pequeno. Na Shopify isso aconteceu em 2016: construir e testar features ficava cada vez mais difícil.
- **Fragilidade:** mudança inocente disparava falhas em cascata em testes não relacionados. Exemplo: se o cálculo de frete chama o de impostos, mudar o cálculo de impostos pode alterar o frete sem que o motivo seja óbvio. Causa: alto acoplamento e falta de fronteiras. Consequência extra: testes difíceis de escrever e muito lentos no CI.
- **Contexto demais:** mudanças simples exigiam conhecer muita coisa. Quem entrava no time de frete deveria precisar entender só a lógica de frete, mas tinha de entender criação de pedidos, pagamentos e mais, porque tudo estava entrelaçado. Monolito complexo = curva de aprendizado íngreme.
- Diagnóstico: todos os problemas vinham da falta de fronteiras entre funcionalidades distintas. Era preciso reduzir o acoplamento entre domínios; a questão era como.

## Arquitetura de microsserviços

- Definição: aplicação grande construída como conjunto de serviços menores, com deploy independente.
- Resolveria os problemas, mas traria outros: várias pipelines de teste e deploy, overhead de infraestrutura por serviço, nem sempre ter acesso ao dado quando precisa.
- Comunicação entre serviços cruza a rede: cada chamada adiciona latência e reduz confiabilidade.
- Refatorações grandes entre serviços são penosas: mudam todos os serviços dependentes e exigem deploys coordenados.

## Monolitos modulares

- Queriam mais modularidade sem aumentar o número de unidades de deploy: vantagens de monolito e microsserviços sem tantos contras.
- Imagem citada: "Monolith vs Microservices", de Simon Brown.
- Definição: sistema em que todo o código alimenta uma única aplicação e há fronteiras **estritamente impostas** entre domínios.

## Implementação na Shopify: Componentization

- Ao perceber que o monolito afetava produtividade e felicidade dos devs, mandaram uma pesquisa a todos os desenvolvedores do sistema central para mapear as dores. Queriam decidir com dados e resolver o problema real, não o relatado de forma anedótica.
- A pesquisa embasou a decisão de dividir o codebase. No início de 2017 montaram um time pequeno para isso. O projeto se chamou primeiro "Break-Core-Up-Into-Multiple-Pieces" e depois "Componentization".

## Organização do código

- Primeiro problema: organização. O código seguia o padrão Rails, por conceitos de software (models, views, controllers).
- Meta: reorganizar por conceitos do mundo real (pedidos, frete, estoque, cobrança), para facilitar achar o código, achar quem o entende e entender cada parte isoladamente.
- Cada componente seria um mini app Rails, com a meta de virar módulo Ruby com namespace. A esperança era que a nova organização expusesse acoplamentos desnecessários.
- Lista inicial de componentes: muita pesquisa e conversa com stakeholders de cada área. Listaram as cerca de 6.000 classes Ruby numa planilha e rotularam à mão o componente de cada uma.
- Nenhum código mudou, mas a mudança tocava o codebase inteiro e era arriscada. Fizeram tudo num único PR "big bang", gerado por scripts.
- Como eram só movimentações de arquivo, as falhas possíveis eram erros de runtime por não achar definições. A suíte de testes era boa: rodaram testes local e no CI e exercitaram o máximo de funcionalidade local e em staging.
- Um PR só, para interromper os devs o mínimo possível.
- Custo: perderam boa parte do histórico Git no GitHub, que registrou as movimentações como exclusão + criação em vez de renomeação. O `git log --follow` ainda segue a história, mas o GitHub não entende a movimentação.

## Isolando dependências

- Próximo passo: desacoplar os domínios de negócio. Cada componente define uma interface limpa, com as fronteiras expressas por uma **API pública**, e passa a ser **dono exclusivo dos seus dados**.
- O time central não fez isso no codebase inteiro (exigia especialistas de cada domínio), mas definiu padrões e ferramentas.
- **Wedge**, ferramenta interna, mede o progresso de cada componente rumo ao isolamento. Aponta violações de fronteira (acesso a outro componente por fora da API pública) e acoplamento de dados entre fronteiras.
- Como funciona: durante o CI, uma ferramenta se pendura nos *tracepoints* do Ruby e captura o grafo de chamadas completo. Callers e callees são classificados por componente; só as chamadas que cruzam fronteira vão para o Wedge, junto com dados de análise estática (associações ActiveRecord e herança).
- Regras gerais: associação entre componentes sempre viola; chamada só é permitida para o que é explicitamente público; herança seguiria regra parecida, mas ainda não estava implementada.
- O Wedge calcula um score geral e lista violações por componente. Próximo passo planejado: gráfico de tendência do score e diffs que mostrem por que e quando o score mudou.

## Impondo fronteiras

- No longo prazo, querem impor as fronteiras por código. Citam um post de Dan Manges com um exemplo de um time que fez isso.
- Plano em alto nível: cada componente carrega só os componentes dos quais declarou depender. Acesso a componente não declarado → erro em runtime. Acesso por fora da API pública → erro em runtime ou teste falhando.
- Querem também desembaraçar o grafo de dependências entre domínios, removendo dependências acidentais e circulares.
- Isolamento completo é trabalho contínuo, mas os benefícios já aparecem. Exemplo: o motor de impostos legado não atendia mais os lojistas. Antes, trocá-lo seria quase impossível; com as dependências isoladas, trocaram por um sistema de cálculo de impostos totalmente novo.

## Conclusão

- No começo de um sistema, nenhuma arquitetura costuma ser a melhor arquitetura. Não é para abandonar boas práticas, mas para não gastar meses arquitetando um sistema complexo que ainda não se conhece.
- Citam a Design Stamina Hypothesis de Martin Fowler: no início, dá para andar rápido com pouco design; é prático trocar qualidade de design por tempo de mercado. Quando a velocidade de entrega começa a cair, é hora de investir em design.
- A melhor hora de refatorar e rearquitetar é o mais tarde possível, porque o time aprende continuamente sobre o sistema e o domínio. Desenhar microsserviços antes de ter conhecimento do domínio é arriscado.
- Citam Fowler (Monolith First): quase todo sistema que ele viu nascer como microsserviços acabou em sérios problemas, e não se deve começar projeto novo com microsserviços mesmo com certeza de que vai crescer.
- Boa arquitetura evolui sempre, e a certa depende da escala. Monolito, monolito modular e SOA formam uma escala evolutiva conforme a complexidade cresce; cada uma serve a um tamanho de time e app, separadas por períodos de dor. Quando as dores descritas aparecem, é sinal de que a solução atual ficou pequena.
- Agradecimento a Simon Brown pela imagem e indicação da palestra dele sobre monolitos modulares no GOTO 2018.
