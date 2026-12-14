---
type: concept
title: "Living Documentation"
aliases: ["documentação viva", "docs from tests", "cucumber report", "structurizr"]
date_created: 2026-04-22
date_updated: 2026-12-14
source_count: 12
tags: [testes, documentação, bdd, openapi, ci, living-docs, readme, agents-md]
skill: tech-mentor-testing
status: stable
---

# Living Documentation

Documentação **gerada automaticamente a partir do código ou testes** — nunca escrita à mão, nunca desatualizada. Princípio central: se precisa de manutenção manual separada do código, vai divergir. É o oposto de um Confluence cheio de páginas que ninguém atualiza.

A distinção crítica: **living documentation quebra o build se ficar desatualizada** — ou é gerada automaticamente, eliminando a possibilidade de divergir.

## As quatro abordagens

### 1 — BDD como documentação (Cucumber)

A própria spec Gherkin é a documentação. O CI publica o relatório após cada execução.

```yaml
- name: Run Cucumber
  run: npx cucumber-js --format json:reports/cucumber.json
- name: Generate HTML Report
  run: npx cucumber-html-reporter --input reports/cucumber.json --output docs/specs/
- name: Deploy to GitHub Pages
  uses: peaceiris/actions-gh-pages@v3
  with:
    publish_dir: ./docs
```

Resultado: portal navegável com todos os cenários, status e histórico — legível por PO e stakeholders.

### 2 — OpenAPI como documentação de API

Spec gerada de annotations do código — nunca escrita à mão.

```typescript
@ApiOperation({ summary: "Create order" })
@ApiResponse({ status: 201, type: OrderResponseDTO })
@Post("/orders")
async createOrder(@Body() dto: CreateOrderDTO): Promise<OrderResponseDTO> {
  return this.createOrderUseCase.execute(dto);
}
```

### 3 — Testes como documentação técnica

Um teste bem escrito é a melhor documentação do comportamento esperado.

```typescript
describe("Order.applyDiscount", () => {
  it("should reduce total by the given percentage");
  it("should throw when discount exceeds 50%");
  it("should not apply discount to already-paid orders");
});
```

Ler os `it()` descreve o comportamento completo sem precisar ler a implementação.

[[wiki/sources/7-habitos-programador-altamente-eficaz]] traz um relato pessoal reforçando esse ponto por um ângulo diferente do técnico já documentado acima: para quem está aprendendo um sistema desconhecido, testes automatizados costumam ser a documentação mais confiável disponível — o autor relata ter aprendido o comportamento de funções dentro de sistemas complexos observando apenas o que os testes cobriam e como, sem precisar de nenhuma outra fonte. A fonte também descreve a progressão pessoal que leva a esse hábito: primeiro comentar linha a linha (bom só para o próprio aprendizado, ruim como prática de manutenção), depois evoluir para código legível documentando apenas o *porquê* de decisões e regras de negócio — os testes cobrindo o "o quê" e "como" que o código por si só já deveria deixar claro.

### 4 — Arquitetura como código (Structurizr DSL)

Diagramas C4 gerados de código — nunca desenhados no Miro, com diff rastreável no PR.

## Ferramentas

| Ferramenta | Contexto | Output |
|---|---|---|
| Cucumber HTML Reporter, Allure | BDD / Gherkin | Portal de specs navegável |
| Swagger / Redoc | API REST | Documentação interativa |
| Structurizr DSL | Arquitetura C4 | Diagramas gerados de código |
| Istanbul, c8 | Cobertura | Report linkado ao código |
| semantic-release | Changelog | CHANGELOG.md de commits |

## O que NÃO é Living Documentation

- README escrito à mão e atualizado manualmente
- Wiki no Confluence sem vínculo com o código
- Comentários JSDoc sem garantia de correção
- Diagramas no Miro que "alguém vai atualizar"

## Quando usar / evitar

**Use:** múltiplos stakeholders não-técnicos, APIs públicas ou consumidas por outros times, sistemas regulados, arquitetura complexa que muda frequentemente.
**Evite:** MVP ou protótipo descartável, time pequeno com comunicação direta.

Esse "evite" é exatamente o contexto do [[wiki/concepts/checklist-primeiro-dia-projeto]]: para um solo dev iniciando um projeto novo, a recomendação é README + `AGENTS.md` escritos e mantidos manualmente — não living documentation. A justificativa é a mesma: escala pequena, sem stakeholders externos, custo de automação não compensa ainda.

## Ver também

- [[wiki/concepts/bdd]] — principal gerador de living documentation
- [[wiki/concepts/tdd]] — testes como documentação técnica
- [[wiki/concepts/contract-testing]] — documentação de contratos entre serviços
- [[wiki/concepts/piramide-de-testes]] — contexto estratégico

## Em design: o style guide compartilhado

[[wiki/entities/nasser|Násser]] compartilha o arquivo do Figma por link e continua editando; quem tem o link recebe as mudanças "em tempo real". "Não esperar [...] um documento ficar totalmente perfeito para você disponibilizar ele" ([[wiki/sources/style-guide-documentacao-padronizacao-elementos-visao-do-desenvolvedor]]). É um sentido mais solto que o desta página: a doc é viva por ser o próprio artefato de trabalho, não por ser executável.

