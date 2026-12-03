---
type: concept
title: "Módulo Profundo (Deep Module)"
aliases: ["deep module", "shallow module", "módulo raso", "caixa cinza"]
date_created: 2026-07-09
date_updated: 2026-12-03
source_count: 22
tags: [arquitetura, complexidade, design, ousterhout, interface, encapsulamento]
skill: tech-mentor-backend
status: draft
---

# Módulo Profundo (Deep Module)

## TL;DR

Conceito de [[wiki/entities/john-ousterhout]] (*A Philosophy of Software Design*): um **módulo profundo** esconde muita funcionalidade atrás de uma interface simples — a complexidade fica encapsulada dentro. Um **módulo raso** faz o oposto: expõe pouca funcionalidade atrás de uma interface relativamente complexa, multiplicando o número de peças que quem lê o código precisa rastrear ao mesmo tempo.

## Profundo vs. raso

| | Módulo Profundo | Módulo Raso |
|---|---|---|
| Funcionalidade | Muita, escondida | Pouca, exposta |
| Interface | Simples | Complexa |
| Consumidor precisa olhar por dentro? | Não (mas pode) | Praticamente sim |
| Custo cognitivo de leitura | Baixo — poucos blocos grandes | Alto — muitos blocos pequenos para navegar |

Poucos módulos grandes e profundos, com interfaces bem projetadas, tendem a produzir bases de código mais fáceis de entender do que muitos módulos pequenos que só delegam uns aos outros.

## Por que importa na era da IA

Agentes de IA são bons em produzir módulos rasos por padrão — muitas funções pequenas, cada uma fazendo pouco. Isso é ruim para a própria IA: ao explorar a base de código depois, ela precisa navegar por um número maior de peças, tem mais chance de não encontrar a dependência certa a tempo, e frequentemente falha em entender o sistema como um todo.

Módulos profundos, por outro lado, permitem tratar a implementação como **caixa cinza**: o humano projeta e revisa cuidadosamente a **interface** (que deve ter alto controle humano, pois um erro de design aí se propaga), mas pode delegar a **implementação** por trás dela à IA sem revisar linha a linha — desde que a fronteira seja testável e o propósito do módulo esteja claro. Ver [[wiki/concepts/tdd]] — módulos profundos são o que torna uma base de código genuinamente testável, porque a fronteira de teste é a própria interface, simples por definição.

Existe uma skill de refatoração citada na fonte ("improve codebase architecture") cujo objetivo é migrar uma base de código de módulos rasos para módulos profundos: explorar o código em busca de blocos relacionados e envolvê-los dentro de uma fronteira única com interface simples.

## Origem no enquadramento geral do livro

[[wiki/sources/filosofia-do-design-de-software-introducao]] (fonte primária, capítulo 1) enquadra módulos profundos como a elaboração da segunda das duas estratégias gerais contra complexidade que abrem o livro: **eliminar** complexidade (código mais simples/óbvio) vs. **encapsular** complexidade (design modular). Módulo profundo é a forma de fazer um módulo encapsular bem — módulo raso é encapsulamento malfeito. O texto também cita "classes devem ser profundas" como exemplo do tipo de princípio filosófico (não receita mecânica) que o livro inteiro oferece — reforçando que é uma heurística de comparação entre alternativas, não uma regra absoluta. Ver também [[wiki/concepts/red-flags-de-design]]: módulo raso é um dos red flags mais citados no livro.

## Relação com outros conceitos

- [[wiki/concepts/complexidade-acidental]] — módulos rasos são uma forma comum de complexidade acidental: a estrutura, não o problema em si, é o que dificulta entender o sistema.
- [[wiki/concepts/arquitetura-de-software]] — decisão de estrutura que escala bem (poucos módulos profundos) vs. que gera bola de neve (muitos módulos rasos).
- [[wiki/concepts/tdd]] — interfaces simples de módulos profundos são o que torna o ciclo RED-GREEN-REFACTOR sustentável.
- [[wiki/concepts/modelo-cascata-vs-desenvolvimento-incremental]] — módulos profundos como estratégia de encapsulamento se aplicam melhor sob design incremental, onde a interface pode ser revisada e ajustada a cada iteração.
- [[wiki/concepts/red-flags-de-design]] — módulo raso é o red flag concreto correspondente a este conceito.

