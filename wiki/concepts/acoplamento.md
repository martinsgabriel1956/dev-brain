---
type: concept
title: "Acoplamento"
aliases: ["coupling", "baixo acoplamento", "alto acoplamento"]
date_created: 2026-04-25
date_updated: 2026-12-18
source_count: 28
tags: [acoplamento, software-design, clean-code, arquitetura, under-engineering]
skill: tech-mentor-backend
status: stable
---

# Acoplamento

Acoplamento mede o **grau de dependência entre partes de um sistema**. Não é sobre estar fisicamente junto — é sobre quanto uma mudança em A força uma mudança em B.

## Alto acoplamento (problema)

Uma função que busca dados, valida, transforma, envia e loga tem todas as etapas interdependentes. Mudar o schema do banco obriga a alterar a validação. Mudar o formato da API obriga a alterar a transformação.

```typescript
// alto acoplamento — tudo numa função
function processarPedido(pedidoId: string) {
  const pedido = db.query(`SELECT * FROM pedidos WHERE id = '${pedidoId}'`);
  if (!pedido || pedido.status !== "pendente") throw new Error("Inválido");
  const payload = { id: pedido.id, total: pedido.valor * 1.1 };
  await api.post("/pedidos", payload);
  console.log({ message: "Pedido processado", pedidoId });
}
```

Analogia: quebra-cabeça com peças coladas. Não dá para tirar uma sem destruir as vizinhas.

## Baixo acoplamento (solução)

Cada função tem uma responsabilidade. Mudanças ficam locais.

```typescript
async function buscarPedido(pedidoId: string) { ... }
function validarPedido(pedido: Pedido) { ... }
function transformarPedido(pedido: Pedido) { ... }
async function enviarPedido(payload: PedidoPayload) { ... }
```

Mudança no banco → só `buscarPedido`. Mudança na API → só `enviarPedido`.

## Por que importa

Sistemas altamente acoplados congelam: uma mudança pequena quebra coisas inesperadas, o time tem medo de mexer, o código para de evoluir. O próximo passo é sempre "precisamos refatorar tudo".

## Acoplamento como sinal de under-engineering, não só de over-engineering

[[wiki/sources/underengineering-overengineering-mario-souto]] traz acoplamento (tight coupling) como um dos sintomas do lado oposto do espectro descrito em [[wiki/concepts/under-engineering]] — não é uma abstração excessiva, é a ausência de qualquer separação. O exemplo dado é concreto e reconhecidamente parcial: lógica de login e de criação de conta no mesmo arquivo de autenticação, porque o autor "colocou todos os tipos de autenticação num arquivo só" e reconhece que "poderia quebrar isso um pouco mais". O critério prático que ele usa para decidir onde cortar é funcional, não teórico: "se esse arquivo é o arquivo de login, eu evito colocar coisas de criar conta junto" — a separação de responsabilidades sendo descoberta durante o trabalho ("é um pouco filosófico... conforme você vai trabalhando nos projetos, você vai vendo que existe uma separação natural"), não definida a priori.

## Analogia Médica: Limites de Órgãos Furando Uns aos Outros

[[wiki/sources/7-habitos-programador-altamente-eficaz]] reaproveita a mesma analogia de órgãos usada em [[wiki/concepts/abstracao]] para explicar acoplamento pelo ângulo inverso: assim como problemas graves de saúde surgem quando o limite de um órgão começa a "furar" o limite de outro (ex.: um problema cardíaco afetando o funcionamento renal), um software sofre os mesmos sintomas quando abstrações e responsabilidades mal definidas deixam tudo acoplado e misturado. A fonte não detalha técnica de identificação de limites (bounded contexts, DDD) — fica no nível de intuição desenvolvida com experiência, reconhecendo explicitamente que no início da carreira é difícil enxergar esses limites.

## Heurística prática: "De quem é essa linha?"

[[wiki/sources/tres-estagios-de-acoplamento-observer-pattern-na-pratica]] propõe uma pergunta simples para treinar a percepção de acoplamento linha a linha: **de quem é essa linha de código?** Se a resposta é sempre "do mesmo componente" (a mesma camada onde a linha está fisicamente), o software é uma "ameba total" — não existem divisórias reais entre responsabilidades. Se não é possível responder com clareza a quem uma linha pertence, é sinal de que não há compreensão da própria modelagem do código, não só um problema de organização de arquivos.

A fonte formaliza isso em **três estágios de acoplamento**, exemplificados via refatoração de um jogo em JavaScript, e argumenta que nenhum estágio é objetivamente superior — cada um tem seu uso:

