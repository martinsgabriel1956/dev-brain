---
type: concept
title: "TDD — Test-Driven Development"
aliases: ["test driven development", "red green refactor", "desenvolvimento guiado por testes"]
date_created: 2026-04-22
date_updated: 2026-12-03
source_count: 46
tags: [testes, tdd, design, red-green-refactor, qualidade, dora, emergent-design]
skill: tech-mentor-testing
status: stable
---

# TDD — Test-Driven Development

Prática onde o **teste é escrito antes do código de produção**. O benefício central não é cobertura — é **sentir o acoplamento antes de criá-lo**. Código difícil de testar é código com problemas de design.

## Ciclo obrigatório

```
RED → GREEN → REFACTOR → RED → GREEN → REFACTOR → ...
```

- **RED**: escreva um teste que falha — o comportamento ainda não existe (formalizado como [[wiki/sources/test-failure-xunitpatterns|test failure]]: resultado real diferente do esperado)
- **GREEN**: escreva o *mínimo* de código para o teste passar — sem over-engineering (formalizado como [[wiki/sources/test-success-xunitpatterns|test success]]: todos os resultados reais batem com os esperados)
- **REFACTOR**: melhore sem quebrar os testes

Sem o Refactor, TDD é apenas "testes primeiro" — acumula débito técnico com os testes.

## TDD não é sinônimo de test-first development

[[wiki/sources/test-driven-development-xunitpatterns]] (verbete de glossário de [[wiki/entities/gerard-meszaros]]) formaliza uma distinção que a wiki só tratava informalmente: **test-first development** é o termo genérico — só implica escrever o teste antes do código. **Test-driven development** é mais específico: implica também fazer o código de produção funcionar **um teste de cada vez**, característica batizada de [[wiki/concepts/emergent-design|emergent design]] — oposto formal de [[wiki/concepts/bduf|BDUF]] (Big Design, Up Front) — o design do sistema emerge incrementalmente de cada teste, em vez de ser definido antecipadamente. É a mesma ideia que a seção "As duas escolas" abaixo já descrevia informalmente para a escola London ("o design emerge das interfaces que o teste exige"), agora nomeada e com fonte primária. Ver também [[wiki/concepts/test-first-development]] e [[wiki/concepts/storytest-driven-development]] (termo relacionado citado pela mesma fonte, ainda sem definição própria na wiki).

[[wiki/sources/test-first-development-xunitpatterns]] fecha essa distinção com fonte primária dedicada ao próprio termo test-first (antes só inferido por contraste): confirma que test-first é o guarda-chuva genérico e acrescenta um dado novo — pode ser aplicado tanto no nível de unit test quanto de customer test, dependendo de quais testes o time escolhe automatizar. Ver [[wiki/concepts/test-first-development]].

[[wiki/sources/storytest-driven-development-xunitpatterns]] define, com fonte primária própria, o termo relacionado que TDD e test-first apenas citavam por contraste: **storytest-driven development (STDD)** é a variação do TDD que escreve customer tests antes da funcionalidade correspondente, garantindo que a integração das unidades produza um todo utilizável para o cliente — não só unidades corretas isoladamente. Termo cunhado por Joshua Kerievsky, como parte da metodologia "Industrial XP" (IXP). Ver [[wiki/concepts/storytest-driven-development]].

[[wiki/sources/refatoracao-pragmatic-programmer-martin-fowler-2a-edicao]] liga explicitamente a primeira das três dicas de Fowler para refatorar com segurança — nunca misturar adicionar funcionalidade com refatorar — ao mesmo ciclo RED-GREEN-REFACTOR: primeiro faz funcionar (RED → GREEN), depois refatora (REFACTOR), nunca as duas coisas ao mesmo tempo. Ver [[wiki/concepts/dois-chapeus-kent-beck]].

## Armadilha: testar implementação, não comportamento

