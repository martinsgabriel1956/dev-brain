---
type: source
title: "A Filosofia do Design de Software — Cap. 12: Por Que Escrever Comentários? As Quatro Desculpas"
aliases: ["philosophy of software design cap 12", "ousterhout capítulo 12", "why write comments", "as quatro desculpas", "por que escrever comentários"]
date_created: 2026-12-01
date_updated: 2026-12-02
source_file: /home/gabriel-martins/Documentos/dev-brain/raw/filosofia-do-design-de-software-cap-12-por-que-escrever-comentarios.md
source_url: ""
author: "John Ousterhout (tradução do usuário)"
date_published: "2018 (1ª ed.), 2021 (2ª ed.)"
date_ingested: 2026-12-01
source_count: 0
tags: [design, ousterhout, traducao, comentarios, documentacao, abstracao, complexidade, clean-code]
skill: tech-mentor-backend
status: stable
---

## TL;DR

Tradução do usuário do capítulo 12 de *A Philosophy of Software Design*, de [[wiki/entities/john-ousterhout]], o primeiro dos capítulos sobre documentação (12 a 16). A tese: comentários são parte do design, não um acessório. Sem eles não há abstração, porque a declaração de um método não diz o bastante para quem chama. O capítulo rebate as quatro desculpas para não comentar: "código bom é autodocumentado" (12.1), "não tenho tempo" (12.2, custo de no máximo ~10% do tempo), "comentários ficam desatualizados" (12.3) e "todos os comentários que vi são inúteis" (12.4, a única com mérito). A 12.5 liga a documentação aos sintomas do cap. 2: ela reduz a carga cognitiva e as incógnitas desconhecidas, não a amplificação de mudanças. A 12.6 cita *Clean Code* ("comentários são sempre falhas") e responde que essa visão incentiva uma atitude ruim. Corrige um número da wiki: o custo é ~10%, não ~5% ([[wiki/concepts/comentarios-como-ferramenta-de-design]]). Continua o cap. 11 ([[wiki/sources/filosofia-do-design-de-software-cap-11-projete-duas-vezes]]). O cap. 13, sobre como escrever bons comentários, está em [[wiki/sources/filosofia-do-design-de-software-cap-13-comentarios-devem-descrever-o-que-nao-e-obvio]].

## Key Claims

**Claim:** A documentação no código tem papel fundamental no design: ajuda a entender o sistema, é necessária para a abstração ("sem comentários, não é possível ocultar a complexidade") e, escrita do jeito certo, melhora o design. Um bom design perde muito do valor se for mal documentado.
**Evidence:** Introdução, primeiro parágrafo. A melhoria do design pela escrita fica para o cap. 15 ([[wiki/concepts/comentarios-como-ferramenta-de-design]]).
**Confidence:** alta.

**Claim:** Muito código em produção quase não tem comentários. Mesmo em equipes que valorizam documentação, comentar é visto como trabalho maçante e os desenvolvedores não sabem escrevê-los, então a documentação sai medíocre. O autor acha que equipes que documentam estão aumentando "gradualmente".
**Evidence:** Introdução, segundo parágrafo. Impressão do autor ("parece"), sem dado.
**Confidence:** alta quanto ao texto; a tendência é impressão.

**Claim:** O autor quer convencer de três coisas nos caps. 12 a 16: bons comentários fazem grande diferença na qualidade do software; não é difícil escrevê-los; e escrever comentários pode ser divertido.
**Evidence:** Introdução, terceiro parágrafo. O cap. 13 trata de como escrever bons comentários, o 14 de nomes ([[wiki/concepts/naming]]), o 15 de comentários primeiro e o 16 de manutenção.
**Confidence:** alta.

**Claim:** "Código bom é autodocumentado" é um mito. Bons nomes reduzem a necessidade de comentários, mas muita informação de design não cabe no código: só a parte formal da interface (assinaturas) é especificável; a descrição de alto nível do que um método faz, o significado do resultado, a justificativa de uma decisão de arquitetura e as condições em que faz sentido chamar um método só podem ir em comentários.
**Evidence:** 12.1, primeiro parágrafo ("um mito delicioso, como o boato de que sorvete faz bem para a saúde"). É a divisão formal/informal do cap. 4 ([[wiki/concepts/interface-formal-e-informal]]).
**Confidence:** alta.