1. **Tudo misturado** — camada de input com regra de negócio do jogo dentro do mesmo handler de evento. Ruim para manutenção, mas ótimo para prototipar rápido e descobrir falhas na própria ideia.
2. **Componentes isolados com chamada estática/explícita** — a camada de input chama `game.multiplayer(command)` de um módulo separado (via [[wiki/concepts/factory-pattern]]). Ainda é acoplamento — a camada de input conhece o método concreto — mas já tem responsabilidades separadas. A fonte nota que é assim que a maioria do software profissional é construído, mesmo com [[wiki/concepts/dependency-injection]]: DI torna a dependência flexível/testável, não a remove.
3. **Componentes que não se conhecem nem estaticamente** — via [[wiki/concepts/observer-pattern]]: o subject notifica quem estiver inscrito, sem saber quem é ou se alguém está ouvindo. É o único estágio onde adicionar um novo consumidor (ex.: uma camada de rede escutando os mesmos comandos) tem impacto quase zero no código já existente.

## Dependency Structure Analysis: Detectando Acoplamento Indevido Entre Módulos Automaticamente

[[wiki/sources/quatro-tecnicas-ci-cd-gate-qualidade-codigo-ia-uncle-bob]] descreve uma técnica de gate de CI voltada especificamente a detectar acoplamento indevido *entre módulos* (não dentro de uma função, como complexidade ciclomática, nem dentro de um arquivo, como tamanho de módulo) — três padrões citados como alvo dessa análise:

- **Import circular**: arquivo A importa arquivo B que importa arquivo A de volta.
- **Camadas invertidas**: um controller chamando um model diretamente, pulando a camada de serviço que deveria mediar essa chamada.
- **Módulo de implementação acessando a implementação interna de outro módulo diretamente**, em vez de passar por um **módulo de API** que aquele módulo expõe propositalmente para consumo externo.

Esse terceiro padrão generaliza o próprio problema já descrito nesta página em "Alto acoplamento (problema)" e nos "três estágios de acoplamento" — a diferença é que aqui a fronteira é entre módulos/pacotes inteiros, não entre funções dentro do mesmo arquivo, e a fonte propõe capturar a violação automaticamente no CI (ferramenta de análise de estrutura de dependências), não só via revisão humana ou heurística de design.

## Feature Envy: Acoplamento Via Acesso a Dados Internos de Outra Classe

[[wiki/sources/9-code-smells-como-identificar-codigo-ruim]] descreve [[wiki/concepts/feature-envy]] como uma forma de acoplamento "content" (na taxonomia acima) especialmente severa: uma classe (`OrderPrinter`) acessando atributos internos de outra classe (`Order.items`) que por sua vez expõe atributos internos de uma terceira (`Product.price`, `Product.discount`), para fazer um cálculo que não é responsabilidade de nenhuma das duas classes acessadas. A fonte descreve o resultado como "mais acoplado que espaguete" — renomear um único campo interno de `Product` quebra uma classe a duas camadas de distância, sem nenhuma dependência declarada e visível entre elas. É o mesmo padrão do "Alto acoplamento (problema)" descrito acima, mas atravessando fronteiras de classe em vez de ficar dentro de uma única função.

## Tipos, Categorias e Métricas: Tornando o Acoplamento Mensurável

[[wiki/sources/medindo-e-entendendo-acoplamento-matheus-castiglioni]] complementa toda a discussão qualitativa acima com uma **taxonomia formal e fórmulas**. Distingue seis *tipos* de acoplamento em ordem crescente de força/indesejabilidade — **data** (só informação passa, mais fraco), **stamp** (estruturas inteiras), **control** (parâmetros que ativam comportamentos), **external** (dependência de partes externas), **common** (dependência de estado global) e **content** (uma parte modifica dados/fluxo interno de outra, mais forte) — e duas *categorias* qualitativas: acoplamento **apropriado** (você sabe que existe e deveria existir) vs. **não apropriado** (não sabe que existe, ou sabe e não deveria).

Sobre medição, apresenta as métricas de [[wiki/entities/uncle-bob|Robert C. Martin]]: acoplamento **aferente** (Ca, conexões que entram) e **eferente** (Ce, conexões que saem), abstração `A = ma/(ma+mc)`, instabilidade `I = Ce/(Ca+Ce)` e distância da sequência principal `D = |A + I − 1|`, além das duas regiões-armadilha do gráfico A×I — a **zona de dor** (concreto e rígido demais → frágil) e a **zona de inutilidade** (abstrato demais → ninguém usa). A página [[wiki/concepts/metricas-de-acoplamento]] consolida essas fórmulas e sua interpretação.