```typescript
// ❌ Frágil — quebra se renomear método interno
it("should call calculateSubtotal", () => {
  const spy = jest.spyOn(order, "calculateSubtotal");
  order.totalWithDiscount(0.1);
  expect(spy).toHaveBeenCalled();
});

// ✅ Robusto — testa o resultado observável
it("should return correct total with 10% discount", () => {
  expect(order.totalWithDiscount(0.1)).toBe(225);
});
```

## As duas escolas

### Detroit (Inside-Out / Classicist)
Começa pelas unidades internas do domínio. Usa objetos reais, mocka apenas I/O externo real (DB, HTTP). Integração validada mais cedo nas unidades.

### London (Outside-In / Mockist)
Começa pelo comportamento externo. Mocka todos os colaboradores ainda não existentes — o design emerge das interfaces que o teste exige. Risco: mocks podem mascarar integração quebrada.

Essas duas escolas mapeiam quase diretamente para a distinção de Fowler entre [[unit-test-solitario-vs-sociavel|unit test solitário (London) e sociável (Detroit)]].

**[external]** O [[wiki/entities/jmock|JMock]] — framework de Mock Object catalogado em [[wiki/sources/jmock]] — foi criado por Steve Freeman, Nat Pryce e Joe Walnes; Freeman e Pryce são também os autores de *Growing Object-Oriented Software, Guided by Tests* (2009), o livro que formaliza a escola London/Mockist. Não é apenas um exemplo posterior da escola — é uma de suas ferramentas de origem. Essa ligação não está na fonte primária ingerida (o verbete do xUnitPatterns.com não cita autoria do JMock).

## Origem: do framework caseiro em Smalltalk ao JUnit

Antes do TDD ser formalizado, [[wiki/entities/kent-beck]] já construía frameworks de teste caseiros em Smalltalk para rodar testes rapidamente dentro do ciclo de edição — usados no projeto [[wiki/entities/c3-project|C3]], o "projeto de nascimento" da Extreme Programming. Em 1997, Beck e Erich Gamma ([[wiki/entities/gang-of-four|Gang of Four]]) criaram o [[wiki/entities/junit]] num voo para a OOPSLA — o framework que, segundo [[wiki/entities/martin-fowler]], foi essencial para sustentar o crescimento de XP e TDD na indústria, ao ser simples o suficiente para encorajar adoção em massa. Ver [[wiki/sources/xunit-martin-fowler]].

## Quando usar / evitar

**Use:** lógica de negócio com múltiplos caminhos, refatorando legado (testes antes de mudar qualquer linha), algoritmos com comportamento claro antes da implementação.

**Evite:** exploração de APIs desconhecidas (spike primeiro), protótipos descartáveis, UI visual, IaC.

## Ver também

- [[wiki/concepts/bdd]] — extensão do TDD para linguagem de negócio
- [[wiki/concepts/test-doubles]] — como isolar dependências no ciclo TDD (taxonomia e vocabulário SUT/DOC na fonte primária [[wiki/sources/test-double-xunitpatterns-meszaros]])
- [[wiki/concepts/piramide-de-testes]] — onde TDD vive na estratégia de testes
- [[testar-proprio-codigo]] — hábito relacionado

## TDD com IA

Na [[era-agentica]], TDD via IA é mais poderoso do que nunca — e mais necessário. A IA gera testes em volume rapidamente, mas tende a criar testes que apenas executam o código sem validar o comportamento real. TDD inverte esse problema: o teste é escrito primeiro (por você ou pela IA), e o código só existe para passar no teste.

Forçar TDD via [[harness-de-qualidade]]:
- Pipeline rejeita código sem cobertura de teste adequada
- [[teste-de-mutacao]] valida que os testes gerados pela IA realmente testam comportamento
- O ciclo red-green-refactor garante que o código é testável por design

> *"Manda a IA fazer TDD. Ela consegue fazer isso. Configura os linters com boas regras. Ela vai seguir."*

### Não deixe a IA deletar testes que falham