## Generalidade moderada torna módulos mais profundos

[[wiki/sources/filosofia-do-design-de-software-livro-completo]] (Cap. 6) mostra que módulos de propósito **ligeiramente** geral ("somewhat general-purpose" — funcionalidade reflete a necessidade atual, mas a interface não) tendem a ser mais profundos que módulos especializados, mesmo quando o único uso real é especializado. Exemplo canônico: uma classe de texto de editor com métodos `backspace(cursor)` e `deleteSelection(selection)` (espelhando a UI) vaza conhecimento da interface entre UI e classe de texto; a versão com apenas `insert(position, text)` e `delete(start, end)` elimina o vazamento, tem menos código no total, e serve para um caso de uso totalmente diferente (busca e substituição em arquivo) com um método a mais, `findNext` (correção do cap. 6 em primeira mão: o livro não diz "sem alteração"). A regra prática: empurrar especialização para cima (código de UI) ou para baixo (device drivers), nunca deixá-la contaminar o módulo genérico central. Ver também [[wiki/concepts/ocultamento-de-informacao]] — generalidade e ocultamento de informação se reforçam mutuamente.

## Deep module como exemplo de interface deep vs. shallow no mundo real

A mesma fonte cita a interface de I/O do Unix (cinco chamadas de sistema — `open`, `read`, `write`, `lseek`, `close` — escondendo centenas de milhares de linhas de implementação) e o coletor de lixo de linguagens como Go/Java (que não tem interface nenhuma — na verdade encolhe a interface do sistema, já que elimina a necessidade de liberar objetos manualmente) como os dois exemplos mais extremos de módulo profundo do livro. Em contraste, a família de classes do Java I/O (`FileInputStream` → `BufferedInputStream` → `ObjectInputStream`, precisando de três construtores encadeados só para abrir um arquivo com buffer) é o contra-exemplo citado repetidamente no livro como **classitis**: a crença de que "classes são boas, logo mais classes são melhores".

## Primeiro Dado Empírico no Debate com Uncle Bob

[[wiki/sources/uncle-bob-direito-de-nao-ler-codigo-agentes-ia]] traz o primeiro dado empírico (ainda que direcional, sem nome ou link do estudo) para o debate histórico entre Ousterhout e [[wiki/entities/uncle-bob]] sobre função pequena vs. módulo profundo. Num estudo controlado com agentes de IA como "leitor" mensurável: quebrar métodos e classes densos em helpers pequenos deu **empate** de resultado — a explicação apontada foi que a extração redistribui a complexidade em vez de eliminá-la, e o agente, que lê o arquivo inteiro de qualquer forma, não se beneficia da quebra em si. Isso reforça diretamente o argumento de Ousterhout: o que importa não é o tamanho da função, é se a complexidade foi genuinamente encapsulada atrás de uma interface, ou só redistribuída em mais lugares.

A exceção notável do mesmo estudo (-35% tokens num caso) não veio de profundidade — veio de [[wiki/concepts/codigo-grepavel|grepability]]: funções menores e nomeadas ficaram mais fáceis de localizar por busca textual em tarefas futuras. Isso é ortogonal ao debate módulo-profundo-vs-função-pequena — uma vantagem específica de agentes que navegam por busca, não de leitores sequenciais.

## Por que a `java.io` ficou rasa: ausência de retorno múltiplo e over-otimização

[[wiki/sources/filosofia-design-software-podcast-eduardo-matos-otavio-santana-mauricio-linhares]] complementa o exemplo de classitis do Java I/O já registrado acima com uma explicação estrutural do motivo: a API foi desenhada para maximizar opções de otimização, não facilidade de uso, e algumas de suas falhas nascem de limitações da própria linguagem (ausência de retorno múltiplo, forçando o uso de uma constante especial para sinalizar fim de arquivo em vez de um resultado explícito). Só no Java 9 — quase duas décadas depois — apareceu um método simples para ler um arquivo inteiro em bytes; até lá, praticamente todo projeto Java reescrevia essa mesma classe utilitária, sinal de que a abstração pública estava errada ou incompleta. É citado como exemplo simultâneo de duas coisas: o melhor exemplo didático do padrão [[wiki/concepts/decorator-pattern|Decorator]] e o pior exemplo de design de API — ver a mesma fonte em [[wiki/concepts/decorator-pattern]].