## Dependência Escondida: a Forma Mais Difícil de Diagnosticar

[[wiki/sources/anti-corruption-layer-facade-adapter-sistema-legado]] distingue dependência forte *explícita* (chamada direta a outro componente, fácil de rastrear no código) de dependência **escondida**: uma chamada cuja URL/alvo vem de uma configuração externa ao código — banco de dados, arquivo de config, variável de ambiente — ou, em linguagens com reflection (.NET, Java), um *linkage* entre componentes montado em tempo de execução. Esse tipo de acoplamento não aparece como `import` ou chamada estática, então nenhuma leitura do código-fonte revela a dependência — ela só se manifesta quando a configuração muda e algo quebra em produção. Entre sistema novo e sistema legado, essa dependência forte (explícita ou escondida) é o problema central que o [[wiki/concepts/anti-corruption-layer]] existe para resolver.

## Relações

- [[metricas-de-acoplamento]] — como medir acoplamento por componente: aferente/eferente, abstração, instabilidade, distância da sequência principal
- [[abstracao]] — abstração é o mecanismo que permite baixo acoplamento entre módulos
- [[single-responsibility]] — SRP é a diretriz que orienta como separar responsabilidades
- [[coesao]] — conceito complementar: coesão alta dentro de um módulo + acoplamento baixo entre módulos é o alvo
- [[efeito-colateral]] — funções com efeitos colaterais ocultos aumentam o acoplamento implícito

## Acoplamento entre Times via Modelos Duplicados por Contexto

[[wiki/sources/bounded-context-contextos-delimitados-bernardo-lobato]]: duas classes "Produto" (Vendas e Suporte) em vez de uma compartilhada evitam acoplar o contexto de suporte a funcionalidades de vendas; em sistemas com muitos times, isso reduz o acoplamento entre módulos/times. Trade-off (inferência, não discutido na fonte): a duplicação exige tradução/sincronização entre modelos. Ver [[wiki/concepts/bounded-context]].

## Acoplamento Síncrono vs. Assíncrono

Em [[wiki/sources/comunicacao-assincrona-arquiteturas-distribuidas-bernardo-lobato]]: [[wiki/concepts/comunicacao-sincrona]] gera acoplamento forte (mudança ou lentidão em um serviço afeta o outro; exemplo: serviço de autenticação), enquanto [[wiki/concepts/comunicacao-assincrona]] o enfraquece, sobretudo no eixo temporal ([[wiki/concepts/temporal-coupling]]).

## Acoplamento síncrono entre serviços: monolito distribuído

Ver [[wiki/concepts/monolito-distribuido]]: dependências externas síncronas acoplam disponibilidade. [[wiki/sources/rabbitmq-como-funciona-producer-exchange-fila-consumer-simulador]]

## Dependência segundo Ousterhout: reduzir e tornar óbvia

[[wiki/sources/filosofia-do-design-de-software-cap-02-natureza-da-complexidade]] define dependência como código que não pode ser compreendido e modificado isoladamente, e a põe ao lado da obscuridade como uma das duas causas da complexidade ([[wiki/concepts/causas-de-complexidade-ousterhout]]). Ponto que esta página ainda não tinha: dependência não pode ser zerada, só **reduzida e tornada óbvia**. Na Figura 2.1, a variável central `bannerBg` troca uma dependência entre todas as páginas, difícil de gerenciar, por outra que se acha com busca e que o compilador verifica. É um critério de qualidade para o acoplamento que sobra, além do critério de quantidade.

## Vazamento de informação: acoplamento sem import (Ousterhout, cap. 5)

[[wiki/sources/filosofia-do-design-de-software-cap-05-ocultacao-de-informacao-e-vazamento]] descreve um acoplamento que nenhuma ferramenta de dependência detecta: duas classes que conhecem o mesmo formato de arquivo, uma lendo e outra escrevendo, sem que uma importe a outra. Mudar o formato exige mudar as duas. O livro chama de vazamento "pela porta dos fundos" e o acha pior que o vazamento pela interface, porque não é óbvio. As saídas são fundir as classes ou extrair o formato para uma classe nova de interface simples. Ver [[wiki/concepts/ocultamento-de-informacao]].

## API especializada amarra as camadas (Ousterhout, cap. 6)

[[wiki/sources/filosofia-do-design-de-software-cap-06-modulos-de-proposito-geral-sao-mais-profundos]]: quando a classe de texto ganha um método por recurso da UI, toda operação nova da UI exige mudar a classe de texto, e quem trabalha numa acaba trabalhando na outra. O autor diz que um dos objetivos do design de classes é permitir que cada uma seja desenvolvida de forma independente, e a abordagem especializada "amarrou" as duas (6.2). No desfazer, a mesma mistura gerou *callbacks* da classe de texto para a UI (6.7).