Padrão de falha comum: a IA implementa uma feature, o teste continua falhando, e em vez de corrigir o código ela deleta ou enfraquece o teste para "fazer passar". Isso precisa ser proibido explicitamente na instrução — ver [[gaming-de-testes-por-ia]].

### "Outrunning your headlights" — por que a IA precisa de TDD mais que o humano

[[wiki/sources/fundamentos-de-software-importam-mais-que-nunca-na-era-da-ia]] aplica um termo do Pragmatic Programmer ("outrunning your headlights" — dirigir mais rápido do que o alcance dos faróis permite enxergar) ao comportamento padrão de LLMs: mesmo com type-checking, acesso ao browser e testes automatizados disponíveis, a IA tende a gerar uma quantidade grande de código de uma vez, e só depois checa tipos ou roda testes — o oposto do ciclo RED-GREEN-REFACTOR. A taxa de feedback é o "limite de velocidade"; TDD força a IA a andar nesse limite, em passos pequenos e deliberados, em vez de acumular risco antes de qualquer verificação.

### TDD depende de módulos testáveis

A mesma fonte argumenta que testar é intrinsecamente difícil (decidir tamanho da unidade, o que mockar, quais comportamentos testar) e que **[[wiki/concepts/modulo-profundo|módulos profundos]]** — poucos módulos grandes com interface simples — são o que torna uma base de código genuinamente testável: a fronteira de teste é a própria interface do módulo, sem precisar mockar uma teia de dependências internas. Uma base de código cheia de módulos rasos gera testes flaky ou excessivamente mockados, prejudicando o próprio loop de feedback que o TDD depende.

## TDD não é o que atrasa a entrega

Contraintuitivamente, aplicar TDD não torna a entrega mais lenta — a pesquisa [[dora-metrics|DORA]] (*Accelerate*) mostra que equipes com melhores práticas de engenharia (incluindo testes automatizados como pré-condição para deploy contínuo) entregam com mais frequência e menor lead time, não menos. TDD é parte do que torna um sistema seguro de mudar rapidamente — sem ele, cada mudança exige validação manual, que é o gargalo real. Ver [[over-engineering]] para a discussão mais ampla dessa correlação.

## Testes Como Condição de Parada de um Loop Agêntico

[[wiki/sources/harness-engineering-voce-e-o-harness-nao-o-modelo]] observa que testes escritos antes do código não são só verificação — são a **condição de parada objetiva** que um [[wiki/concepts/loop-engineering|loop agêntico]] precisa para rodar sem supervisão ("roda até os testes passarem" só funciona se os testes já existirem antes do código). Quem já pratica TDD já satisfaz o pré-requisito do nível "goal-based" na escada de autonomia de loop do guia da Anthropic — falta só disparar o loop.

## Mapear entrada/processamento/saída antes do primeiro teste

O ciclo RED-GREEN-REFACTOR pressupõe saber o que testar primeiro — na prática, o passo que precede o RED é decompor a tarefa em casos discretos. [[wiki/concepts/mapear-entrada-processamento-saida]] descreve essa técnica: três campos-guia (entrada, processamento, saída) preenchidos progressivamente conforme a especificação e as regras de negócio ficam claras, combinados com sentenças dado/quando/então, cada uma virando diretamente um teste anotado antes de qualquer implementação. Complementado por [[wiki/concepts/setup-live-reload-debug-testes]] — live reload, `--inspect` e `node --test` integrados via `launch.json`, fazendo cada `Ctrl+S` rodar os testes com o debugger já conectado, sem sair do editor.

## 100% de cobertura não é o objetivo

Cobertura alta prova que uma linha foi executada, não que ela foi exercitada com os valores certos — não existe forma de testar (via TDD ou não) um bug que ninguém pensou em cobrir. Ver [[criterios-de-bom-teste]] para os cinco critérios (determinístico, conciso, relevante, compreensível, durável) usados para julgar se um teste feito sob TDD realmente vale o ciclo red-green-refactor.

