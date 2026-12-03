---
type: concept
title: "Pirâmide de Testes"
aliases: ["test pyramid", "ice cream cone", "testing trophy", "estratégia de testes"]
date_created: 2026-04-22
date_updated: 2026-12-03
source_count: 20
tags: [testes, pirâmide, estratégia, unitário, integração, e2e, projetos-novos]
skill: tech-mentor-testing
status: stable
---

# Pirâmide de Testes

Modelo que define **quantos testes ter em cada nível e por quê**. Quanto mais alto na pirâmide, mais lento, caro e frágil o teste.

```
           /\
          /E2E\          Poucos — happy paths críticos
         /______\
        /        \
       /Integração \     Moderados — contratos e I/O
      /______________\
     /                \
    /    Unitários     \ Muitos — lógica de negócio isolada
   /____________________\
```

## As Três Camadas

| Camada | Velocidade | Flakiness | O que valida |
|---|---|---|---|
| Unitário | ~ms | Quase zero | Lógica isolada |
| Integração | ~segundos | Baixo | Contratos com I/O real |
| E2E | ~10-30s | Alto | Fluxo do usuário |

**Blind spots de cada camada:**
- Unitário sem integração → lógica correta, SQL errado
- Integração sem unitário → edge cases do domínio descobertos tarde
- E2E sem as outras → não sabe *por quê* falhou

## Exemplos

**Unitário:**
```typescript
describe("Order", () => {
  it("should not allow discount above 50%", () => {
    const order = new Order({ items: [{ price: 100, quantity: 1 }] });
    expect(() => order.applyDiscount(0.6)).toThrow("Discount cannot exceed 50%");
  });
});
```

**Integração (banco real):**
```typescript
it("should persist order and return id", async () => {
  const result = await orderRepository.create({
    customerId: "c-123",
    items: [{ productId: "p-1", quantity: 2, price: 50 }]
  });
  const saved = await db("orders").where({ id: result.id }).first();
  expect(saved.status).toBe("pending");
});
```

**E2E (Playwright):**
```typescript
test("user can complete checkout", async ({ page }) => {
  await page.goto("/cart");
  await page.click('[data-testid="checkout-btn"]');
  await page.fill('[name="card-number"]', "4111111111111111");
  await page.click('[data-testid="pay-btn"]');
  await expect(page.locator(".order-confirmation")).toBeVisible();
});
```

## Anti-pattern: Ice Cream Cone

Inverter a pirâmide — maioria de E2E, poucos unitários. Suite lenta, flaky, sem confiança, feedback loop de horas.

## Variante: Testing Trophy (Kent C. Dodds)

Para sistemas com muito I/O e lógica de domínio rasa (Next.js, CRUD APIs), o centro de gravidade sobe para integração:

```
    /E2E\
   /------\
  / Integr \  ← centro de gravidade
 /----------\
/ Unitários  \
/____________\
   Static      ← TypeScript + ESLint + Zod = testes "gratuitos"
```

## E2E no CI

```yaml
- unit         # roda em segundos, bloqueia PR
- integration  # roda em <2min, bloqueia PR
- e2e          # roda em staging, bloqueia DEPLOY — não PR
```

E2E não bloqueia merge de PR — é lento demais. Bloqueia o **deploy para produção**.

## Testes Desde o Dia 1 de um Projeto Novo

Parte do [[wiki/concepts/checklist-primeiro-dia-projeto]]: configurar testes unitário e e2e na pipeline de CI **antes mesmo de existir qualquer funcionalidade real** — no ecossistema JS, um par comum é Vitest (unitário) + Cypress (e2e). Ter isso rodando desde cedo bloqueando merge garante que a base da pirâmide já existe quando a primeira feature real chega, em vez de virar dívida técnica para "depois".

## A camada de "Integração" tem duas variantes

[[teste-de-integracao-estreito-vs-amplo|Martin Fowler]] separa a camada de integração em duas práticas que a pirâmide costuma tratar como uma só:
- **estreita** — testa só a fatia de código que fala com um serviço externo, contra um double; roda quase na velocidade de um unitário e pode ficar no mesmo estágio deles no CI;
- **ampla** — ativa serviços reais; mais próxima do E2E em custo e fragilidade.

Isso explica por que times diferentes descrevem a "camada do meio" da pirâmide com expectativas de velocidade tão distintas.

## Não é bem uma pirâmide — é alocação de recursos

Uma leitura mais opinativa da pirâmide: a proporção "certa" entre camadas não é uma regra fixa, é um problema de **alocação de recursos**. Recursos de dev-time e infraestrutura não são infinitos; cada teste E2E a mais é uma semana que não foi gasta em outra coisa. As perguntas que decidem quanto investir em cada camada: qual custo você quer prevenir, qual erro não pode acontecer, quanto tempo seria poupado garantindo que um bug não volta após merge.