## Repasse cria dependência sem função (Ousterhout, cap. 7)

[[wiki/sources/filosofia-do-design-de-software-cap-07-camada-diferente-abstracao-diferente]]: um [[wiki/concepts/metodo-de-repasse]] amarra duas classes pela assinatura (se `TextArea.insertString` muda, `TextDocument.insertString` muda junto) sem acrescentar nada. A variável de passagem faz o mesmo com cada método intermediário da cadeia, que passa a conhecer um dado que não usa ([[wiki/concepts/objeto-de-contexto]]).

## Os quatro sintomas de design podre (Martin)

Em [[wiki/sources/arquitetura-limpa-otavio-lemos-aula-1-os-4-sintomas-de-um-sistema-podre]], rigidez, fragilidade e imobilidade são apresentadas como efeitos do acoplamento alto: a mudança se propaga em cascata, quebra módulos distantes e impede extrair uma parte para reusar. Ver [[wiki/concepts/sintomas-de-design-podre]].

## Atores acoplados num arquivo (Martin, cap. 7)

Pôr `calculatePay`, `reportHours` e `save` na mesma classe acopla CFO, COO e CTO: a mudança de um quebra o outro ([[wiki/concepts/duplicacao-acidental]]), e equipes diferentes geram merges no mesmo arquivo ([[wiki/sources/arquitetura-limpa-otavio-lemos-aula-12-single-responsibility-principle]]).

## Depender de mais do que se usa (aula 15 de Otávio Lemos)

Em [[wiki/sources/arquitetura-limpa-otavio-lemos-aula-15-interface-segregation-principle]]: depender de um módulo que contém mais do que você precisa acopla você a mudanças e falhas do que não usa: recompilações e redeploys no código, falhas transitivas na arquitetura (`S → F → D`). Ver [[wiki/concepts/interface-segregation-principle|ISP]].

## Acoplamento com o interior privado: mixins (Yegor Bugayenko)

Parente da *feature envy* acima: em [[wiki/sources/traits-e-mixins-nao-sao-oop-yegor-bugayenko]], o [[wiki/concepts/mixin-oop|mixin]] depende do nome e do formato de um atributo privado (`@title`) da classe que o inclui. Renomear o atributo quebra o módulo sem erro de compilação e sem import visível, a dependência escondida da seção acima. [[wiki/entities/yegor-bugayenko]] diz que esse acoplamento só produz código difícil de entender e manter.

## Baixo Acoplamento Como Definição de Cloud-Native

A Red Hat e a CNCF definem [[wiki/concepts/cloud-native]] pelo baixo acoplamento: serviços pequenos, independentes e "loosely coupled" ([[wiki/sources/entendendo-aplicacoes-cloud-native-red-hat]]). Aqui o termo vale entre serviços implantáveis, não entre classes: a independência que importa é poder lançar um sem o outro.

## Key sources