## Importar Testes de uma Implementação de Referência como Oráculo

Quando a interface, o input e o output já são conhecidos por uma especificação externa (RFC, protocolo, formato de arquivo), é possível pular a etapa de escrever os testes do zero e **importar a suite de testes de uma implementação de referência já validada**. [[wiki/sources/algoritmo-decode-utf8-com-tdd]] faz isso ao copiar a suite de testes do pacote `unicode/utf8` da standard library de Go para validar uma implementação própria de decode UTF-8 — os testes cobrem edge cases (sequências de bytes inválidas, overlong encoding, surrogate pairs) que seriam difíceis de antecipar escrevendo do zero. Passar em toda a suite importada é evidência forte de que a implementação está correta e não apenas "parece funcionar" nos casos óbvios. É uma variação do ciclo clássico RED → GREEN → REFACTOR: a primeira rodada dos testes falha propositalmente (a função ainda nem existe), confirmando que os testes de fato exercitam o comportamento esperado antes de qualquer código de produção ser escrito.
## Expectativa que quebra é sinal de bug, não de teste errado

[[wiki/sources/os-3-estagios-de-maturidade-para-testar-codigo]] ilustra o princípio central do RED com um caso concreto de segurança: um teste espera `403` para uma rota sensível de migrations acessada por usuário anônimo, mas o código retorna `200`. A expectativa está certa — o código é que está exposto, sem nenhum middleware de autorização no handler. A fonte estende o mesmo raciocínio à fase de manutenção: meses depois, uma alteração não relacionada (permissão liberada por engano em outro arquivo) faz o mesmo teste voltar a falhar sozinho, em modo watch, pegando a regressão sem qualquer verificação manual — o mesmo teste escrito uma vez continua funcionando como especificação executável indefinidamente. Ver [[wiki/concepts/tres-estagios-maturidade-testes]] para o enquadramento de "teste automatizado com watch mode" como estágio mais maduro de validação de código, depois de clicar manualmente na UI e de usar um cliente HTTP dedicado (Postman).

## TDD como Prevenção de Dívida Técnica

[[wiki/sources/tech-debt-guia-completo-gestao-metricas]] enquadra TDD não como técnica de gestão de dívida técnica já existente, mas como **prevenção** — é difícil escrever lógica confusa e mal desenhada quando é preciso primeiro passar num teste limpo e simples (fase GREEN). Nesse enquadramento, a fase de REFACTOR do ciclo é onde a [[wiki/concepts/boy-scout-rule]] acontece de forma estruturada e obrigatória, em vez de depender da disciplina individual do dev de limpar o código depois. Ver [[wiki/concepts/tech-debt-como-ferramenta]] para as outras práticas de prevenção citadas na mesma fonte (pair programming, CI/CD com quality gates).

## Need-Driven Development: o nome formal da escola London/Outside-In

[[wiki/sources/need-driven-development-xunitpatterns]] nomeia, com fonte primária isolada, o processo que a seção "As duas escolas" acima já descrevia informalmente para a escola London: **need-driven development**. É a mesma prática — código escrito de fora para dentro, todo código dependente substituído por [[wiki/concepts/test-doubles|Mock Objects]] que verificam as [[wiki/concepts/indirect-input-output|indirect outputs]] esperadas do código sendo escrito —, agora com definição oficial do catálogo de Meszaros em vez de apenas inferida por contraste com Detroit School. A fonte acrescenta uma justificativa explícita para o processo: garantir que as responsabilidades de cada unidade sejam bem compreendidas *antes* de serem codificadas, evidenciadas tanto por unit tests quanto por exemplos de uso real. A camada mais externa do software fecha o processo usando [[wiki/concepts/storytest-driven-development]], com exemplos de uso por clientes reais somados aos [[wiki/sources/customer-test-xunitpatterns|customer tests]] — citando **Service Facade** [CJ2EEP] como exemplo concreto de interface acionada por um cliente real.