O antídoto discutido não é eliminar as opções de baixo nível, mas empilhar camadas: oferecer uma interface simples de alto nível para o caso comum, com acesso de baixo nível disponível só para quem precisa. Exemplos citados na mesma fonte, complementares ao Unix I/O já registrado acima: o cliente HTTP padrão do Go (implementa três versões do protocolo HTTP e o handshake TLS por baixo, mas expõe request/response simples) e a função `file_get_contents` do PHP (aceita tanto caminho de arquivo local quanto URL, sem exigir do usuário nenhum conhecimento sobre a diferença).

## Mais linhas pode ser mais simples (cap. 2)

Antes de falar em módulos, o cap. 2 já recusa linhas de código como medida de complexidade: "às vezes, uma abordagem que exige mais linhas de código é, na verdade, mais simples, porque reduz a carga cognitiva". A fórmula do mesmo capítulo ($C = \sum_p c_p t_p$) explica por que a profundidade compensa: o que fica escondido atrás de uma interface simples quase não consome o tempo de quem só usa o módulo ([[wiki/sources/filosofia-do-design-de-software-cap-02-natureza-da-complexidade]]).

## Cap. 4 em primeira mão (2026-11-25)

[[wiki/sources/filosofia-do-design-de-software-cap-04-modulos-devem-ser-profundos]] traz o texto do capítulo que dá nome ao conceito. Quatro pontos que a página não tinha:

- **Custo e benefício.** A Figura 4.1 desenha cada módulo como um retângulo: a área é a funcionalidade e a borda superior é a interface. A interface é o **custo** (menos é melhor) e a funcionalidade é o **benefício** (mais é melhor). "Interfaces são boas, mas interfaces em maior quantidade ou mais extensas não são necessariamente melhores!"
- **Módulo é qualquer unidade com interface e implementação**, inclusive um método. A regra vale para funções, não só para classes e serviços.
- **A interface inclui a parte informal**: comportamento e restrições de uso que só cabem em comentário, e que costumam ser a maior parte ([[wiki/concepts/interface-formal-e-informal]]). Uma assinatura curta com regras de uso escondidas não faz um módulo profundo.
- **Exemplos rasos do próprio livro**: a classe de [[wiki/concepts/lista-encadeada]] e o método `addNullValueForAttribute`, cujo corpo é `data.put(attribute, null)`. "Módulos pequenos tendem a ser rasos." O excesso de classes pequenas tem página própria: [[wiki/concepts/classite]].

A regra que sai da 4.7 é **tornar o caso comum simples**: se a maioria só usa alguns recursos de uma interface, a complexidade efetiva dela é a desses recursos. Por isso o `lseek` não pesa para quem lê arquivos em sequência, e o buffer opcional do Java pesa para todo mundo.

## Cap. 5: ocultar é como se aprofunda (2026-11-25)

[[wiki/sources/filosofia-do-design-de-software-cap-05-ocultacao-de-informacao-e-vazamento]] liga as duas ideias: um módulo que esconde muito oferece mais funcionalidade com interface menor, e um que esconde pouco é raso de qualquer jeito, por ter pouca funcionalidade ou interface complexa (5.10). Dois casos novos de raso: duas classes para ler e analisar uma requisição HTTP, fundidas numa classe "mais profunda do que as originais" (5.5); e `getParams()` devolvendo o `Map` interno, trocado por `getParameter(name)` (5.6). Regra que sai da 5.5: o ocultamento muitas vezes melhora com uma classe **um pouco maior**, que junta todo o código de uma capacidade ou sobe o nível da interface (um método para o processamento inteiro em vez de um por etapa). Ver [[wiki/concepts/ocultamento-de-informacao]] e [[wiki/concepts/decomposicao-temporal]].

## Cap. 6: generalidade como caminho para a profundidade (2026-11-26)

