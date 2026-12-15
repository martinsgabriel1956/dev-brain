---
type: concept
title: "Abstração"
aliases: ["abstraction", "esconder detalhes", "contrato genérico"]
date_created: 2026-04-25
date_updated: 2026-12-15
source_count: 19
tags: [abstracao, software-design, clean-code, arquitetura, interfaces]
skill: tech-mentor-backend
status: stable
---

# Abstração

Abstração é **esconder o que não precisa ser visto**. O consumidor de uma abstração sabe *o que* ela faz, não *como*.

Analogia: você disca um número e aperta ligar. A complexidade de antena, rede e codificação fica oculta. Você só precisa do contrato (número → ligação).

## No código

Abstração é implementada via contratos (tipos, interfaces) que desacoplam o consumidor da implementação concreta.

```typescript
// contrato genérico — consumidor só precisa saber disso
type PedidoRepository = {
  buscarPorId: (id: string) => Promise<Pedido | null>;
};

// implementações concretas — detalhes ocultos
class PedidoRepositoryDB implements PedidoRepository {
  async buscarPorId(id: string) {
    return db.query(`SELECT * FROM pedidos WHERE id = '${id}'`);
  }
}

class PedidoRepositoryAPI implements PedidoRepository {
  async buscarPorId(id: string) {
    return api.get(`/pedidos/${id}`);
  }
}

// consumidor: não sabe se é banco ou API
async function processarPedido(repo: PedidoRepository, pedidoId: string) {
  const pedido = await repo.buscarPorId(pedidoId);
  // ...
}
```

Você pode trocar `PedidoRepositoryDB` por `PedidoRepositoryAPI` **sem tocar em `processarPedido`**.

## Níveis de abstração

- **Baixo nível:** lidar diretamente com banco, HTTP, filesystem
- **Alto nível:** consumir contratos sem saber a implementação

Misturar níveis na mesma função é um code smell — viola [[single-responsibility]] e aumenta [[acoplamento]].

## Analogia dos Órgãos (Maturidade em Pensar Primeiro em Abstrações)

[[wiki/sources/7-habitos-programador-altamente-eficaz]] descreve a progressão de um programador eficaz como parar de pensar só em código e passar a pensar primeiro nas abstrações, no limite de cada uma, e na interface que expõe — deixando a implementação como "detalhe de interior" a ser resolvido depois. No começo da carreira isso é difícil; os limites entre abstrações só começam a ficar visíveis com experiência, principalmente quando um componente fere o limite de outro.

A fonte usa uma analogia médica para justificar por que isso é necessário: um cardiologista entende a fundo os limites do coração e um dentista os limites do dente porque o corpo humano não é uma "ameba" — é dividido em órgãos, cada um com seu limite e responsabilidade próprios. Problemas graves de saúde surgem quando o limite de um órgão começa a furar o de outro; o mesmo sintoma aparece em software quando abstrações e responsabilidades são mal definidas e tudo fica misturado (ver [[wiki/concepts/acoplamento]]).

## A hash table de C → o `dict` de uma linha (aprender a abstração de baixo para cima)

[[wiki/sources/por-que-comecar-com-c-em-2026-cs50-david-malan]] ilustra abstração por camadas do ponto de vista pedagógico: no [[wiki/concepts/cs50|CS50]], os alunos escrevem em [[wiki/concepts/linguagem-c|C]] a própria implementação de uma [[wiki/concepts/algoritmos-e-estruturas-de-dados|hash table]] (dezenas de linhas) e, na semana seguinte, isso vira um dicionário de **uma única linha** em Python. A tese de [[wiki/entities/david-malan]]: você pode ser produtivo com a abstração de alto nível sem nunca entender o que ela esconde — mas quem construiu a camada de baixo entende *por que* funciona, toma decisões de design melhores e diagnostica problemas por [[wiki/concepts/primeiros-principios|primeiros princípios]]. Abstração poupa esforço; a fundação técnica é o que permite não ficar cego para o que está embaixo dela.

## Relações

- [[acoplamento]] — boa abstração é o que permite baixo acoplamento entre camadas
- [[single-responsibility]] — cada abstração deve representar uma única responsabilidade
- [[wiki/concepts/hexagonal-architecture]] — Ports & Adapters é a formalização arquitetural de abstração: Port = contrato, Adapter = implementação concreta
- [[wiki/concepts/dependency-injection]] — DI é o mecanismo que injeta a implementação concreta numa abstração

## Linguagem Natural Como a Camada Mais Recente

