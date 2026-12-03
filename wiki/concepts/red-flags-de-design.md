---
type: concept
title: "Red Flags de Design"
aliases: ["design red flags", "sinais de alerta de design", "code smell (ousterhout)"]
date_created: 2026-07-10
date_updated: 2026-12-03
source_count: 17
tags: [design, code-review, ousterhout, complexidade, qualidade]
skill: tech-mentor-backend
status: draft
---

# Red Flags de Design

## TL;DR

Método prático de [[wiki/entities/john-ousterhout]] para reconhecer complexidade desnecessária: um red flag é um sinal de que um trecho de código provavelmente é mais complicado do que precisa ser. Ao ver um, a resposta é parar e procurar um design alternativo que elimine o problema — mesmo que isso exija testar várias alternativas antes de achar uma boa.

## Por que via code review, não introspecção

Princípios de design abstratos são difíceis de aplicar olhando só para o próprio código — é mais fácil ver problemas de design no código de outra pessoa do que no próprio. Por isso o método recomendado é usar os red flags durante [[wiki/concepts/code-review]]: identificar o sinal, sugerir a melhoria, e no processo se expor a novas abordagens de design.

## O ciclo de aprendizado

1. Ver o red flag (ou no próprio código, ou revisando o de outra pessoa).
2. Parar e procurar um design alternativo que elimine o problema — não aceitar o primeiro que aparece.
3. Testar várias alternativas se necessário; quanto mais alternativas testadas antes de corrigir, mais se aprende.
4. Com o tempo, o código tende a ter cada vez menos red flags, e a experiência revela novos red flags não catalogados previamente.

## Limite do princípio

Todo red flag e todo princípio de design tem exceções — levar qualquer ideia ao extremo tipicamente piora o resultado. Design bonito é equilíbrio entre ideias concorrentes, não aplicação mecânica de regras.

## Catálogo completo (Summary of Red Flags, apêndice do livro)

[[wiki/sources/filosofia-do-design-de-software-livro-completo]] traz, no apêndice final, a lista consolidada de todos os red flags nomeados ao longo do livro. Reproduzida aqui (paráfrase, não citação literal) por ser referência prática de consulta rápida durante code review:

| Red Flag | O que sinaliza | Capítulo |
|---|---|---|
| **Shallow Module** | Interface de uma classe/método não é muito mais simples que sua implementação | 4 |
| **Information Leakage** | Uma decisão de design se reflete em múltiplos módulos | 5 |
| **Temporal Decomposition** | Estrutura do código segue a ordem de execução, não o conhecimento necessário | 5 |
| **Overexposure** | API força quem usa um recurso comum a conhecer recursos raramente usados | 5 |
| **Pass-Through Method** | Um método só repassa argumentos para outro de assinatura quase idêntica | 7 |
| **Repetition** | Um trecho de código não trivial se repete várias vezes | 9 |
| **Special-General Mixture** | Código de propósito especial não está separado do código de propósito geral | 9 |
| **Conjoined Methods** | Dois métodos têm tantas dependências entre si que só dá para entender um lendo o outro | 9 |
| **Comment Repeats Code** | Toda a informação do comentário já é óbvia a partir do código ao lado | 13 |
| **Implementation Documentation Contaminates Interface** | Comentário de interface descreve detalhes de implementação desnecessários para quem só usa a coisa documentada | 13 |
| **Vague Name** | Nome de variável/método é tão genérico que não carrega informação útil | 14 |
| **Hard to Pick Name** | É difícil achar um nome preciso e intuitivo para algo — sinal de que o design subjacente pode não estar limpo | 14 |
| **Hard to Describe** | Para ser completo, o comentário de uma variável ou método precisa ser longo | 15 |
| **Nonobvious Code** | O comportamento ou significado de um trecho de código não é fácil de entender rapidamente | 18 |

## Linhagem paralela: Code Smells (Fowler)