[[wiki/sources/filosofia-do-design-de-software-cap-06-modulos-de-proposito-geral-sao-mais-profundos]] traz o texto do cap. 6. A seção "Generalidade moderada torna módulos mais profundos", acima, vinha do resumo do livro completo e estava quase toda certa. Um ponto muda: a classe geral não serve "sem alteração" para busca e substituição. Falta um método `findNext(Position, String)`, que um editor com busca provavelmente já teria (6.3). O capítulo acrescenta três coisas: as três perguntas para achar o equilíbrio (6.5), a classe `History` como segundo exemplo (6.7) e a seleção vazia como o mesmo princípio dentro do método ([[wiki/concepts/eliminar-casos-especiais]]). A heurística ganhou página própria: [[wiki/concepts/modulo-de-proposito-geral]].

## Cap. 7: interface diferente da implementação (2026-11-27)

[[wiki/sources/filosofia-do-design-de-software-cap-07-camada-diferente-abstracao-diferente]] aplica a profundidade a camadas: [[wiki/concepts/metodo-de-repasse|métodos de repasse]] e decorators deixam a classe rasa porque aumentam a interface sem aumentar a função. Dentro da classe, a interface deve diferir da implementação (7.4): a classe de texto guarda linhas, mas a API `getLine`/`putLine` ficou rasa e jogou para a UI o trabalho de dividir e juntar linhas. Com `insert`/`delete` sobre posições arbitrárias, "a diferença representa uma funcionalidade valiosa fornecida pela classe". Ver [[wiki/concepts/camada-diferente-abstracao-diferente]].

## Cap. 8: interface simples vale mais que implementação simples (2026-11-27)

[[wiki/sources/filosofia-do-design-de-software-cap-08-puxe-a-complexidade-para-baixo]] dá outro caminho para a profundidade: absorver a complexidade inevitável dentro do módulo em vez de passá-la aos usuários ([[wiki/concepts/puxar-complexidade-para-baixo]]). "É mais importante para um módulo ter uma interface simples do que uma implementação simples." A classe de texto por caracteres volta como exemplo: a implementação fica mais complexa, o sistema fica mais simples. Cada [[wiki/concepts/parametro-de-configuracao]] exportado é o movimento contrário, interface maior para a mesma função.

## Cap. 9: profundidade acima do tamanho (2026-12-01)

[[wiki/sources/filosofia-do-design-de-software-cap-09-melhor-juntos-ou-melhor-separados]] leva a profundidade para a pergunta de juntar ou separar ([[wiki/concepts/juntar-ou-separar]]). A conclusão do capítulo é escolher a estrutura com "as interfaces mais profundas". Dois casos: a classe `NetworkErrorLogger`, de métodos de uma linha cada um chamado de um lugar só, é rasa e fica melhor dissolvida (9.6); um método de centenas de linhas é aceitável se a assinatura é simples, porque é profundo (9.7). Contra *Clean Code*: "A profundidade é mais importante do que o tamanho" (9.8). Dividir demais produz [[wiki/concepts/metodos-siameses]].

## Cap. 10: exceções são interface (2026-12-01)

[[wiki/sources/filosofia-do-design-de-software-cap-10-defina-os-erros-para-fora-da-existencia]] (10.2): as exceções lançadas por uma classe fazem parte da interface, e classes com muitas exceções são mais rasas. A exceção é um elemento de interface especialmente caro porque se propaga e atinge os chamadores dos chamadores. O `substring` que aceita índices fora do limite (10.5) e o mascaramento (10.6) são descritos como formas de tornar a classe mais profunda: interface menor e mais funcionalidade dentro.

## Cap. 11: comparar interfaces (2026-12-01)

[[wiki/sources/filosofia-do-design-de-software-cap-11-projete-duas-vezes]] lista "qual alternativa tem interface mais simples" entre os fatores para escolher um design, abaixo da facilidade de uso para o código de cima. O capítulo não fala em profundidade; ligar o exercício de comparar alternativas a módulos mais profundos é leitura da wiki. Ver [[wiki/concepts/projetar-duas-vezes]].

## Ler a implementação gera métodos rasos (cap. 12)