[[wiki/sources/code-was-never-the-hard-part-reacao-lucas-montana]] estende a cadeia de abstrações de programação para incluir a geração de código via LLM: assembly → C → linguagens com máquina virtual (Java/bytecode/JVM) → agora, prompt em linguagem natural → código-fonte convencional. A fonte propõe que isso não é ruptura qualitativa, é só mais um degrau — o mesmo tipo de "abrir mão de controle íntimo pela caixa mágica de tradução" que um engenheiro de 15 anos em assembly descreve ao migrar para C. Ver detalhamento em [[wiki/concepts/linguagem-natural-como-camada-de-abstracao]].

## Abstração como custo e como proteção humana

Ver [[wiki/concepts/abstracoes-como-protecao-cognitiva-humana]] e [[wiki/concepts/custo-de-abstracao-em-runtime]]: na tese de [[wiki/sources/c-linguagem-do-futuro-na-era-da-ia-bora-tomar-cafe]], abstrações de linguagem existem para o humano e cobram overhead de runtime.

Em [[wiki/sources/frontpush-objetos-javascript-atributos-metodos-this]], a abstração no sentido de modelagem: "muita coisa precisou ser abstraída do mundo real para o mundo computacional", e a caneta vira um conjunto de características e funções. É o outro lado desta página: escolher o que o modelo mostra, além de esconder o como.

## Falsa abstração (Ousterhout, cap. 4)

[[wiki/sources/filosofia-do-design-de-software-cap-04-modulos-devem-ser-profundos]] (4.3) define abstração como "uma visão simplificada de uma entidade, que omite detalhes sem importância", e cada módulo oferece a sua na forma da interface. A palavra que decide é "sem importância". Uma abstração erra de dois jeitos:

1. **Inclui detalhe que não importa.** Fica mais complicada que o necessário e aumenta a carga cognitiva de quem usa.
2. **Omite detalhe que importa.** Gera obscuridade. É uma **falsa abstração**: "pode parecer simples, mas na realidade não é".

O exemplo é o sistema de arquivos. A escolha dos blocos no disco pode ficar escondida. A regra de descarregamento (*flushing*) do cache para o disco não pode, porque um banco de dados precisa saber quando o dado está gravado para sobreviver a uma falha. A definição de "esconder o que não precisa ser visto", no topo desta página, é a mesma; o capítulo acrescenta que esconder demais também é erro.

## O `backspace` como falsa abstração (Ousterhout, cap. 6)

[[wiki/sources/filosofia-do-design-de-software-cap-06-modulos-de-proposito-geral-sao-mais-profundos]] dá um exemplo da falsa abstração do cap. 4. Um método `backspace(cursor)` numa classe de texto supostamente esconde quais caracteres apaga, mas quem programa a UI precisa saber disso e vai ler o código do método para confirmar. Com a API geral, o chamador escreve `text.delete(text.changePosition(cursor, -1), cursor)` e o comportamento fica à vista (6.4). Ver [[wiki/concepts/modulo-de-proposito-geral]].

## Cada camada, uma abstração (Ousterhout, cap. 7)

[[wiki/sources/filosofia-do-design-de-software-cap-07-camada-diferente-abstracao-diferente]]: em um sistema bem projetado, a abstração muda a cada camada (arquivo → cache de blocos → drivers; fluxo de bytes TCP → pacotes de melhor esforço). Se duas camadas vizinhas oferecem a mesma abstração, uma delas provavelmente não esconde nada. Ver [[wiki/concepts/camada-diferente-abstracao-diferente]].

## Sem comentário, não há abstração (Ousterhout, cap. 12)

[[wiki/sources/filosofia-do-design-de-software-cap-12-por-que-escrever-comentarios]] (12.1) liga abstração e documentação: se o usuário precisa ler o código de um método para usá-lo, "não há abstração", porque toda a complexidade fica exposta. Sem comentários, a abstração se reduz à declaração (nomes e tipos), que omite informação essencial. Na linguagem do cap. 4, um método sem comentário tende à falsa abstração por omissão. Os comentários em linguagem humana são menos precisos que o código, mas mais expressivos.

## Comentários definem a abstração (Ousterhout, cap. 13)

[[wiki/sources/filosofia-do-design-de-software-cap-13-comentarios-devem-descrever-o-que-nao-e-obvio]] (introdução e 13.5): "A única maneira de descrever uma abstração é por meio de comentários", porque o código é baixo nível demais e inclui detalhes que não deviam aparecer. O usuário de um módulo deve entender a abstração lendo só as declarações externas e seus comentários. A 13.4 liga escrever comentários de alto nível ao próprio ato de abstrair: achar a coisa mais simples que explica tudo no código.

## Nomes são abstrações (Ousterhout, cap. 14)