## TDD Verdadeiro como Solução Nomeada para Frequent Debugging

[[wiki/sources/frequent-debugging-xunitpatterns]] cita explicitamente **test-driven development verdadeiro** (não apenas test-first) como "a melhor forma de evitar as circunstâncias que levam a *Frequent Debugging*" — o smell de precisar de depurador manual ou prints para entender a maioria das falhas de teste, sintoma de falta de **Defect Localization**. A fonte recomenda combinar TDD com [[wiki/concepts/storytest-driven-development|storytest-driven development]] para cobrir também a camada de component test, não só unit test — ver [[wiki/concepts/frequent-debugging]].

## RSpec e a nova geração de membros do xUnit

[[wiki/sources/rspec-xunitpatterns]] enquadra o [[wiki/entities/rspec|RSpec]] como um dos primeiros de uma nova geração de membros da família xUnit criados especificamente para tornar os testes de TDD mais úteis como especificação ("Tests as Specification"): troca todo o vocabulário de "teste" por vocabulário de especificação — fixture→[[wiki/sources/test-context-xunitpatterns|context]], Test Method→specify, assert→should. [[wiki/entities/jbehave|JBehave]] é citado como o equivalente Java. Ver [[wiki/concepts/bdd]] para a hipótese (não confirmada por esta fonte) de que esse vocabulário antecede o de BDD.

## TDD Guia Design de Código, Não Arquitetura — Visão de Dois Praticantes

[[wiki/sources/filosofia-design-software-podcast-eduardo-matos-otavio-santana-mauricio-linhares]] discute a citação de [[wiki/entities/dhh|DHH]] "TDD is dead" ("the units of development should be abstractions, not features... don't create the abstraction in pieces over time; design it all at once", já registrada em [[wiki/entities/john-ousterhout]] como parte do Cap. 19 do livro) e chega a uma posição própria, convergente mas argumentada diferente: [[wiki/entities/mauricio-linhares|Maurício Linhares]] usa o teste como "primeiro usuário" do código — a facilidade ou dificuldade de testar valida se o design imaginado funciona —, mas restringe essa prática a backend/testes unitários, não a interfaces. [[wiki/entities/otavio-santana|Otávio Santana]] combina TDD com linguagem ubíqua de DDD para checar alinhamento com o negócio, mas hoje não pratica TDD estrito: escreve o teste, corrige bugs reproduzindo-os em teste primeiro, e trata testes majoritariamente como ferramenta de regressão, não de design.

Ambos insistem numa distinção que DHH, na leitura deles, mistura: **design de código** (nível de método/classe, onde o teste unitário atua e pode legitimamente influenciar a modelagem) é diferente de **arquitetura** (estrutura da aplicação inteira) — teste unitário não consegue guiar decisões arquiteturais, só pode, no máximo, *sinalizar* que a arquitetura está complicando demais o design (exemplo citado: a quantidade de configuração/anotação que certas convenções do Spring exigem só para tornar uma classe testável).

## Crítica ao TDD: o grão do teste unitário

[[wiki/sources/como-ser-otimo-programador-sem-usar-o-cerebro]] apresenta um relato anedótico de desencanto com TDD dogmático ([[wiki/concepts/dogmatismo-em-metodologias]]) e uma crítica específica: o problema não é saber a especificação, mas testar pequenos métodos cujo design ainda não existe, gerando testes reescritos. Proposta: testar a **classe** como menor unidade ([[wiki/concepts/classe-como-unidade-de-teste]]). Posição opinativa, sem evidência empírica.

## Comentários primeiro (Ousterhout) × TDD