A 12.1 ([[wiki/sources/filosofia-do-design-de-software-cap-12-por-que-escrever-comentarios]]) dá mais uma origem dos métodos rasos: quem escreve esperando que os outros leiam a implementação em vez de um comentário tende a encurtar cada método e dividir os não triviais. O resultado são muitos métodos rasos, e o código não fica mais fácil de ler, porque entender o método de cima exige entender os aninhados. O comentário de interface é o que deixa o método profundo continuar utilizável sem ser lido.

## Comentário de interface que precisa de implementação = módulo raso (cap. 13)

A 13.5 de [[wiki/sources/filosofia-do-design-de-software-cap-13-comentarios-devem-descrever-o-que-nao-e-obvio]]: "Se os comentários de interface também tiverem que descrever a implementação, então a classe ou método é superficial." Escrever o comentário vira um teste de profundidade, ideia que o cap. 15 desenvolve. O `IndexLookup` é o exemplo de classe profunda: a implementação conversa com vários servidores de índice e de objetos, e o comentário de interface cabe em dois parágrafos sem mencionar nada disso.

## O comentário como medida de profundidade (cap. 15)

A 15.3 de [[wiki/sources/filosofia-do-design-de-software-cap-15-escreva-os-comentarios-primeiro]] desenvolve o teste que a 13.5 anunciava: compare o comentário de interface com a implementação; se o comentário precisa descrever todos os principais recursos da implementação, o método é raso. Comentário curto, simples e completo indica interface simples; comentário longo e complicado, interface complexa. O autor chama o comentário de "canário na mina de carvão da complexidade" e remete ao cap. 4. Escrito antes do código (cap. 15), o teste acontece quando ainda é barato mudar a interface.

## Interface com muitas implementações é mais profunda; getters são rasos (cap. 19)

A 19.1 de [[wiki/sources/filosofia-do-design-de-software-cap-19-tendencias-de-software]] dá outra medida de profundidade: quanto mais implementações uma interface tem, mais profunda ela é, porque precisa capturar o essencial e deixar de fora o que difere. A 19.6 dá o contraexemplo: getters e setters são métodos rasos, de uma linha, que aumentam a interface sem dar funcionalidade ([[wiki/concepts/getters-e-setters]]).

## Classes profundas são mais rápidas (cap. 20)

A 20.1 de [[wiki/sources/filosofia-do-design-de-software-cap-20-projetando-para-desempenho]] dá um argumento de desempenho: classes profundas fazem mais trabalho por chamada; classes rasas criam mais travessias de camada, e cada uma custa. No `Buffer` do RAMCloud, três métodos rasos de assinatura idêntica viraram um, com 2× de ganho. O critério de complexidade da 20.1 é o da profundidade: complexidade a mais para ganhar velocidade só compensa se ficar escondida atrás da interface. **Nuance da wiki:** *inlining* de compilador e JIT apaga boa parte do custo de chamada; o argumento pesa em caminhos de nanossegundos, o de design vale sempre.

## Classes rasas: tratar coisas demais como importantes (cap. 21)

A 21.4 de [[wiki/sources/filosofia-do-design-de-software-cap-21-decida-o-que-importa]] dá a causa: classes rasas costumam nascer de tratar coisas demais como importantes, expondo na interface o que quase ninguém precisa (a E/S do Java exigindo pedir buffer). Profundidade, nesse sentido, é ter decidido o que importa para quem chama ([[wiki/concepts/decidir-o-que-importa]]).

## Classes profundas na recapitulação (cap. 22)

[[wiki/sources/filosofia-do-design-de-software-cap-22-conclusao]] põe "buscar classes profundas e genéricas" em primeiro na lista de ideias gerais do livro. O terceiro parágrafo dá o critério estético: o prazer é achar uma solução "ao mesmo tempo simples e poderosa", que é a definição de módulo profundo (interface simples, funcionalidade poderosa). O quarto: módulos definidos com cuidado no início poupam tempo cada vez que são reutilizados.

## Key Sources