**Claim:** "Leia o código do método" não serve de documentação. Deduzir a interface lendo a implementação é demorado e doloroso. E quem escreve esperando que leiam a implementação tende a encurtar cada método e dividir os não triviais, o que gera muitos métodos rasos sem tornar o código mais fácil de ler, porque o leitor precisa entender os métodos aninhados para entender o de cima. Em sistemas grandes isso não é prático.
**Evidence:** 12.1, segundo parágrafo. Liga a falta de comentários à proliferação de [[wiki/concepts/modulo-profundo|métodos rasos]] e à crítica da regra de N linhas ([[wiki/concepts/comprimento-de-funcao]]); o cap. 9 retoma o ponto contra *Clean Code*.
**Confidence:** alta quanto ao texto; o mecanismo é argumento do autor, sem dado.

**Claim:** Comentários são fundamentais para as abstrações. Se o usuário precisa ler o código para usar um método, não há abstração. Sem comentários, a única abstração é a declaração (nome, nomes e tipos dos argumentos e do resultado), que não diz o bastante. Exemplo: um método de *substring* com `start` e `end` não diz se `end` está incluído nem o que acontece se `start > end`.
**Evidence:** 12.1, terceiro parágrafo, com remissão ao cap. 4 ([[wiki/concepts/abstracao]]). O mesmo `substring` aparece no cap. 10.5 como exemplo de erro definido para fora da existência ([[wiki/concepts/definir-erros-para-fora-da-existencia]]); lá, o comportamento com índices fora do intervalo é exatamente o que a declaração não conta. Leitura da wiki: em Java, `String.substring(begin, end)` exclui `end` e lança `IndexOutOfBoundsException` se `begin > end` [external: https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/lang/String.html#substring(int,int); confiança alta, sem fetch], informação que está no Javadoc, não na assinatura.
**Confidence:** alta.

**Claim:** Comentários devem ser escritos em linguagem humana: menos precisa que código, mas mais expressiva, o que permite descrições simples e intuitivas.
**Evidence:** 12.1, fim do terceiro parágrafo. Mesmo argumento da nota de rodapé do cap. 4 contra linguagens de especificação formal ([[wiki/concepts/interface-formal-e-informal]]).
**Confidence:** alta.

**Claim:** "Não tenho tempo": se a documentação puder perder prioridade, ela nunca será escrita, porque projetos estão sempre sob pressão de tempo e sempre haverá algo que parece mais importante.
**Evidence:** 12.2, primeiro parágrafo.
**Confidence:** alta.

**Claim:** O contra-argumento é a mentalidade de investimento: bons comentários fazem diferença enorme na manutenibilidade e se pagam rápido. O custo é pequeno: digitar código provavelmente não passa de 10% do tempo de desenvolvimento; supondo que digitar comentários leve o mesmo tempo (um limite superior seguro), comentar acrescenta no máximo cerca de 10%.
**Evidence:** 12.2, segundo parágrafo, com remissão à "página 15" (a mentalidade de investimento do cap. 3, [[wiki/concepts/programacao-tatica-vs-estrategica]]). A conta é estimativa do autor ("duvido que a resposta seja superior a 10%"), sem dado. Ver Contradições: a wiki dizia ~5%.
**Confidence:** alta quanto ao texto; média quanto ao número.

**Claim:** Os comentários mais importantes (documentação de alto nível de classes e métodos) devem ser escritos durante o design, e o ato de escrevê-los melhora o design; por isso "se pagam imediatamente".
**Evidence:** 12.2, terceiro parágrafo, antecipando o cap. 15 ([[wiki/concepts/comentarios-como-ferramenta-de-design]]).
**Confidence:** alta.

**Claim:** Comentários desatualizados não precisam ser um grande problema. Grandes mudanças na documentação só vêm com grandes mudanças no código, e mudar o código leva mais tempo que mudar a documentação. O cap. 16 trata de organizar a documentação para facilitar a atualização (evitar duplicação, manter a documentação perto do código), e as revisões de código são um bom mecanismo para pegar comentários obsoletos.
**Evidence:** 12.3, parágrafo único. Liga-se a [[wiki/concepts/code-review]] e a [[wiki/concepts/living-documentation]]. A skill registra o mesmo princípio por outro caminho: docs no repositório, "mesma PR que o código", e o antipadrão "O código é a documentação — código não explica o porquê" [skill: tech-mentor-backend, `references/software-craftsmanship.md`, "Developer Onboarding & Documentation as Code"].
**Confidence:** alta quanto ao texto; o argumento de proporcionalidade é do autor, sem dado.

**Claim:** "Todos os comentários que já vi são inúteis" é a desculpa com mais mérito: a maioria da documentação existente é, na melhor das hipóteses, mediana. Mas o problema tem solução, porque escrever boa documentação não é difícil para quem sabe como.
**Evidence:** 12.4, parágrafo único. O "como" fica para os caps. 13 a 16.
**Confidence:** alta.

**Claim:** A ideia geral dos comentários é capturar o que estava na cabeça do projetista e não cabe no código, de detalhes de baixo nível (uma peculiaridade de hardware que justifica um trecho complicado) a conceitos de alto nível (a justificativa de uma classe). Sem isso, quem vem depois precisa deduzir ou adivinhar, com custo de tempo e risco de bugs. Vale também para o próprio autor do código: depois de algumas semanas, ele esquece os detalhes.
**Evidence:** 12.5, primeiro parágrafo. O argumento do "eu do futuro" está em [[wiki/concepts/codigo-para-o-futuro-eu]].
**Confidence:** alta.

**Claim:** Das três manifestações de complexidade do cap. 2, boa documentação ajuda com as duas últimas. Reduz a carga cognitiva, ao dar a informação necessária e permitir ignorar o irrelevante, e reduz as incógnitas desconhecidas, ao esclarecer a estrutura do sistema e o que é relevante para uma mudança. Não diz que ajuda com a amplificação de mudanças.
**Evidence:** 12.5, segundo e terceiro parágrafos. Ver [[wiki/concepts/sintomas-de-complexidade-ousterhout]], [[wiki/concepts/cognitive-load]].
**Confidence:** alta.

**Claim:** Das duas causas de complexidade (dependências e obscuridade), boa documentação esclarece as dependências e elimina a obscuridade.
**Evidence:** 12.5, quarto parágrafo. Ver [[wiki/concepts/causas-de-complexidade-ousterhout]]. Leitura da wiki: a documentação não remove a dependência, só a torna conhecida; ela age sobre a obscuridade nos dois casos.
**Confidence:** alta.

**Claim:** Robert Martin, em *Clean Code*, vê comentários como "na melhor das hipóteses, um mal necessário" e "sempre falhas", que compensam a incapacidade de se expressar no código.
**Evidence:** 12.6, citação em bloco. A frase está no capítulo 4 ("Comments") de *Clean Code* [external: Robert C. Martin, *Clean Code*, 2008, cap. 4; confiança alta, de memória, sem fetch]. Ver [[wiki/entities/uncle-bob]].
**Confidence:** alta.

**Claim:** Ousterhout concorda que um bom design reduz a necessidade de comentários, sobretudo dentro do corpo dos métodos, mas nega que comentários sejam falhas: a informação deles é diferente da do código e hoje não pode ser representada nele. Mesmo que pudesse, não é claro que seria melhor.
**Evidence:** 12.6, segundo parágrafo. A concessão sobre comentários dentro dos métodos concilia o cap. 12 com o "alerta vermelho" da documentação extensa no cap. 2.3 ([[wiki/sources/filosofia-do-design-de-software-cap-02-natureza-da-complexidade]]).
**Confidence:** alta.

**Claim:** Um propósito dos comentários é dispensar a leitura do código: um comentário de interface curto basta para invocar um método. Martin faz o contrário: extrai blocos para métodos sem comentário e usa o nome como substituto, o que gera nomes longos e enigmáticos como `isLeastRelevantMultipleOfNextLargerPrimeFactor`, que informam menos que um bom comentário e obrigam a "redigitar a documentação" a cada chamada.
**Evidence:** 12.6, terceiro parágrafo. O nome vem da refatoração do `PrimeGenerator` em *Clean Code* [external: *Clean Code*, cap. 10, "Classes"; confiança média, de memória, sem fetch]. Ver [[wiki/concepts/naming]].
**Confidence:** alta quanto ao texto.

**Claim:** A filosofia de Martin pode incentivar uma atitude ruim: evitar comentários para não parecer fracassado, e criticar injustamente bons projetistas ("O que há de errado com o seu código para que ele precise de comentários?").
**Evidence:** 12.6, quarto parágrafo. Preocupação do autor ("Eu me preocupo"), sem dado.
**Confidence:** alta quanto ao texto; o efeito é especulação.

## Contradições e nuances com a wiki

- **Correção: ~5% vs. ~10%.** [[wiki/concepts/comentarios-como-ferramenta-de-design]] dizia que comentários "raramente passam de ~5% do tempo total de desenvolvimento, mesmo assumindo metade das linhas sendo comentário". O texto diz que digitar código não passa de ~10% do tempo e que comentar, no limite superior, acrescenta ~10%. Corrigido na página. O resumo do livro completo não traz o número; a origem dos 5% não foi achada. *Achada no ingest do cap. 15: é a 15.5 ([[wiki/sources/filosofia-do-design-de-software-cap-15-escreva-os-comentarios-primeiro]]), que conta código e comentários juntos em ≤10% e os comentários em ≤5%. As duas contas estão no livro, com premissas diferentes.*
- **Desatualização: argumento, não só disciplina.** A mesma página dizia que a desculpa é "mitigável com disciplina". O texto argumenta por proporcionalidade (mudança grande no código, mudança grande no comentário, e o código custa mais) e aponta a revisão de código. Acrescentado.
- **Exemplos do que o código não expressa.** O resumo do livro completo atribui ao cap. 12 "unidades, pré-condições, efeitos colaterais". O cap. 12 cita descrição de alto nível, significado do resultado, justificativa de decisão de arquitetura, condições de chamada e os limites de `substring`. Unidades e efeitos colaterais devem vir do cap. 13; nuance, não erro.
- **Tensão com [[wiki/concepts/comentarios-o-que-nao-o-como]].** A página diz que, se o "como" precisa de comentário, o código deve ser refatorado para ser autoexplicativo. É a posição de *Clean Code* que a 12.6 critica quando vira extração de método no lugar de comentário. Ousterhout concede que bom design reduz comentários dentro dos métodos, mas a 12.5 dá como conteúdo legítimo uma peculiaridade de hardware que justifica código complexo, um "por quê" de baixo nível. As duas fontes concordam no "por quê"; divergem sobre o "como" ser sempre sinal de refatoração.
- **Documentação e amplificação de mudanças.** A 12.5 diz que documentação ajuda com dois dos três sintomas. Nenhuma página da wiki dizia o contrário; registrado em [[wiki/concepts/sintomas-de-complexidade-ousterhout]] para não haver extrapolação.
- **Tradução.** A N.T. justifica "incógnitas desconhecidas" (*unknown unknowns*), já usado na wiki, e "projetista" para *designer*. Os títulos de seção aqui são as próprias desculpas, sem aspas.
- **Sem dados.** Os ~10%, a tendência de equipes que documentam e o efeito da filosofia de Martin sobre programadores são opinião do autor.

## Entities & Concepts Touched

- [[wiki/entities/john-ousterhout]]
- [[wiki/entities/uncle-bob]]
- [[wiki/sources/filosofia-do-design-de-software-livro-completo]]
- [[wiki/sources/filosofia-do-design-de-software-cap-11-projete-duas-vezes]]
- [[wiki/concepts/comentarios-como-ferramenta-de-design]]
- [[wiki/concepts/comentarios-o-que-nao-o-como]]
- [[wiki/concepts/interface-formal-e-informal]]
- [[wiki/concepts/abstracao]]
- [[wiki/concepts/modulo-profundo]]
- [[wiki/concepts/comprimento-de-funcao]]
- [[wiki/concepts/sintomas-de-complexidade-ousterhout]]
- [[wiki/concepts/causas-de-complexidade-ousterhout]]
- [[wiki/concepts/programacao-tatica-vs-estrategica]]
- [[wiki/concepts/naming]]
- [[wiki/concepts/code-review]]
- [[wiki/concepts/codigo-para-o-futuro-eu]]

## Open Questions

- O argumento dos ~10% conta o tempo de digitar. Escrever um bom comentário de interface exige pensar na abstração, e esse tempo o autor parece contar como design (cap. 15). A conta fica justa só se o comentário for escrito durante o design; escrito no fim, custa mais?
- A 12.3 diz que grandes mudanças na documentação só vêm com grandes mudanças no código. Uma mudança pequena de comportamento (trocar `end` exclusivo por inclusivo) invalida o comentário inteiro de interface. O cap. 16 trata disso?
- Com agentes de IA lendo e escrevendo código, "leia a implementação" ficou barato para a máquina, mas não para o humano que revisa. O argumento da 12.1 se fortalece (o comentário vira contexto recuperável, ver [[wiki/concepts/codebase-legibilidade-ia]]) ou enfraquece?

## Raw Quotes

> "sem comentários, não é possível ocultar a complexidade."

> "Se os usuários precisarem ler o código de um método para usá-lo, então não há abstração"

> "Comentários bem escritos não são falhas."

## Nota: o cap. 16 e a pergunta do `end` (2026-12-02)

[[wiki/sources/filosofia-do-design-de-software-cap-16-modificando-codigo-existente]] responde em parte à pergunta aberta sobre a troca de `end` exclusivo por inclusivo: a 16.6 diz que comentários abstratos só mudam com mudanças de comportamento, e essa troca é uma mudança de comportamento na interface. O comentário preciso tem de mudar; a ajuda do cap. 16 é a 16.5, revisar o diff antes do commit para pegar o comentário que ficou para trás.