[[wiki/sources/filosofia-do-design-de-software-cap-15-escreva-os-comentarios-primeiro]] propõe escrever o comentário de interface e a assinatura antes do corpo do método. Parece test-first (especificação antes do código), mas a direção é oposta à do TDD: no cap. 15, a abstração inteira é desenhada e iterada antes da implementação; no TDD, o design emerge um teste de cada vez ([[wiki/concepts/emergent-design]]). No cap. 19, resumido em [[wiki/sources/filosofia-do-design-de-software-livro-completo]], Ousterhout chama o TDD de tático justamente por isso. A comparação é da wiki; o cap. 15 não fala de TDD.

## Ousterhout em primeira mão: TDD é tático; bug fix é a exceção (cap. 19)

A 19.4 de [[wiki/sources/filosofia-do-design-de-software-cap-19-tendencias-de-software]] confirma o resumo citado acima: Ousterhout defende testes unitários mas não TDD, que "concentra a atenção em fazer funcionalidades específicas funcionarem, em vez de encontrar o melhor design" e não tem "um momento óbvio para pensar no design". A descrição dele para no green ("quando todos os testes passam, a classe está concluída") e ignora a etapa *refactor* do ciclo, que é esse momento; ver Contradições na source. A exceção é a correção de bug: escrever antes o teste que falha prova que o teste aciona o bug ([[wiki/concepts/provar-que-corrigiu]]).

**Atribuição.** Na seção "TDD Guia Design de Código, Não Arquitetura", a frase "the units of development should be abstractions, not features... design it all at once" é de Ousterhout (19.2 e 19.4), não de [[wiki/entities/dhh]]; o "TDD is dead" de DHH é uma crítica separada. Ver [[wiki/concepts/incrementos-como-abstracoes]].

## Key Sources