- [[wiki/sources/fundamentos-de-software-importam-mais-que-nunca-na-era-da-ia]]
- [[wiki/sources/filosofia-do-design-de-software-introducao]]
- [[wiki/sources/filosofia-do-design-de-software-livro-completo]] — generalidade moderada (Cap. 6), Unix I/O e classitis do Java I/O (Cap. 4)
- [[wiki/sources/uncle-bob-direito-de-nao-ler-codigo-agentes-ia]] — primeiro estudo controlado medindo o debate com Uncle Bob, e a distinção entre profundidade e grepability
- [[wiki/sources/filosofia-design-software-podcast-eduardo-matos-otavio-santana-mauricio-linhares]] — motivo estrutural da rasura do `java.io` (sem retorno múltiplo, otimização em vez de usabilidade); camadas simples sobre complexidade escondida no cliente HTTP do Go e em `file_get_contents` do PHP
- [[wiki/sources/filosofia-do-design-de-software-cap-01-traducao-revisada]] — tradução revisada do cap. 1: "as classes devem ser profundas" como exemplo de princípio quase filosófico
- [[wiki/sources/filosofia-do-design-de-software-cap-02-natureza-da-complexidade]] — LOC não mede complexidade; fórmula explica o ganho da profundidade
- [[wiki/sources/filosofia-do-design-de-software-cap-04-modulos-devem-ser-profundos]] — texto do cap. 4: Figura 4.1 como custo-benefício, módulo inclui método, parte informal da interface, lista encadeada e `addNullValueForAttribute` como rasos, caso comum simples
- [[wiki/sources/filosofia-do-design-de-software-cap-05-ocultacao-de-informacao-e-vazamento]] — ocultar como técnica de profundidade; classes um pouco maiores; HTTP leitura+análise e `getParams` como rasos
- [[wiki/sources/filosofia-do-design-de-software-cap-06-modulos-de-proposito-geral-sao-mais-profundos]] — texto do cap. 6: API geral mais profunda e com menos código; corrige "sem alteração" (falta `findNext`)
- [[wiki/sources/filosofia-do-design-de-software-cap-07-camada-diferente-abstracao-diferente]] — 7.4: interface igual à implementação indica classe rasa; repasse e decorators como rasos
- [[wiki/sources/filosofia-do-design-de-software-cap-08-puxe-a-complexidade-para-baixo]] — texto do cap. 8: interface simples acima de implementação simples; complexidade absorvida pelo módulo
- [[wiki/sources/filosofia-do-design-de-software-cap-09-melhor-juntos-ou-melhor-separados]] — texto do cap. 9: juntar ou separar pela profundidade; métodos longos e profundos aceitáveis; *logging* raso
- [[wiki/sources/filosofia-do-design-de-software-cap-10-defina-os-erros-para-fora-da-existencia]] — 10.2: exceções como parte da interface; 10.5 e 10.6: menos exceções, classe mais profunda
- [[wiki/sources/filosofia-do-design-de-software-cap-11-projete-duas-vezes]] — interface mais simples como critério de comparação entre alternativas
- [[wiki/sources/filosofia-do-design-de-software-cap-12-por-que-escrever-comentarios]] — 12.1: documentação ausente empurra para métodos curtos e rasos
- [[wiki/sources/filosofia-do-design-de-software-cap-13-comentarios-devem-descrever-o-que-nao-e-obvio]] — 13.5: interface que precisa descrever implementação indica módulo raso
- [[wiki/sources/filosofia-do-design-de-software-cap-15-escreva-os-comentarios-primeiro]] — 15.3: comentário de interface como medida de profundidade; canário na mina de carvão
- [[wiki/sources/filosofia-do-design-de-software-cap-19-tendencias-de-software]] — 19.1 e 19.6: interface com várias implementações é mais profunda; getters e setters são rasos
- [[wiki/sources/filosofia-do-design-de-software-cap-20-projetando-para-desempenho]] — 20.1 e 20.4: classes profundas fazem mais por chamada; o `Buffer` com três métodos rasos virou um
- [[wiki/sources/filosofia-do-design-de-software-cap-21-decida-o-que-importa]] — 21.4: classes rasas como resultado de tratar coisas demais como importantes
- [[wiki/sources/filosofia-do-design-de-software-cap-22-conclusao]] — cap. 22: classes profundas como primeira ideia geral; simples e poderosa; reuso como retorno