## Escala do método: comentários escritos com o código (Ousterhout, cap. 15)

[[wiki/sources/filosofia-do-design-de-software-cap-15-escreva-os-comentarios-primeiro]] dá a versão de menor escala do mesmo princípio: documentação escrita fora do fluxo do código fica para depois e envelhece. Lá, o comentário de interface é escrito antes do corpo e evolui junto durante a codificação e os testes (15.2); adiar para "quando o código estabilizar" quase sempre vira nunca (15.1). A ligação com Living Documentation é leitura da wiki.

## Proximidade como regra de manutenção (Ousterhout, cap. 16)

A 16.2 de [[wiki/sources/filosofia-do-design-de-software-cap-16-modificando-codigo-existente]] dá a regra que esta página aplica em escala de sistema: "quanto mais distante um comentário estiver do seu código associado, menor a probabilidade de ele ser atualizado corretamente". A 16.6 acrescenta a outra saída: comentários mais abstratos que o código só mudam quando muda o comportamento geral. A skill lista a wiki separada do código como anti-padrão e "docs no repositório, mesma PR que o código" como prática ([skill: tech-mentor-backend, `references/software-craftsmanship.md`]).

## Testes como documentação no JavaScript Ninja, semana 33

Em [[wiki/sources/javascript-ninja-red-green-blue]], [[wiki/sources/javascript-ninja-escrevendo-mais-testes]] e [[wiki/sources/javascript-ninja-documentacao-do-mocha-e-code-coverage]], a lista de `it` que o [[wiki/entities/mocha|Mocha]] imprime é a documentação do módulo ("o módulo de soma deveria ser uma função [...] deveria retornar um erro se receber somente um parâmetro"), útil porque "depois de um tempo [...] você esquece como ele está funcionando". É a versão para devs da ideia desta página; a especificação legível por negócio fica com o [[wiki/concepts/bdd|BDD]].

## Spec desatualizada volta a ser documentação morta

Para [[wiki/entities/balta]], a spec de [[wiki/concepts/spec-driven-development]] só tem valor se for mantida junto com o código: spec e código evoluem no mesmo commit, toda correção de comportamento muda a spec primeiro, e "a spec desatualizada volta a ser a documentação morta". Inverte o par antigo (código durável, documentação descartável). [[wiki/sources/spec-driven-development-o-que-e-balta]]

## Dica 13: Embuta a Documentação, Não a Anexe Depois (Pragmatic Programmer)

O Tópico 7 trata documentação como parte integral do desenvolvimento, mantida "ao alcance das mãos, no próprio código" [[wiki/sources/programador-pragmatico-cap-01-uma-filosofia-pragmatica]]. Comente módulos e funções exportadas; fora da API, comente só o porquê (propósito, trade-offs, alternativas descartadas). Comentar cada função mecanicamente cria duas coisas para atualizar e viola [[wiki/concepts/dry]]. É a mesma regra de proximidade do Ousterhout, cap. 16, vinda de outra tradição.

## Key Sources

- [[wiki/sources/living-documentation]]
- [[wiki/sources/5-ou-6-dicas-para-projetos-novos]]
- [[wiki/sources/7-habitos-programador-altamente-eficaz]] — relato pessoal de aprender comportamento de sistemas legados só pela leitura de testes
- [[wiki/sources/por-que-code-bases-degradam-estrategias-code-rot]] — teste cujo título enforça uma regra de negócio ("um usuário não pode criar mais que quatro produtos") documenta *e* garante a regra; parte do arsenal para reduzir a dependência do [[wiki/concepts/bus-factor|Dev Gandalf]]
- [[wiki/sources/style-guide-documentacao-padronizacao-elementos-visao-do-desenvolvedor]] — style guide do Figma compartilhado por link e evoluído (sentido solto)
- [[wiki/sources/filosofia-do-design-de-software-cap-15-escreva-os-comentarios-primeiro]] — cap. 15: comentários escritos junto do código, nunca acumulados
- [[wiki/sources/filosofia-do-design-de-software-cap-16-modificando-codigo-existente]] — 16.2/16.6: distância do código reduz a chance de atualização; alto nível envelhece melhor
- [[wiki/sources/javascript-ninja-red-green-blue]]: JavaScript Ninja, semana 33, vídeo 03: baby steps (return 10), testes de erro com return new Error
- [[wiki/sources/javascript-ninja-escrevendo-mais-testes]]: JavaScript Ninja, semana 33, vídeo 04: isNumber com toString.call, refactor, testes como documentação
- [[wiki/sources/javascript-ninja-documentacao-do-mocha-e-code-coverage]]: JavaScript Ninja, semana 33, vídeo 06: hooks do Mocha, done, Istanbul e os limites da cobertura

## Key sources (adição 2026-12-14)

- [[wiki/sources/spec-driven-development-o-que-e-balta]]: spec como documentação viva no mesmo commit do código
- [[wiki/sources/programador-pragmatico-cap-01-uma-filosofia-pragmatica]] — Dica 13: documentação embutida, comentários sobre o porquê