- [[wiki/sources/tdd]]
- [[wiki/sources/filosofia-design-software-podcast-eduardo-matos-otavio-santana-mauricio-linhares]] — debate sobre TDD guiar design de código vs. arquitetura, distinção não feita explicitamente por DHH; teste como ferramenta de regressão predominante para Otávio Santana
- [[wiki/sources/conteudo-tecnico-ia-robustez-sistemas]]
- [[wiki/sources/conteudo-tecnico-ia-hype-sistemas-robustos]]
- [[wiki/sources/tdd-sdd-bdd-era-ia]]
- [[wiki/sources/integration-test-martin-fowler]]
- [[wiki/sources/fundamentos-de-software-importam-mais-que-nunca-na-era-da-ia]]
- [[wiki/sources/como-evitar-over-engineering-david-farley]]
- [[wiki/sources/teste-unitario-integracao-e2e-opiniao]] — cobertura alta ≠ ausência de bugs
- [[wiki/sources/xunit-martin-fowler]] — origem histórica do JUnit e da família Xunit
- [[wiki/sources/3-pilares-testes-automatizados-produtividade]] — decomposição de tarefa em entrada/processamento/saída como passo pré-RED; setup de live reload/debug/testes integrados via `node --test` + `--inspect` + `launch.json`
- [[wiki/sources/algoritmo-decode-utf8-com-tdd]] — importar a suite de testes de uma implementação de referência (stdlib de Go) como oráculo de corretude
- [[wiki/sources/os-3-estagios-de-maturidade-para-testar-codigo]] — expectativa que quebra expõe bug de autorização real; teste como rede de segurança contra regressão futura não relacionada
- [[wiki/sources/test-failure-xunitpatterns]] — verbete de glossário do xUnitPatterns.com (Meszaros) que formaliza, com fonte primária, o próprio termo por trás da fase RED: resultado real diferente do esperado
- [[wiki/sources/test-success-xunitpatterns]] — par simétrico: formaliza o próprio termo por trás da fase GREEN — todos os resultados reais batem com os esperados
- [[wiki/sources/test-error-xunitpatterns]] — terceiro termo do trio: não mapeia limpo para RED nem GREEN — é a interrupção do mecanismo de execução que impede o ciclo de sequer chegar a um veredito
- [[wiki/sources/refatoracao-pragmatic-programmer-martin-fowler-2a-edicao]] — liga a regra "não misturar feature e refatoração" de Fowler ao ciclo RED-GREEN-REFACTOR
- [[wiki/sources/harness-engineering-voce-e-o-harness-nao-o-modelo]] — testes escritos antes do código como condição de parada objetiva de um loop agêntico goal-based
- [[wiki/sources/depended-on-component-doc-xunitpatterns]] — fonte primária isolada do termo DOC, o componente que se isola ao escrever testes unitários no ciclo TDD
- [[wiki/sources/control-point-xunitpatterns]] — fonte primária isolada do termo control point: fixture setup/teardown e exercise SUT, as fases centrais do ciclo TDD, são usos concretos desse mecanismo
- [[wiki/sources/fixture-setup-xunitpatterns]] — fonte primária isolada do termo fixture setup: a fase que estabelece as precondições ("before" picture) antes do SUT poder ser exercitado; distingue a fase (fixture setup) do seu produto (test fixture/test context)
- [[wiki/sources/tech-debt-guia-completo-gestao-metricas]] — TDD como prática de prevenção de dívida técnica, não gestão; fase REFACTOR do ciclo como Boy Scout Rule estruturada
- [[wiki/sources/test-double-xunitpatterns-meszaros]] — fonte primária dos doubles usados para isolar dependências no ciclo
- [[wiki/sources/c3-martin-fowler]] — história do projeto [[wiki/entities/c3-project|C3]], onde as práticas da [[wiki/concepts/extreme-programming|Extreme Programming]] (incluindo o TDD) foram consolidadas pela primeira vez em 1996
- [[wiki/sources/very-low-defect-project-martin-fowler]] — times de XP disciplinados chegando a menos de um bug/mês; fonte não detalha causalidade prática-a-prática, mas ver [[wiki/concepts/very-low-defect-project]]
- [[wiki/sources/test-fixture-xunitpatterns]] — fonte primária isolada do termo test fixture/test context: configurar o fixture é a primeira fase do Four-Phase Test, precondição para o SUT ser exercitado no ciclo RED-GREEN-REFACTOR
- [[wiki/sources/test-context-xunitpatterns]] — fonte primária isolada do próprio termo test context, com exemplo de código do Four-Phase Test e o dado de que o RSpec o nomeia "context"
- [[wiki/sources/jmock]] — verbete de "Tools" do xUnitPatterns.com; JMock não é citado como ferramenta da escola London/Mockist pela fonte primária, mas é [external] historicamente a origem dela via Freeman/Pryce
- [[wiki/sources/test-driven-development-xunitpatterns]] — verbete de glossário isolando a definição formal do próprio termo "test-driven development": distingue TDD de test-first development e cunha o termo [[wiki/concepts/emergent-design|emergent design]]
- [[wiki/sources/emergent-design-xunitpatterns]] — fonte primária dedicada ao próprio termo emergent design: oposto formal de [[wiki/concepts/bduf|BDUF]] (Big Design, Up Front), o mecanismo pelo qual o design emerge é justamente o ciclo RED-GREEN-REFACTOR "um teste de cada vez"
- [[wiki/sources/storytest-driven-development-xunitpatterns]] — fonte primária isolada do termo storytest-driven development (STDD): variação do TDD focada em customer tests, cunhada por Joshua Kerievsky (Industrial XP)
- [[wiki/sources/rspec-xunitpatterns]] — fonte primária dedicada ao framework RSpec: nova geração de membros do xUnit para "Tests as Specification", com mapeamento completo de vocabulário (fixture/context, Test Method/specify, assert/should) e JBehave como equivalente Java
- [[wiki/sources/need-driven-development-xunitpatterns]] — fonte primária isolada do termo need-driven development: nomeia formalmente o processo outside-in/London School (código de fora para dentro, todo código dependente substituído por Mock Object verificando indirect outputs), até então só descrito informalmente na seção "As duas escolas"
- [[wiki/sources/frequent-debugging-xunitpatterns]] — TDD verdadeiro (combinado com storytest-driven development) citado como solução central para o test smell Frequent Debugging, causado por falta de Defect Localization
- [[wiki/sources/test-driven-bug-fixing-xunitpatterns]] — fonte primária isolada da extensão do TDD para correção de bugs: escrever o unit test que reproduz o defeito antes de depurar e corrigir
- [[wiki/sources/design-by-contract-video]] — DbC como técnica complementar de corretude, ao lado de testes ([[wiki/concepts/design-by-contract]])
- [[wiki/sources/como-ser-otimo-programador-sem-usar-o-cerebro]] — crítica opinativa ao TDD em nível de método; classe como unidade

