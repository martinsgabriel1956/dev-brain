---
type: concept
title: "Compilador"
aliases: ["compiler", "compilação", "interpretador", "AST", "análise léxica"]
date_created: 2026-06-26
date_updated: 2026-12-07
source_count: 17
tags: [cs-fundamentals, compiladores, interpretadores, ast, linguagens-de-programacao]
skill: cs-fundamentals
status: draft
---

# Compilador

Programa que **traduz código-fonte** em linguagem de alto nível para código que o computador pode executar (código de máquina ou bytecode). A ponte entre o que o humano escreve e o que o processador entende.

## Pipeline de compilação

```
Código-fonte → [Lexer] → Tokens → [Parser] → AST → [Otimizador] → Código de máquina
```

### 1. Análise Léxica (Lexer / Tokenizer)

Quebra o texto em unidades atômicas chamadas **tokens**:

```
let x = 10 + 5;
→ [KEYWORD:let] [IDENT:x] [OP:=] [NUM:10] [OP:+] [NUM:5] [SEMI:;]
```

### 2. Análise Sintática (Parser)

Organiza os tokens numa **AST** (Abstract Syntax Tree) que representa a estrutura lógica do programa:

```
Assignment
├── Identifier: x
└── BinaryOp: +
    ├── Literal: 10
    └── Literal: 5
```

### 3. Análise Semântica

Entre a AST e a otimização existe um estágio que verifica se o programa *faz sentido*, não só se está bem formado: tipos compatíveis, variáveis declaradas antes do uso, funções existentes com aridade correta. A ferramenta central é a **tabela de símbolos** — mapeia cada nome (variável, função) ao seu tipo, escopo e posição de armazenamento (registrador ou stack). Ela é construída conforme o compilador percorre a AST: cada declaração adiciona uma entrada, cada uso consulta a tabela para resolver a que declaração aquele nome se refere. `int x = "hello";` tem sintaxe perfeita mas falha aqui — string atribuída a inteiro.

### 4. Representação Intermediária (IR)

Antes de otimizar e gerar código, a AST validada é convertida numa forma mais simples e independente de arquitetura: cada instrução IR faz uma única operação (`a + b * 2` vira "multiplica b por 2, guarda em t1; soma a com t1, guarda em result"). É essa forma atômica que torna a otimização tratável, e é o que evita a explosão combinatória de N linguagens × M arquiteturas — cada linguagem só precisa traduzir para IR, e cada arquitetura só precisa traduzir do IR.

### 5. Otimização + Geração de Código

Analisa a IR, aplica otimizações (dead code elimination, inlining, constant folding, loop unrolling) e gera código de máquina — frequentemente **mais eficiente** do que o que o humano escreveu. Na geração de código, um dos problemas mais difíceis é a **alocação de registradores**: a CPU tem poucos registradores, então o compilador decide quais variáveis ficam neles (tipicamente as usadas em loop) e quais vão para a stack (uso único). O assembler traduz para bytes (object file); o linker resolve referências externas e produz o executável — ver [[wiki/concepts/pipeline-de-compilacao]] para o detalhamento dessa fase final.

## Compilador vs Interpretador

| | Compilador | Interpretador |
|---|---|---|
| **Quando traduz** | Antes da execução (offline) | Durante a execução (online) |
| **Output** | Executável ou bytecode | Executa diretamente |
| **Velocidade** | Mais rápido em runtime | Mais lento — traduz linha por linha |
| **Flexibilidade** | Menor (precisa recompilar) | Maior (executa código dinâmico) |
| **Exemplos** | C, C++, Rust, Go | Python, Ruby, JavaScript (Node) |

## O meio-termo: Bytecode + VM

Java e C# compilam para um **código intermediário** (bytecode) que roda numa **máquina virtual** (JVM, .NET CLR). Portabilidade sem abrir mão de otimização JIT (Just-In-Time compilation).

```
Java source → javac → .class (bytecode) → JVM → código de máquina nativo (JIT)
```

Bytecode é sequencial e compacto, o que o torna mais rápido de executar do que percorrer uma AST nó por nó — e mais simples de implementar do que um compilador nativo completo (que exige lidar com registradores e alocação de memória por arquitetura de CPU). Python (CPython) e Lua (Lua VM) seguem o mesmo modelo. Um JIT identifica em runtime as partes do código mais executadas ("hot paths") e as compila para código nativo enquanto o programa roda, combinando a portabilidade do bytecode com performance próxima da nativa nos trechos que importam.