Dois contextos que empurram o balanço para fora da pirâmide "padrão":
- **Código legado sem dono conhecido:** aqui o valor de E2E é desproporcionalmente alto — um teste que cobre "usuário clicou, fez X, resultou em Y" dá liberdade para refatorar um monolito espaguete com confiança, mesmo sem entender o código por dentro.
- **Startup em pivot constante, mudando UI/fluxo com frequência:** aqui o valor de E2E cai — a UI muda rápido demais para os testes serem duráveis, e o custo não se justifica sem uma base de clientes que dependa da estabilidade.

Nessa leitura, o teste de maior valor por unidade de custo tende a ser um teste de integração que exercita uma regra de negócio de ponta a ponta — ex.: `POST /users` seguido de `GET /users/:id` confirmando que o dado persistiu — sem precisar da fragilidade e do custo de um E2E completo. Ver [[criterios-de-bom-teste]] para os critérios usados para julgar se um teste especifico vale o investimento.

## Base da pirâmide como pré-requisito de refatoração segura

[[wiki/concepts/refatoracao]] recorre explicitamente à base da pirâmide (unitário + integração estreita) como a rede de segurança para refatorar sem quebrar comportamento — E2E é citado como custoso e lento demais para o ciclo curto de refatorar em passos pequenos. Se a funcionalidade a ser refatorada não tem testes, a recomendação é escrevê-los primeiro, só para aquele escopo, antes de mexer na estrutura.

## Ver também

- [[wiki/concepts/tdd]] — prática que preenche a base da pirâmide
- [[wiki/concepts/contract-testing]] — camada entre integração e E2E em microsserviços
- [[wiki/concepts/test-doubles]] — como isolar dependências nos unitários (fonte primária: [[wiki/sources/test-double-xunitpatterns-meszaros]])
- [[testar-proprio-codigo]] — hábito de cobrir além do happy path
- [[teste-de-integracao-estreito-vs-amplo]] — a camada "Integração" desta pirâmide se divide em estreita e ampla
- [[criterios-de-bom-teste]] — determinístico, conciso, relevante, compreensível, durável

## E2E como Critério de Aceite em Loops Agênticos Longos

[[wiki/sources/loop-engineering-niveis-dev-loop-jogo-mmo]] relata um caso onde remover testes E2E (Playwright) da suíte — em favor de só integração/unidade, por questão de velocidade — fez erros se acumularem sem detecção ao longo de um [[wiki/concepts/loop-engineering|loop criador]] rodando autonomamente (jogo com muitas variáveis de estado). A correção não foi voltar à base ampla de sempre: manter os testes E2E como critério de entrega de cada fase do loop, mas sem persisti-los/acumulá-los — cada fase precisa rodar o Playwright ao vivo e provar a jornada ponta a ponta antes de ser considerada concluída. Caso concreto de tensão entre velocidade de feedback (favorece a base da pirâmide) e detecção de regressão em sistemas com muitas variáveis (favorece o topo).

## Testes Como Requisito Crescente de Pleno, Não Só de Processo

[[wiki/sources/o-que-esperam-de-pleno-2026-revisao]] traz o mesmo racional de "testes como seguro contra IA" (já registrado via [[wiki/sources/roadmap-dev-senior-2026]]) sob a ótica de progressão de carreira: revisitando uma lista própria de 4 anos atrás sobre requisitos de pleno, o autor reclassifica testes automatizados como um dos únicos itens que **ficaram mais importantes** (não apenas mantidos) — junto de tooling avançado. Relato de primeira pessoa: escreve mais testes hoje do que em qualquer momento anterior da carreira, e delega cada vez menos a escrita autônoma de testes à própria IA, preferindo planejar quais testes escrever e como rodá-los no CI.

## O topo da pirâmide tem nome formal: customer test

Fonte primária isolada: [[wiki/sources/customer-test-xunitpatterns]] (verbete de glossário de Gerard Meszaros). O topo da pirâmide — E2E/aceitação — corresponde ao que o glossário xUnitPatterns.com chama de **customer test**: teste da funcionalidade *visível* do sistema, com o SUT sendo a aplicação inteira ou um módulo funcional de ponta a ponta. A fonte acrescenta um critério que a pirâmide, por si só, não formaliza: um customer test deveria ser **independente das decisões de design internas ao SUT** — o mesmo conjunto de testes de aceitação deveria valer não importa como o sistema é construído por dentro, ainda que a arquitetura de alto nível possa mudar *como* o teste interage com o SUT (ex.: via UI vs. via API).

## Test-first pode operar no nível de customer test, não só de unit test