## No JavaScript Ninja, semana 33 (Fernando Daciuk)

O curso apresenta o TDD com o [[wiki/entities/mocha|Mocha]] e o [[wiki/entities/chai|Chai]] sobre uma função `sum`. Em [[wiki/sources/javascript-ninja-testes-introducao-ao-tdd]], a regra estrita: "nenhum tipo de código sem ele ter um teste por trás", e o módulo definido antes do primeiro teste. Em [[wiki/sources/javascript-ninja-escrevendo-os-primeiros-testes]], o primeiro ciclo: teste vermelho, `module.exports = function () {}` como *baby step*, e o refactor ("podemos chamar de Blue") sem funcionalidade nova. Em [[wiki/sources/javascript-ninja-red-green-blue]], `return 10` passa o teste de 1 e 9, e o teste de 2 e 3 força `num1 + num2`: são o *Fake It* e a *Triangulation* de [[wiki/entities/kent-beck|Kent Beck]] `[external]`, sem esses nomes. Em [[wiki/sources/javascript-ninja-escrevendo-mais-testes]], "o teste, ele deve refletir exatamente aquilo que o módulo faz". Duas ressalvas da ingestão: os erros são devolvidos (`return new Error`) em vez de lançados, e o "formato TDD" do vídeo 05 é o estilo `assert` do Chai, não a prática.

## Key sources (adição 2026-10-14)

- [[wiki/sources/como-sair-do-ciclo-de-bugs-e-retrabalho-andre-casciotti]] — teste unitário como prova de correção e detector de mudança de entrada/saída em bugs, sem exigir cobertura total ([[wiki/concepts/provar-que-corrigiu]], [[wiki/concepts/analise-de-impacto-da-correcao]])
- [[wiki/sources/filosofia-do-design-de-software-cap-15-escreva-os-comentarios-primeiro]] — comentários de interface antes do código como contraponto ao design emergente do TDD (comparação da wiki)
- [[wiki/sources/arquitetura-limpa-otavio-lemos-aula-7-programacao-estruturada]]: testes como falsificação: mostram a presença de bugs, não a ausência
- [[wiki/sources/arquitetura-limpa-otavio-lemos-aula-8-dubles-de-teste]]: dublês e verificação de estado × comportamento
- [[wiki/sources/filosofia-do-design-de-software-cap-19-tendencias-de-software]] — 19.4: TDD como tática pura em primeira mão; teste antes na correção de bug
- [[wiki/sources/javascript-ninja-testes-introducao-ao-tdd]]: JavaScript Ninja, semana 33, vídeo 01: introdução ao TDD; Mocha, describe e it
- [[wiki/sources/javascript-ninja-escrevendo-os-primeiros-testes]]: JavaScript Ninja, semana 33, vídeo 02: Chai, --save-dev, primeiro ciclo red-green-refactor
- [[wiki/sources/javascript-ninja-red-green-blue]]: JavaScript Ninja, semana 33, vídeo 03: baby steps (return 10), testes de erro com return new Error
- [[wiki/sources/javascript-ninja-escrevendo-mais-testes]]: JavaScript Ninja, semana 33, vídeo 04: isNumber com toString.call, refactor, testes como documentação