## Decisões de design que antecedem o pipeline

O pipeline lexer → parser → AST → codegen é o *mecanismo*. Antes dele, quem projeta uma linguagem decide: qual [[wiki/concepts/sistema-de-tipos|sistema de tipos]] usar (estática/dinâmica/inferência), qual [[wiki/concepts/gerenciamento-de-memoria|modelo de gerenciamento de memória]] (manual/GC/ownership) e como a [[wiki/concepts/gramatica-formal-ebnf|gramática formal]] resolve ambiguidade via precedência e associatividade. Essas escolhas não são independentes — o propósito da linguagem (controle de hardware vs. produtividade vs. segurança de memória) determina em cascata as demais.

## Análise além de tipos: o borrow checker do Rust

Análise semântica normalmente verifica tipos, escopo e aridade. Rust adiciona uma passada extra que a maioria dos compiladores não tem: o **borrow checker**, que verifica se todo empréstimo de referência (`&`/`&mut`) respeita ownership e exclusividade, e se nenhuma referência sobrevive (*outlives*) o valor que aponta (*lifetime*). É essa passada adicional — não o pipeline lexer→parser→codegen em si — que torna Rust capaz de rejeitar use-after-free e data races antes da primeira linha rodar. Ver [[wiki/concepts/rust-ownership-borrowing-lifetimes]].

## Relação com abstração

O compilador é a [[abstracao]] que permite escrever `let x = 10` e não se preocupar com registradores, pilha de execução ou endereços de memória. É uma das camadas mais importantes da hierarquia de abstrações.

## Relação com outros conceitos

- [[abstracao]] — compilador é a abstração que separa linguagem humana de linguagem de máquina
- [[logica-booleana]] — o output final são instruções que operam em bits via portas lógicas
- [[recursao]] — parsers recursivos descendentes são implementações clássicas de analisadores sintáticos

## Confiar na "Caixa Mágica" Não É Novidade da IA

[[wiki/sources/code-was-never-the-hard-part-reacao-lucas-montana]] traz um relato em primeira pessoa (engenheiro de 15 anos em assembly migrando para C) de que "confiar no compilador" já foi, na sua época, tão desconfortável quanto "confiar na IA" é hoje — a ponto de o próprio engenheiro ter que escrever código só para auditar a qualidade do assembly gerado pelo compilador, porque os compiladores da época eram pouco confiáveis. A fonte usa isso para argumentar que gerar código via LLM é mais uma camada em cima da mesma cadeia (código-fonte → compilador/interpretador → bytecode/máquina virtual → linguagem de máquina), não uma substituição dela — ver [[wiki/concepts/linguagem-natural-como-camada-de-abstracao]].

## Fundamentos de Runtime como Recomendação para Iniciantes

[[wiki/sources/o-que-estudar-guia-para-iniciantes-andre-casciotti]] recomenda, para quem está começando (ou mesmo experiente sem essa base), estudar o pipeline de compilação da própria linguagem escolhida e a VM que a executa — no caso do C#, Roslyn (compilador) e a CLR/GC (ver [[wiki/concepts/clr-e-garbage-collector]]) — não em profundidade teórica isolada, mas em paralelo com a prática, deixando os assuntos "pipocarem" conforme erros de build, warnings do compilador ou problemas de performance aparecem no dia a dia.

## Overhead de runtime

Compilado direto para máquina (C) vs interpretador/VM/GC: ver [[wiki/concepts/custo-de-abstracao-em-runtime]].

## Sass como compilador de CSS (FrontPUSH)

Em [[wiki/sources/frontpush-instalacao-sass-live-sass-compiler-scout-app]], o Sass é compilado de `.scss` para `.css` pelo [[wiki/entities/live-sass-compiler]] ou pelo [[wiki/entities/scout-app]], com aviso "quando tiver algum erro" e um source map ao lado. É compilação fonte-para-fonte (transpilação), no sentido de [[wiki/concepts/pipeline-de-compilacao]].

## V8: "interpretador" ou compilador?

Em [[wiki/sources/jstack-como-funciona-o-nodejs]], o [[wiki/entities/v8|V8]] é "um interpretador de código JavaScript", como um tradutor entre um brasileiro e um japonês. Ele interpreta bytecode (Ignition) e compila JIT para código de máquina (Sparkplug, Maglev, TurboFan) `[skill: lang-dynamic]`, então a fronteira entre interpretador e compilador não é binária.

## Key sources