Fonte primária: [[wiki/sources/test-first-development-xunitpatterns]] (verbete de glossário de Gerard Meszaros). O verbete de [[wiki/concepts/test-first-development]] esclarece que a prática de escrever o teste antes do código de produção não é exclusiva da base da pirâmide (unit test) — pode ser aplicada também no topo, no nível de customer test, dependendo de quais testes o time escolhe automatizar. Isso é exatamente a definição de [[wiki/concepts/storytest-driven-development]] — confirmado por [[wiki/sources/storytest-driven-development-xunitpatterns]], que fecha essa relação antes só suspeita.

## Teste de API vendido como "unitário" para iniciantes

[[wiki/entities/matheus-leandro-ferreira]] recomenda ao iniciante começar com teste manual e evoluir para automatizado, "principalmente os testes unitários". Mas a demo dele é um teste de API com `@SpringBootTest` e [[wiki/entities/rest-assured]], que sobe a aplicação, faz HTTP real e grava no H2. Pela pirâmide, isso é integração ou API, não unitário. A confusão de nomenclatura é comum em material para iniciante.

## Unitário × sistema segundo Ousterhout (cap. 19)

A 19.3 de [[wiki/sources/filosofia-do-design-de-software-cap-19-tendencias-de-software]] divide em dois tipos: unitários (pequenos, de um trecho de método, isolados, rodados com cobertura, escritos pelo desenvolvedor) e de sistema ou integração (aplicação inteira em condições de produção, mais escritos por QA). Para ele os unitários valem mais: dão mais cobertura e por isso acham mais bugs, e sustentam a refatoração. A afirmação é sem dado e não considera os bugs de integração que o *testing trophy* acima prioriza.

## Key Sources

- [[wiki/sources/piramide-de-testes]]
- [[wiki/sources/test-first-development-xunitpatterns]] — fonte primária: test-first development pode ser aplicado no nível de customer test (topo), não só unit test (base)
- [[wiki/sources/storytest-driven-development-xunitpatterns]] — fonte primária: STDD é a prática de test-first no nível de customer test (topo da pirâmide), garantindo que a integração das unidades produza um todo utilizável
- [[wiki/sources/customer-test-xunitpatterns]] — fonte primária isolada do termo "customer test": nome formal do topo da pirâmide, com o critério de independência das decisões de design do SUT
- [[wiki/sources/o-que-esperam-de-pleno-2026-revisao]] — testes automatizados reclassificados como requisito que ficou mais importante (não só mantido) na progressão de pleno, junto de tooling avançado
- [[wiki/sources/roadmap-dev-senior-2026]] — testes como seguro contra decisões ruins da IA (pilar 5)
- [[wiki/sources/o-que-e-refatoracao-quando-usar]] — base da pirâmide como pré-requisito de segurança para refatorar
- [[wiki/sources/loop-engineering-niveis-dev-loop-jogo-mmo]] — E2E como critério de aceite (sem acumular testes) para não perpetuar erros em loop agêntico longo
- [[wiki/sources/5-ou-6-dicas-para-projetos-novos]]
- [[wiki/sources/integration-test-martin-fowler]]
- [[wiki/sources/teste-unitario-integracao-e2e-opiniao]] — releitura da pirâmide como problema de alocação de recursos; valor assimétrico de E2E entre legado e startup em pivot
- [[wiki/sources/test-double-xunitpatterns-meszaros]] — doubles como ferramenta da base (unitários) da pirâmide
- [[wiki/sources/sut-xunitpatterns]] — fonte primária do termo SUT: escopo escala explicitamente de classe/método (unit test, base da pirâmide) a aplicação inteira (customer test, topo da pirâmide)
- [[wiki/sources/unit-test-xunitpatterns]] — fonte primária do termo "unit test": critério é o tamanho do SUT, não a técnica de teste; base da pirâmide definida com precisão formal
- [[wiki/sources/test-xunitpatterns]] — fonte primária isolada do termo genérico "test": todas as camadas da pirâmide são instâncias deste conceito elementar
- [[wiki/sources/test-case-xunitpatterns]] — fonte primária isolada de "test case": além de sinônimo de test, nomeia a Testcase Class — a unidade estrutural de código (Test Suite Factory) que agrupa Test Methods de qualquer camada da pirâmide
- [[wiki/sources/test-fixture-xunitpatterns]] — fonte primária isolada de "test fixture"/"test context": tudo que precisa estar em vigor para o teste rodar, independentemente da camada da pirâmide; configurá-lo é a primeira fase do Four-Phase Test
- [[wiki/sources/test-context-xunitpatterns]] — fonte primária isolada do próprio termo test context, com exemplo de código do Four-Phase Test e o dado de que o RSpec usa esse nome literalmente
- [[wiki/sources/aula-bonus-erros-de-devs-iniciantes-matheus-leandro-ferreira-galego]]: demo REST Assured classificada como integração/API
- [[wiki/sources/filosofia-do-design-de-software-cap-19-tendencias-de-software]] — 19.3: unitários × sistema; unitários dão mais cobertura e sustentam a refatoração