A 14.2 de [[wiki/sources/filosofia-do-design-de-software-cap-14-escolhendo-nomes]] trata o nome como uma forma de abstração: uma maneira simplificada de pensar numa entidade mais complexa, que destaca o importante e omite o resto. O teste: quem vê o nome isolado adivinha a que ele se refere? Com duas ou três palavras de limite, escolher o nome é escolher o que importa. Ver [[wiki/concepts/naming]].

## Escrever a abstração antes do código (Ousterhout, cap. 15)

A 15.3 de [[wiki/sources/filosofia-do-design-de-software-cap-15-escreva-os-comentarios-primeiro]] tira a consequência prática do cap. 13: se comentários são "a única maneira de capturar totalmente as abstrações", escrevê-los primeiro permite revisar e ajustar a abstração antes de implementar. Escrever um bom comentário exige achar a essência da coisa; sem isso cedo, "você estará apenas escrevendo código no improviso".

## O que existe embaixo de um `print`

[[wiki/sources/primeiros-passos-em-assembly-x86-64-linux-hello-world]] usa o hello world em assembly para mostrar quanto já vem pronto até em C: entry point, syscalls, tamanho da string, saída do processo. A conclusão é de gratidão a quem escreve essas camadas.

## Key sources

- [[wiki/sources/code-was-never-the-hard-part-reacao-lucas-montana]] — linguagem natural como nova camada no topo da cadeia assembly→C→bytecode/JVM
- [[wiki/sources/acoplamento-abstracao-estado]]
- [[wiki/sources/roadmap-dev-senior-2026]] — abstração como pilar 2: camadas que escondem complexidade sem esconder clareza
- [[wiki/sources/10-conceitos-fundamentais-computacao]] — abstração como o #1 conceito fundamental; cada um dos 9 outros conceitos é uma camada de abstração
- [[wiki/sources/design-pattern-adapter]] — caso concreto: extrair uma interface (`PdfAdapter`) entre a classe de negócio e uma lib externa de PDF é o que permite trocar de lib (DomPDF → TCPDF) sem tocar no consumidor
- [[wiki/sources/7-habitos-programador-altamente-eficaz]] — pensar primeiro em abstrações e seus limites como hábito de maturidade; analogia dos órgãos do corpo humano para justificar por que limites bem definidos importam
- [[wiki/sources/por-que-comecar-com-c-em-2026-cs50-david-malan]] — abstração por camadas no ensino: hash table de C (semana 5) → `dict` de uma linha em Python (semana 6); entender de baixo para cima o que a abstração esconde
- [[wiki/sources/c-linguagem-do-futuro-na-era-da-ia-bora-tomar-cafe]] — abstração de linguagem como proteção cognitiva com custo de runtime
- [[wiki/sources/c-linguagem-do-futuro-ia-assembly-opcode-safe-source-ricardo-albuquerque]] — cadeia de abstrações até o opcode; se o humano sai, onde parar? ([[wiki/concepts/ia-gerando-binario-direto]])
- [[wiki/sources/primeiros-passos-em-assembly-x86-64-linux-hello-world]]: hello world em assembly para enxergar as camadas abaixo da linguagem

## Key sources (adição 2026-10-14)

- [[wiki/sources/por-que-c-e-alto-nivel-abstracao-portabilidade-hardware]] — abstração sobre o hardware como definição de alto nível; troca controle por portabilidade ([[wiki/concepts/alto-nivel-vs-baixo-nivel]])
- [[wiki/sources/frontpush-objetos-javascript-atributos-metodos-this]]: FrontPUSH, JavaScript aula 05: abstrair o mundo real em objetos
- [[wiki/sources/filosofia-do-design-de-software-cap-04-modulos-devem-ser-profundos]] — 4.3: os dois erros de uma abstração, a falsa abstração e o *flushing* do sistema de arquivos
- [[wiki/sources/filosofia-do-design-de-software-cap-06-modulos-de-proposito-geral-sao-mais-profundos]] — 6.4: o método `backspace` como falsa abstração
- [[wiki/sources/filosofia-do-design-de-software-cap-07-camada-diferente-abstracao-diferente]] — abstração deve mudar a cada camada (introdução do cap. 7)
- [[wiki/sources/filosofia-do-design-de-software-cap-12-por-que-escrever-comentarios]] — cap. 12: sem comentários não há abstração, só a declaração
- [[wiki/sources/filosofia-do-design-de-software-cap-13-comentarios-devem-descrever-o-que-nao-e-obvio]] — 13.5: a única forma de descrever uma abstração é com comentários
- [[wiki/sources/filosofia-do-design-de-software-cap-14-escolhendo-nomes]] — 14.2: nome como forma de abstração
- [[wiki/sources/filosofia-do-design-de-software-cap-15-escreva-os-comentarios-primeiro]] — 15.3: comentários primeiro para revisar a abstração antes da implementação