[[wiki/concepts/code-smells]] é o vocabulário equivalente da linhagem Fowler/*Refactoring*, não uma continuação direta deste catálogo de Ousterhout. Os dois compartilham o mesmo espírito central — um sinal a investigar, não uma regra determinística a aplicar cegamente — e há sobreposição parcial de conteúdo: **Repetition** (red flag, item da tabela acima) cobre o mesmo território que [[wiki/concepts/dry]]; **Information Leakage** é próximo de [[wiki/concepts/feature-envy]] (uma classe acessando dados internos de outra); **Vague Name** e **Hard to Pick Name** se sobrepõem parcialmente com o smell "números mágicos" quando o problema é falta de um nome, não falta de nome preciso. Nenhum dos dois catálogos é subconjunto do outro — cada um nomeia sinais que o outro não cobre (ex.: [[wiki/concepts/god-object]], [[wiki/concepts/data-clumps]] e [[wiki/concepts/primitive-obsession]] não aparecem nesta lista de red flags).

## Shallow Module na Prática: A API de I/O do Java

[[wiki/sources/filosofia-design-software-podcast-eduardo-matos-otavio-santana-mauricio-linhares]] traz um exemplo real e recorrente do red flag **Shallow Module** citado como referência até hoje pelo comitê executivo do Java: a API de I/O (`java.io`) exige compor manualmente uma cadeia de classes (`FileInputStream` → `BufferedInputStream` → `ObjectInputStream`) para uma operação comum — abrir e ler um arquivo com buffer — porque foi desenhada priorizando opções de otimização sobre um caminho simples para o caso comum. Ver detalhamento em [[wiki/concepts/modulo-profundo]].

## Relação com outros conceitos

- [[wiki/concepts/code-review]] — o veículo prático recomendado para exercitar o reconhecimento de red flags.
- [[wiki/concepts/modulo-profundo]] — módulo raso é, na prática, um dos red flags mais citados no livro (interface complexa demais para a funcionalidade que expõe).
- [[wiki/concepts/complexidade-acidental]] — red flags são heurísticas para detectar complexidade acidental antes que ela se acumule.
- [[wiki/concepts/ocultamento-de-informacao]] — Information Leakage e Temporal Decomposition são os red flags específicos desse conceito.
- [[wiki/concepts/comentarios-como-ferramenta-de-design]] — Comment Repeats Code, Implementation Documentation Contaminates Interface e Hard to Describe são os três red flags de comentários.
- [[wiki/concepts/naming]] — Vague Name e Hard to Pick Name. O texto do cap. 14 ([[wiki/sources/filosofia-do-design-de-software-cap-14-escolhendo-nomes]]) confirma os dois quadros, traduzidos como **Nome Vago** e **Dificuldade em Escolher o Nome** ("Sinal de Alerta" nos dois).
- [[wiki/concepts/sintomas-de-complexidade-ousterhout]] — red flags detectam as causas estruturais que produzem os três sintomas (change amplification, cognitive load, unknown unknowns).

## "Sinais de alerta" na tradução revisada

[[wiki/sources/filosofia-do-design-de-software-cap-01-traducao-revisada]] traduz *red flags* como "sinais de alerta". Uma nota do tradutor os define como "antipadrões ou cheiros no código (*code smells*)". Isso vai além do livro: pela seção "Linhagem paralela" acima, os dois catálogos só se sobrepõem em parte, e vários red flags (Pass-Through Method, Conjoined Methods, Comment Repeats Code) não têm smell equivalente em Fowler. A mesma tradução preserva o aparte de Ousterhout pedindo novos sinais aos leitores, de modo que o catálogo é aberto por intenção do autor.

## O quadro de Módulo Raso no texto do cap. 4

[[wiki/sources/filosofia-do-design-de-software-cap-04-modulos-devem-ser-profundos]] traz o quadro do sinal de alerta em primeira mão (4.5): módulo raso é aquele "cuja interface é complicada em relação à funcionalidade que ele fornece", e o benefício de não aprender como ele funciona por dentro é anulado pelo custo de aprender a interface. Fecha com "módulos pequenos tendem a ser rasos". O exemplo que o livro põe junto do quadro é o método `addNullValueForAttribute`, de uma linha só. O I/O do Java, que a seção acima atribui a este red flag a partir do podcast, aparece no livro na 4.7 como [[wiki/concepts/classite]] e como falha em tornar o caso comum simples. As duas leituras são compatíveis, porque a classite produz classes rasas.

## Os três quadros do cap. 5 no texto (2026-11-25)

[[wiki/sources/filosofia-do-design-de-software-cap-05-ocultacao-de-informacao-e-vazamento]] traz os quadros de **Vazamento de Informação**, **Decomposição Temporal** e **Superexposição** ([[wiki/concepts/decomposicao-temporal]], [[wiki/concepts/ocultamento-de-informacao]]). O texto chama o vazamento de "um dos principais sinais de alerta" e diz que a melhor habilidade de um designer é ter alta sensibilidade a ele. Duas notas da tradução: os dois primeiros quadros saem como "Sinal de Alerta" e o terceiro como "Bandeira Vermelha", embora o original use *Red Flag* nos três; e cada quadro aparece uma seção depois do tema (vazamento na 5.3, decomposição temporal na 5.4), provável efeito do layout do livro.

## Cap. 6: "sinal de alerta" sem quadro (2026-11-26)

[[wiki/sources/filosofia-do-design-de-software-cap-06-modulos-de-proposito-geral-sao-mais-profundos]] chama de "sinal de alerta" um método projetado para um uso particular, como `backspace` (6.5), e trata a mistura de código geral e específico no desfazer (6.7). O capítulo não tem quadro de *red flag*. A mistura ganha quadro no cap. 9 (*Special-General Mixture*, na tabela acima). Ver [[wiki/concepts/modulo-de-proposito-geral]].

## Cap. 7: o quadro do Método de Repasse (2026-11-27)

[[wiki/sources/filosofia-do-design-de-software-cap-07-camada-diferente-abstracao-diferente]] traz o quadro: método que não faz nada além de passar os argumentos para outro, geralmente com a mesma API, sinal de divisão de responsabilidade pouco clara. Ver [[wiki/concepts/metodo-de-repasse]]. A introdução do capítulo também chama de *red flag* camadas adjacentes com abstrações semelhantes ([[wiki/concepts/camada-diferente-abstracao-diferente]]), mas sem quadro próprio; decorators em excesso e variáveis de passagem são tratados como formas do mesmo problema, também sem quadro.

## Cap. 9: três quadros (2026-12-01)

[[wiki/sources/filosofia-do-design-de-software-cap-09-melhor-juntos-ou-melhor-separados]] traz os três quadros que a tabela acima atribui ao cap. 9: **Repetição** (o mesmo trecho várias vezes indica que as abstrações certas não foram achadas), **Mistura de Específico com Geral** (mecanismo geral com código especializado vaza para o caso de uso) e **Métodos Siameses** ([[wiki/concepts/metodos-siameses]]). Na tradução, os dois primeiros saem uma seção depois do tema (9.4 e 9.5), o mesmo deslocamento do cap. 5. A tradução chama *Conjoined* de "Siameses" na 9.7 e "unidas" na 9.8.

## Cap. 11: sinal de alerta sem quadro (2026-12-01)

[[wiki/sources/filosofia-do-design-de-software-cap-11-projete-duas-vezes]] chama de "sinal de alerta (*red flag*)" o fato de as interfaces por linhas e por caracteres exigirem manipulação de texto extra no chamador. Não há quadro nem item no catálogo; o raciocínio é o de [[wiki/concepts/puxar-complexidade-para-baixo]]. O último parágrafo repete o argumento do ciclo de aprendizado acima: comparar alternativas ensina quais fatores tornam um design melhor. Ver [[wiki/concepts/projetar-duas-vezes]].

## Cap. 13: os dois quadros de comentários (2026-12-02)

[[wiki/sources/filosofia-do-design-de-software-cap-13-comentarios-devem-descrever-o-que-nao-e-obvio]] traz os quadros **Comentário Repete o Código** (13.2: a informação já é óbvia no código ao lado, por exemplo quando o comentário usa as palavras do nome) e **Documentação de Implementação Contamina a Interface** (13.5: o comentário de interface descreve detalhes de implementação desnecessários para usar a coisa). A tradução chama o primeiro de "Sinal de Alerta" e o segundo de "Alerta Vermelho", a mesma variação dos caps. 5 e 9. *Hard to Describe* não aparece no cap. 13, o que confirma a tabela acima (cap. 15) e corrige o resumo do livro completo.

## Cap. 15: Difícil de Descrever (2026-12-02)

[[wiki/sources/filosofia-do-design-de-software-cap-15-escreva-os-comentarios-primeiro]] traz o quadro **Difícil de Descrever** (15.3): o comentário de um método ou variável deve ser simples e completo; se é difícil escrevê-lo assim, o design daquilo que se descreve pode ter problema. Confirma a linha da tabela acima (cap. 15). A tradução usa "Sinal de Alerta", com o título em `###` dentro da citação. É o par, para comentários, do **Dificuldade em Escolher o Nome** do cap. 14; a ressalva do próprio capítulo é que o sinal só funciona se o comentário for completo e claro.

## Cap. 18: Código Não Óbvio (2026-12-03)

[[wiki/sources/filosofia-do-design-de-software-cap-18-codigo-deve-ser-obvio]] traz o quadro **Código Não Óbvio** (18.2): se significado e comportamento não se entendem numa leitura rápida, falta ao leitor informação importante. A tradução usa "Sinal de Alerta", com emojis 🚩 no título. Confirma a última linha da tabela acima (cap. 18). O resumo do livro completo não tem claim do cap. 18; esta linha era o único rastro dele na wiki. A introdução do capítulo repete o argumento desta página: é mais fácil ver o não óbvio no código dos outros, então quem decide é o review.

## Cap. 20: o sinal de alerta no `Buffer` (2026-12-03)

[[wiki/sources/filosofia-do-design-de-software-cap-20-projetando-para-desempenho]] não traz quadro novo. A 20.4 aplica o sinal de camadas adjacentes com a mesma abstração (cap. 7) ao código original do `Buffer::alloc` do RAMCloud: três métodos de assinatura idêntica, um deles quase repasse. É o único sinal de alerta nomeado no capítulo, e ali ele aparece como problema de desempenho e de design ao mesmo tempo.

## Cap. 22: os sinais de alerta na conclusão (2026-12-03)

[[wiki/sources/filosofia-do-design-de-software-cap-22-conclusao]] cita três exemplos de sinais de alerta: vazamento de informações (Information Leakage, cap. 5), nomes genéricos demais (Vague Name, cap. 14) e "condições de erro desnecessárias". A terceira não tem quadro no catálogo acima: o cap. 10 a trata como técnica ([[wiki/concepts/definir-erros-para-fora-da-existencia]]). Na conclusão, "sinal de alerta" está em sentido largo.

## Key Sources

- [[wiki/sources/filosofia-do-design-de-software-introducao]]
- [[wiki/sources/filosofia-do-design-de-software-livro-completo]] — catálogo completo dos 14 red flags nomeados no livro (apêndice "Summary of Red Flags")
- [[wiki/sources/9-code-smells-como-identificar-codigo-ruim]] — catálogo paralelo de 9 code smells (linhagem Fowler), com sobreposição parcial (Repetition ≈ DRY, Information Leakage ≈ feature envy) mas cobrindo sinais distintos (god object, data clumps, primitive obsession)
- [[wiki/sources/filosofia-design-software-podcast-eduardo-matos-otavio-santana-mauricio-linhares]] — exemplo real recorrente de Shallow Module (API de I/O do Java), citado pelo comitê executivo do Java como erro de design reconhecido
- [[wiki/sources/filosofia-do-design-de-software-cap-01-traducao-revisada]] — tradução revisada da 1.1; a N.T. iguala red flags a code smells (discutido acima)
- [[wiki/sources/filosofia-do-design-de-software-cap-04-modulos-devem-ser-profundos]] — quadro de Módulo Raso (4.5) e seu exemplo original, `addNullValueForAttribute`
- [[wiki/sources/filosofia-do-design-de-software-cap-05-ocultacao-de-informacao-e-vazamento]] — texto dos quadros Vazamento de Informação, Decomposição Temporal e Superexposição
- [[wiki/sources/filosofia-do-design-de-software-cap-06-modulos-de-proposito-geral-sao-mais-profundos]] — método de uso único como sinal de alerta; origem da *Special-General Mixture*
- [[wiki/sources/filosofia-do-design-de-software-cap-07-camada-diferente-abstracao-diferente]] — quadro Método de Repasse (7.1); camadas semelhantes como sinal sem quadro
- [[wiki/sources/filosofia-do-design-de-software-cap-09-melhor-juntos-ou-melhor-separados]] — texto dos quadros Repetição, Mistura de Específico com Geral e Métodos Siameses
- [[wiki/sources/filosofia-do-design-de-software-cap-11-projete-duas-vezes]] — complexidade deixada para o chamador como sinal de alerta sem quadro; comparar alternativas como aprendizado
- [[wiki/sources/filosofia-do-design-de-software-cap-13-comentarios-devem-descrever-o-que-nao-e-obvio]] — texto dos quadros Comentário Repete o Código e Documentação de Implementação Contamina a Interface
- [[wiki/sources/filosofia-do-design-de-software-cap-14-escolhendo-nomes]] — texto do cap. 14: Vague Name e Hard to Pick Name
- [[wiki/sources/filosofia-do-design-de-software-cap-15-escreva-os-comentarios-primeiro]] — texto do quadro Difícil de Descrever (15.3)
- [[wiki/sources/filosofia-do-design-de-software-cap-18-codigo-deve-ser-obvio]] — texto do quadro Código Não Óbvio (18.2)
- [[wiki/sources/filosofia-do-design-de-software-cap-20-projetando-para-desempenho]] — cap. 20: assinaturas idênticas em três camadas do `Buffer` (sem quadro novo)
- [[wiki/sources/filosofia-do-design-de-software-cap-22-conclusao]] — cap. 22: vazamento, condições de erro desnecessárias e nomes genéricos; a segunda sem quadro no catálogo