- [[wiki/sources/code-was-never-the-hard-part-reacao-lucas-montana]]
- [[wiki/sources/o-que-estudar-guia-para-iniciantes-andre-casciotti]] — recomendação de estudar compilador/IDE/runtime em paralelo com a prática, por demanda; ver [[wiki/concepts/clr-e-garbage-collector]] — paralelo assembly→C como precedente histórico de "confiar na caixa mágica"; Java/Kotlin→bytecode→JVM como exemplo de que a linguagem de alto nível não é "a linguagem que fala com a máquina"
- [[wiki/sources/10-conceitos-fundamentais-computacao]]
- [[wiki/sources/como-criar-uma-linguagem-de-programacao]] — decisões de design (propósito, gramática, tipos, memória, ecossistema) que antecedem e envolvem o pipeline de compilação
- [[wiki/sources/como-um-compilador-transforma-codigo-em-instrucoes-de-maquina]] — detalhamento da análise semântica (tabela de símbolos), da IR como forma atômica que evita explosão N×M, e da alocação de registradores na geração de código
- [[wiki/sources/rust-por-que-tanto-hype-ownership-borrowing-lifetimes]] — borrow checker como passada de análise semântica adicional, própria de Rust
- [[wiki/sources/c-linguagem-do-futuro-na-era-da-ia-bora-tomar-cafe]] — compilação nativa vs runtime: argumento de overhead
- [[wiki/sources/c-linguagem-do-futuro-ia-assembly-opcode-safe-source-ricardo-albuquerque]] — o que se perde ao dispensar o compilador (IA gerando assembly/opcode direto)
- [[wiki/sources/jstack-como-funciona-o-nodejs]]: V8 chamado de interpretador; na prática, JIT

## Estrutura léxica do JavaScript

Em [[wiki/sources/javascript-ninja-estrutura-lexica]], as regras que o lexer de JavaScript aplica: case sensitive, comentários descartados, literais, identificadores e palavras reservadas ([[wiki/concepts/estrutura-lexica-javascript]]).

## Key sources (adição 2026-10-14)

- [[wiki/sources/por-que-c-e-alto-nivel-abstracao-portabilidade-hardware]] — compilador como carregador do peso da portabilidade (um por arquitetura); limite: não gera de forma consistente certas instruções otimizadas
- [[wiki/sources/frontpush-instalacao-sass-live-sass-compiler-scout-app]]: Sass compilado para CSS (FrontPUSH)
- [[wiki/sources/javascript-ninja-estrutura-lexica]]: JavaScript Ninja, semana 2, vídeo 03: regras léxicas de JavaScript (o que o lexer aplica)
- [[wiki/sources/arquitetura-limpa-otavio-lemos-aula-5-breve-historia-da-computacao]]: Grace Hopper (1951) e o compilador FORTRAN (1957) na linha do tempo

## No Curso Java COMPLETO (Nelio Alves)

Versão introdutória do mesmo quadro: o compilador transforma [[wiki/concepts/codigo-fonte-e-codigo-objeto|código fonte em código objeto]] fazendo análise léxica (ortografia) e sintática (gramática), e aborta se houver erro. A aula 05 separa três [[wiki/concepts/modelos-de-execucao]] (compilação, interpretação, híbrida com [[wiki/concepts/bytecode]] e [[wiki/concepts/maquina-virtual]]), que batem com as seções "Compilador vs Interpretador" e "meio-termo" acima. O curso omite a análise semântica, chama o linker de "gerador de código" e classifica PHP, JavaScript e Python como interpretadas puras; a seção V8 desta página já mostra por que essa fronteira não é binária. O exemplo léxico do curso (`maim` no lugar de `main`) é, para o lexer, um identificador válido ([[wiki/sources/curso-java-completo-cap-02-03-linguagem-de-programacao-lexica-sintatica]]).

## Key sources (adição 2026-12-07)

- [[wiki/sources/curso-java-completo-cap-02-02-o-que-e-preciso-para-fazer-um-programa-de-computador]]: compilador como terceira das quatro necessidades
- [[wiki/sources/curso-java-completo-cap-02-03-linguagem-de-programacao-lexica-sintatica]]: léxica × sintática pela analogia escolar
- [[wiki/sources/curso-java-completo-cap-02-05-compilacao-interpretacao-codigo-fonte-codigo-objeto-maquina-virtual]]: compilação, interpretação, abordagem híbrida, demos no Code::Blocks e no Eclipse
- [[wiki/sources/curso-java-completo-cap-02-slides-conceitos-de-programacao]]: os três diagramas