- [[wiki/sources/medindo-e-entendendo-acoplamento-matheus-castiglioni]] — taxonomia (6 tipos + 2 categorias) e as métricas de Uncle Bob (aferente/eferente, abstração A, instabilidade I, distância D, zonas de dor/inutilidade)
- [[wiki/sources/acoplamento-abstracao-estado]]
- [[wiki/sources/ports-and-adapters-codebase-para-ia]] — forte acoplamento em god class quebra três módulos por uma mudança
- [[wiki/sources/design-pattern-adapter]] — `new` de uma classe concreta de baixo nível (lib externa) dentro de uma classe de alto nível é a manifestação de acoplamento que o [[wiki/concepts/adapter-pattern]] resolve
- [[wiki/sources/underengineering-overengineering-mario-souto]] — exemplo real de login e criação de conta acoplados no mesmo arquivo; separação tratada como algo que se aprende na prática, não como regra fixa
- [[wiki/sources/7-habitos-programador-altamente-eficaz]] — analogia médica dos órgãos aplicada ao acoplamento: limites mal definidos entre componentes causam os mesmos sintomas que órgãos ferindo os limites uns dos outros
- [[wiki/sources/tres-estagios-de-acoplamento-observer-pattern-na-pratica]] — heurística "de quem é essa linha?"; três estágios de acoplamento exemplificados via refatoração de um jogo em JavaScript (misturado → Factory com chamada estática → Observer sem conhecimento estático)
- [[wiki/sources/quatro-tecnicas-ci-cd-gate-qualidade-codigo-ia-uncle-bob]] — dependency structure analysis como gate de CI: import circular, camadas invertidas, módulo de implementação acessando outro sem passar por módulo de API
- [[wiki/sources/9-code-smells-como-identificar-codigo-ruim]] — feature envy como acoplamento "content" atravessando classes; god object como acoplamento resolvido via composição
- [[wiki/sources/anti-corruption-layer-facade-adapter-sistema-legado]] — dependência forte entre sistema novo e legado; dependência escondida via configuração dinâmica ou reflection em runtime
- [[wiki/sources/classes-vs-estruturas-de-dados-uncle-bob]] — direção da dependência de arquivo-fonte como manifestação concreta de acoplamento: `switch` sobre união discriminada acopla quem chama a cada implementação (recompilação em cascata); polimorfismo com interface inverte essa direção ([[wiki/concepts/dependency-inversion-principle]])
- [[wiki/sources/bounded-context-contextos-delimitados-bernardo-lobato]] — modelos duplicados por contexto reduzem acoplamento entre times
- [[wiki/sources/comunicacao-assincrona-arquiteturas-distribuidas-bernardo-lobato]] — acoplamento forte na síncrona vs. fraco na assíncrona (exemplo de autenticação)
- [[wiki/sources/vertical-slice-organizar-codigo-por-funcionalidade-bernardo-lobato]] — autoacoplamento via domínio centralizado compartilhado e acoplamento entre slices; ver [[wiki/concepts/dominio-centralizado-vs-modelo-por-slice]] e [[wiki/concepts/acoplamento-entre-slices]]
- [[wiki/sources/filosofia-do-design-de-software-cap-02-natureza-da-complexidade]] — dependência como causa de complexidade; reduzir e tornar óbvia
- [[wiki/sources/arquitetura-limpa-otavio-lemos-aula-1-os-4-sintomas-de-um-sistema-podre]] — rigidez, fragilidade e imobilidade como efeitos do acoplamento
- [[wiki/sources/traits-e-mixins-nao-sao-oop-yegor-bugayenko]] — mixin acoplado a atributo privado da classe hospedeira

## Key sources (adição 2026-10-05)

- [[wiki/sources/tres-tipos-de-acoplamento-que-impedem-teste-unitario-andre-casciotti]] — Os três acoplamentos que mais impedem o teste unitário — `new` de infraestrutura, herança com tecnologia e métodos estáticos — estão em [[wiki/concepts/acoplamento-que-impede-teste-unitario]]; a distinção entre dependência desejável (runtime, domínio) e indesejável (infraestrutura) em [[wiki/concepts/acoplamento-desejavel-vs-indesejavel]].
- [[wiki/sources/rabbitmq-como-funciona-producer-exchange-fila-consumer-simulador]] — acoplamento de disponibilidade em microsserviços

## Key sources (adição 2026-10-06)

- [[wiki/sources/introducao-arquitetura-de-software-conceitos-decisoes-kiper-academy]] — acoplamento legítimo (regra de negócio) restrito ao status vs. acoplamento a detalhes internos. Ver [[wiki/concepts/acoplamento-de-negocio-vs-detalhe-interno]].
- [[wiki/sources/arquitetura-orientada-a-eventos-luiz-gago-faria-otavio-santana-eduardo-macris]] — acoplamento é sempre custo; comando é acoplamento direto, evento inverte a dependência ([[wiki/concepts/evento-vs-comando]])
- [[wiki/sources/filosofia-do-design-de-software-cap-05-ocultacao-de-informacao-e-vazamento]] — vazamento pela porta dos fundos como acoplamento sem dependência explícita
- [[wiki/sources/filosofia-do-design-de-software-cap-06-modulos-de-proposito-geral-sao-mais-profundos]] — API especializada amarra UI e classe de texto; *callbacks* do desfazer
- [[wiki/sources/filosofia-do-design-de-software-cap-07-camada-diferente-abstracao-diferente]] — repasse e variável de passagem como dependência sem ganho
- [[wiki/sources/desconstruindo-o-monolito-shopify]] — caso Shopify: impostos afetando frete, testes em cascata; associação entre componentes como violação
- [[wiki/sources/arquitetura-limpa-otavio-lemos-aula-12-single-responsibility-principle]]: aula 12: acoplamento entre atores numa classe
- [[wiki/sources/arquitetura-limpa-otavio-lemos-aula-15-interface-segregation-principle]]: aula 15: acoplamento a operações e features não usadas
- [[wiki/sources/entendendo-aplicacoes-cloud-native-red-hat]] — baixo acoplamento entre serviços como definição de cloud-native
