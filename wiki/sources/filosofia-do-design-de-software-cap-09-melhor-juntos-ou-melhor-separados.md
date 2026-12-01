---
type: source
title: "A Filosofia do Design de Software — Cap. 9: Melhor Juntos ou Melhor Separados?"
aliases: ["philosophy of software design cap 9", "ousterhout capítulo 9", "better together or better apart", "melhor juntos ou melhor separados"]
date_created: 2026-12-01
date_updated: 2026-12-01
source_file: /home/gabriel-martins/Documentos/dev-brain/raw/filosofia-do-design-de-software-cap-09-melhor-juntos-ou-melhor-separados.md
source_url: ""
author: "John Ousterhout (tradução do usuário)"
date_published: "2018 (1ª ed.), 2021 (2ª ed.)"
date_ingested: 2026-12-01
source_count: 0
tags: [design, ousterhout, traducao, complexidade, modularizacao, clean-code, duplicacao, modulo-profundo, red-flag]
skill: tech-mentor-backend
status: stable
---

## TL;DR

Tradução do usuário do capítulo 9 de *A Philosophy of Software Design*, de [[wiki/entities/john-ousterhout]], com a introdução e as seções 9.1 a 9.9. A pergunta é uma das mais básicas do design: duas partes de funcionalidade ficam juntas ou separadas? Vale para funções, métodos, classes e serviços ([[wiki/concepts/juntar-ou-separar]]). Dividir parece simplificar, porque cada peça fica menor, mas cria custos próprios: mais componentes e interfaces, código para gerenciá-los, distância entre partes dependentes e duplicação. Os indícios de que dois trechos devem ficar juntos são compartilhar informação, serem usados juntos (nos dois sentidos), caberem numa categoria comum e não se entenderem um sem o outro. As regras: juntar quando há informação compartilhada (9.1), quando simplifica a interface (9.2) e para eliminar duplicação (9.3); separar o código de uso geral do de uso específico (9.4). Dois exemplos vão em direções opostas: cursor e seleção ficaram melhores separados (9.5); uma classe de *logging* de métodos de uma linha ficou melhor dissolvida nos pontos de chamada (9.6). A 9.7 leva a pergunta para métodos: o tamanho sozinho raramente justifica dividir, e "cada método deve fazer uma coisa e fazê-la por completo". A 9.8 discorda de *Clean Code* por nome: "A profundidade é mais importante do que o tamanho". Três quadros de sinal de alerta: Repetição, Mistura de Específico com Geral e [[wiki/concepts/metodos-siameses]]. Continua o cap. 8 ([[wiki/sources/filosofia-do-design-de-software-cap-08-puxe-a-complexidade-para-baixo]]). O cap. 10 vem em seguida ([[wiki/sources/filosofia-do-design-de-software-cap-10-defina-os-erros-para-fora-da-existencia]]). O [[wiki/sources/filosofia-do-design-de-software-livro-completo]] já resumia o capítulo; o texto confere e corrige um detalhe (de quem é a regra das 20 linhas).

## Key Claims

### Introdução

**Claim:** A decisão de juntar ou separar se aplica a todos os níveis (funções, métodos, classes, serviços), e o objetivo é reduzir a complexidade do sistema como um todo e melhorar a modularidade. Exemplos de pergunta: o *buffering* fica na classe de E/S de arquivo ou numa classe separada? A análise de uma requisição HTTP fica num método só ou em vários?
**Evidence:** Introdução, primeiro e segundo parágrafos.
**Confidence:** alta.

**Claim:** Subdividir parece o caminho óbvio (componentes menores tendem a ser mais simples), mas cria complexidade que não existia antes: (1) a quantidade de componentes, mais difíceis de acompanhar e achar, e mais interfaces; (2) código adicional para gerenciá-los; (3) separação: componentes dependentes ficam longe uns dos outros, e o desenvolvedor alterna entre eles ou nem sabe da dependência, o que gera *bugs*; (4) duplicação de código que antes existia uma vez só.
**Evidence:** Introdução, lista de quatro itens. O item 3 tem a ressalva: se os componentes forem de fato independentes, a separação é boa, porque deixa focar num por vez. É a mesma contagem do cap. 4, em que a interface é custo ([[wiki/concepts/modulo-profundo]]).
**Confidence:** alta.

**Claim:** Juntar é mais benéfico quando os trechos estão intimamente relacionados. Quatro indícios: compartilham informação (ex.: a sintaxe de um tipo de documento); são usados juntos, de forma bidirecional (o cache de blocos de disco sempre usa *hash table*, mas a *hash table* serve para muito mais, então ficam separados); sobrepõem-se conceitualmente numa categoria de nível mais alto (busca de *substring* e conversão de caixa são manipulação de *strings*); é difícil entender um sem olhar o outro.
**Evidence:** Introdução, segunda lista. O critério "usados juntos nos dois sentidos" é o que distingue dependência de pertencimento: o cache depende da tabela, a tabela não depende do cache. Leitura da wiki: os quatro indícios são uma definição operacional de [[wiki/concepts/coesao]].
**Confidence:** alta.

### 9.1 Reúna o código se a informação for compartilhada

**Claim:** O servidor HTTP da 5.4 tinha um método para ler a requisição do *socket* e outro, em outra classe, para analisá-la. O leitor não conseguia achar o fim da requisição sem fazer quase toda a análise (precisava ler os cabeçalhos para achar o tamanho). Com a informação compartilhada, ler e analisar devem ficar no mesmo lugar; combinadas, as duas classes deram código mais curto e mais simples.
**Evidence:** 9.1. É o exemplo de [[wiki/concepts/decomposicao-temporal]] e vazamento do cap. 5 ([[wiki/concepts/ocultamento-de-informacao]]), agora como regra de agrupamento. A N.T. explica a escolha de "analisar" para *parse*.
**Confidence:** alta.

### 9.2 Agrupe se isso simplificar a interface

**Claim:** Combinar módulos pode dar uma interface mais simples que as originais, sobretudo quando cada um resolvia parte do mesmo problema. No HTTP, a interface que passava a *string* da requisição de um método para o outro desaparece. Combinar também permite fazer coisas automaticamente: se `FileInputStream` e `BufferedInputStream` fossem uma classe só, com *buffer* por padrão, a maioria nem saberia que o *buffer* existe; métodos para desligá-lo ou trocá-lo ficariam lá para quem precisa.
**Evidence:** 9.2. O exemplo do Java I/O é o da 4.7 ([[wiki/concepts/classite]]) e o caso comum simples do cap. 4; aqui vira argumento a favor de juntar.
**Confidence:** alta.

### 9.3 Reunir para eliminar a duplicação

**Claim:** Padrão de código repetido pede reorganização. Primeira forma: extrair para um método e chamar. Funciona melhor quando o trecho é longo e o método tem assinatura simples; com uma ou duas linhas o ganho é pequeno, e se o trecho mexe em muitas variáveis locais a assinatura fica complexa (muitos argumentos por referência) e o valor cai.
**Evidence:** 9.3, primeiro parágrafo. É o [[wiki/concepts/extract-method]] com um critério de custo: a assinatura do método extraído é interface nova. Ver [[wiki/concepts/dry]].
**Confidence:** alta.

**Claim:** Segunda forma: refatorar para que o trecho rode num lugar só. No exemplo, vários pontos de retorno de erro repetem a mesma limpeza (Figura 9.1, três `LOG` idênticos num `switch` de pacotes `DATA`, `GRANT` e `RESEND`); com `goto`, a limpeza vai para o fim do método e cada ponto salta para lá (Figura 9.2). `goto` costuma ser má ideia e gera código indecifrável se usado sem critério, mas serve para escapar de código aninhado.
**Evidence:** 9.3, segundo parágrafo; Figuras 9.1 e 9.2 (no arquivo da tradução, as figuras e o quadro Repetição estão na 9.4). O padrão de saída centralizada com `goto` é a regra do estilo de código do kernel Linux para limpeza em funções com vários pontos de saída [external: https://www.kernel.org/doc/html/latest/process/coding-style.html, seção 7, "Centralized exiting of functions"; sem fetch, confiança alta]. Leitura da wiki: em linguagens com `defer`, `try/finally` ou RAII, o mesmo efeito sai sem `goto`. Os *opcodes* parecem do protocolo de transporte Homa, do grupo do próprio Ousterhout; inferência, confiança média.
**Confidence:** alta quanto ao texto.

### 9.4 Separe o código de uso geral do código de uso específico

**Claim:** Um módulo com mecanismo de uso geral deve oferecer só esse mecanismo: nem código que o especialize para um uso, nem outros mecanismos gerais. O código específico vai para o módulo do propósito em questão. O editor do cap. 6 é o exemplo: operações gerais de texto na classe de texto, "excluir a seleção" na UI; isso eliminou o vazamento e as interfaces extras do design anterior.
**Evidence:** 9.4. Ver [[wiki/concepts/modulo-de-proposito-geral]]. O quadro desse princípio (Mistura de Específico com Geral) aparece na 9.5 na tradução.
**Confidence:** alta.

**Claim:** Quadro **Repetição**: o mesmo trecho (ou quase igual) aparecendo várias vezes é sinal de que as abstrações certas não foram encontradas.
**Evidence:** Quadro na 9.4 da tradução. Ver [[wiki/concepts/red-flags-de-design]].
**Confidence:** alta.

### 9.5 Exemplo: cursor de inserção e seleção (melhor separados)

**Claim:** No editor, o cursor fica sempre numa ponta da seleção e os dois são manipulados juntos (clicar e arrastar define ambos; digitar apaga a seleção e insere no cursor). Uma equipe usou um objeto só: duas posições e booleanos dizendo qual ponta era o cursor e se havia seleção. Ficou pouco prático: o código de cima continuava tratando cursor e seleção como coisas distintas (um método para apagar a seleção, outro para pegar a posição do cursor), e a implementação era mais complexa, porque achar o cursor exigia testar o booleano e escolher a ponta.
**Evidence:** 9.5, primeiros três parágrafos.
**Confidence:** alta.

**Claim:** Separados, uso e implementação ficaram mais simples. Na versão revisada não há classe de seleção nem de cursor: uma classe `Position` (linha e caractere) representa um lugar no arquivo; a seleção são duas `Position` e o cursor uma. `Position` encontrou outros usos no projeto. É também o benefício de uma interface de nível mais baixo e mais geral, do cap. 6.
**Evidence:** 9.5, quarto parágrafo. Leitura da wiki: os indícios da introdução explicam o resultado. Cursor e seleção são usados juntos em algumas operações, mas não compartilham informação que um precise esconder do outro, e cada um se entende sozinho.
**Confidence:** alta.

**Claim:** Quadro **Mistura de Específico com Geral**: um mecanismo de uso geral com código especializado para um uso particular fica mais complicado e vaza informação para o caso de uso; mudanças no caso de uso vão exigir mudanças no mecanismo.
**Evidence:** Quadro na 9.5 da tradução. A N.T. iguala *red flag* a *code smell*, como no cap. 1; a wiki já registrou que os catálogos só se sobrepõem em parte ([[wiki/concepts/red-flags-de-design]], [[wiki/concepts/code-smells]]).
**Confidence:** alta.

### 9.6 Exemplo: classe separada para registro de logs (melhor juntos)

**Claim:** Num projeto de alunos, cada erro era registrado chamando um método de uma classe `NetworkErrorLogger` no fim do arquivo (`logRpcOpenError`, `logRpcSendError`, `logRpcReceiveError`). A separação só acrescentou complexidade: métodos rasos, quase todos de uma linha mas com muita documentação, cada um chamado de um único lugar e tão dependente da chamada que quem lê um alterna para o outro. Melhor pôr o `log` direto onde o erro é detectado, eliminando as interfaces.
**Evidence:** 9.6, com os dois trechos em Java. Ver [[wiki/concepts/modulo-profundo]] e [[wiki/concepts/metodos-siameses]]. Leitura da wiki: o caso mostra que [[wiki/concepts/extract-method]] por "nomear a intenção" pode sair caro quando o nome e a documentação custam mais que a linha que escondem.
**Confidence:** alta.

### 9.7 Dividindo e unindo métodos

**Claim:** O tamanho sozinho raramente é bom motivo para dividir um método, e os desenvolvedores tendem a fragmentar demais (alunos recebem regras como "divida qualquer método com mais de 20 linhas"). Dividir cria interfaces e afasta partes relacionadas. Método longo não é necessariamente ruim: cinco blocos independentes de 20 linhas leem-se um por vez; blocos com interações complexas devem ficar juntos para serem vistos de uma vez. Métodos de centenas de linhas são aceitáveis se a assinatura é simples e a leitura fácil: são profundos.
**Evidence:** 9.7, primeiros três parágrafos.
**Confidence:** alta.

**Claim:** O objetivo ao projetar métodos é a abstração limpa: "Cada método deve fazer uma coisa e fazê-la por completo", com interface simples e profundo. Com essas propriedades, o tamanho provavelmente não importa.
**Evidence:** 9.7, quarto parágrafo (em negrito no texto). O "fazê-la por completo" ecoa "cada módulo deveria resolver um problema por completo" do cap. 8.
**Confidence:** alta.

**Claim:** Há dois jeitos de dividir (Figura 9.3). O melhor é extrair uma subtarefa num método filho (b): o pai mantém a interface original, e a divisão faz sentido se quem lê o filho não precisa saber do pai e quem lê o pai não precisa da implementação do filho; tipicamente o filho é de uso relativamente geral. O segundo é dividir em dois métodos visíveis aos chamadores (c): só vale se o original tinha interface complexa por fazer coisas pouco relacionadas, se cada novo método tem interface mais simples e se a maioria dos chamadores usa só um. Raramente funciona, e o risco é cair em (d): vários métodos rasos que o chamador invoca em sequência passando estado de um para outro.
**Evidence:** 9.7, quinto a sétimo parágrafos, Figura 9.3 em Mermaid. Leitura da wiki com a skill: (d) no nível de serviço é o *smell* **Chatty Services**, "Serviço A faz 10 chamadas síncronas para B para completar 1 operação", cuja correção é consolidar chamadas [skill: tech-mentor-backend, `references/architecture-evolutionary.md`].
**Confidence:** alta.

**Claim:** Unir métodos também simplifica: troca dois rasos por um profundo, elimina duplicação, elimina dependências ou estruturas de dados intermediárias, concentra conhecimento num lugar só, ou simplifica a interface (9.2).
**Evidence:** 9.7, oitavo parágrafo.
**Confidence:** alta.

**Claim:** Quadro **Métodos Siameses** (*Conjoined Methods*): cada método deve ser entendível sozinho; se não dá para entender a implementação de um sem entender a de outro, é sinal de alerta. Vale também para trechos fisicamente separados que só se entendem juntos.
**Evidence:** Quadro na 9.7; N.T. justifica "siameses". Ver [[wiki/concepts/metodos-siameses]].
**Confidence:** alta.

### 9.8 Uma opinião diferente: Clean Code

**Claim:** Em *Clean Code*, Robert Martin defende dividir funções só pelo tamanho, com funções extremamente curtas (até 10 linhas é demais). Citação: a primeira regra é que funções devem ser pequenas, a segunda é que devem ser ainda menores; blocos de `if`/`else`/`while` com uma linha, provavelmente uma chamada; indentação de no máximo um ou dois níveis.
**Evidence:** 9.8, com nota de rodapé (*Clean Code*, Pearson, 2009). A citação confere com o cap. 3 de *Clean Code* [external: Robert C. Martin, *Clean Code*, cap. 3 "Functions"; sem acesso ao texto nesta ingestão, confiança alta pela familiaridade com a passagem]. Ver [[wiki/entities/uncle-bob]].
**Confidence:** alta.

**Claim:** Ousterhout concorda que funções mais curtas costumam ser mais fáceis de entender, mas depois de algumas dezenas de linhas encurtar mais pouco ajuda. A pergunta certa é se dividir reduz a complexidade do sistema: mais funções são mais interfaces, e funções pequenas demais perdem independência e viram "funções unidas" que precisam ser lidas juntas. "A profundidade é mais importante do que o tamanho: primeiro, torne as funções profundas e, em seguida, tente torná-las curtas o suficiente para serem lidas com facilidade. Não sacrifique a profundidade em prol do tamanho."
**Evidence:** 9.8, segundo parágrafo. A N.T. explica "tamanho" para *length* e "funções unidas" para *conjoined functions*.
**Confidence:** alta.

### 9.9 Conclusão

**Claim:** Dividir ou unir se decide pela complexidade: escolha a estrutura com o melhor ocultamento de informação, menos dependências e interfaces mais profundas.
**Evidence:** 9.9, frase única. Junta os caps. 4 (profundidade), 5 (ocultamento) e 2 (dependências como causa de complexidade, [[wiki/concepts/causas-de-complexidade-ousterhout]]).
**Confidence:** alta.

## Contradições e nuances com a wiki

- **Correção ao livro completo: a regra das 20 linhas não é atribuída a Martin.** O resumo em [[wiki/sources/filosofia-do-design-de-software-livro-completo]] põe "todo método > 20 linhas deve ser quebrado" ao lado do desacordo com Martin. No texto, as 20 linhas são critério de sala de aula (9.7); o que o capítulo atribui a Martin é "até mesmo 10 linhas é algo longo demais" (9.8). *Clean Code* também diz que funções quase nunca deveriam passar de 20 linhas [external: *Clean Code*, cap. 3; confiança média, de memória], então o número não é estranho a Martin, mas o livro não liga os dois.
- **Livro completo, critérios de separação.** O resumo diz "separar se as partes são conceitualmente distintas e usadas independentemente". O texto não tem essa regra com essas palavras: a regra explícita de separação é a 9.4 (geral × específico), e "usados juntos" aparece como indício de juntar, com a exigência de ser bidirecional. A leitura do resumo é compatível, mas as palavras são dele.
- **Primeiro dado empírico.** [[wiki/sources/uncle-bob-direito-de-nao-ler-codigo-agentes-ia]] relata que quebrar métodos densos em *helpers* pequenos deu empate num estudo com agentes como leitores, porque a extração redistribui a complexidade. É o argumento da 9.8 medido de forma direcional. A exceção do mesmo estudo (*grepability*) não é contemplada pelo livro.
- **SRP e "uma coisa por completo".** O SRP de Martin fala em uma razão para mudar [skill: tech-mentor-backend, `references/architecture-evolutionary.md`]; a 9.7 de Ousterhout fala em fazer uma coisa **por completo**. As duas cabem juntas: o SRP diz onde cortar, Ousterhout diz para não cortar abaixo do ponto em que a peça ainda se entende sozinha. O desacordo real dos dois é o tamanho como critério. Leitura da wiki. Ver [[wiki/concepts/single-responsibility-principle]].
- **DRY com custo.** [[wiki/concepts/dry]] já tinha a posição de que repetição pequena pode ser tolerável. A 9.3 dá o critério: extrair vale quando o trecho é longo e a assinatura sai simples; uma ou duas linhas, ou muitas variáveis locais, e o ganho some.
- **`goto` defendido.** A wiki registra `GO TO` não estruturado como *smell* de COBOL legado ([[wiki/concepts/code-smells]]). A 9.3 defende um uso restrito: saltar para um bloco de limpeza único no fim do método. Não é contradição, é o caso estruturado contra o não estruturado.
- **Layout da tradução.** As Figuras 9.1 e 9.2 e o quadro Repetição estão no arquivo da 9.4, embora o texto que os chama seja da 9.3; o quadro Mistura de Específico com Geral está na 9.5, embora o tema seja da 9.4. Mesmo deslocamento de uma seção já visto no cap. 5, provável efeito do layout do livro.
- **Tradução: *conjoined*.** A 9.7 traduz *Conjoined Methods* como "Métodos Siameses"; a 9.8 traduz *conjoined functions* como "funções unidas". A wiki usa [[wiki/concepts/metodos-siameses]] como nome do conceito, com "funções unidas" como alias.
- **N.T. da 9.6.** A nota sobre *shallow* diz que o trecho "parece ter sido extraído" de *A Philosophy of Software Design*, como se o tradutor não soubesse a origem. Não muda o conteúdo; fica registrada como peculiaridade do texto.

## Entities & Concepts Touched

- [[wiki/entities/john-ousterhout]]
- [[wiki/entities/uncle-bob]]
- [[wiki/sources/filosofia-do-design-de-software-livro-completo]]
- [[wiki/sources/filosofia-do-design-de-software-cap-08-puxe-a-complexidade-para-baixo]]
- [[wiki/sources/uncle-bob-direito-de-nao-ler-codigo-agentes-ia]]
- [[wiki/concepts/juntar-ou-separar]] (nova)
- [[wiki/concepts/metodos-siameses]] (nova)
- [[wiki/concepts/modulo-profundo]]
- [[wiki/concepts/modulo-de-proposito-geral]]
- [[wiki/concepts/ocultamento-de-informacao]]
- [[wiki/concepts/decomposicao-temporal]]
- [[wiki/concepts/red-flags-de-design]]
- [[wiki/concepts/dry]]
- [[wiki/concepts/extract-method]]
- [[wiki/concepts/coesao]]
- [[wiki/concepts/single-responsibility-principle]]
- [[wiki/concepts/code-smells]]
- [[wiki/concepts/carga-cognitiva]]
- [[wiki/concepts/classite]]
- [[wiki/concepts/causas-de-complexidade-ousterhout]]

## Open Questions

- "Dezenas de linhas" é o ponto em que encurtar deixa de ajudar (9.8). Há dado sobre isso, ou é intuição do autor? O estudo com agentes citado acima é o único número da wiki, e mede outra coisa.
- O critério "usados juntos nos dois sentidos" separa o cache da *hash table*. Como aplicar a módulos internos com um único chamador, em que o uso é sempre bidirecional por acidente?
- A 9.6 manda pôr o `log` no ponto do erro. Com [[wiki/concepts/logging-estruturado]] (campos padronizados, contexto de requisição), a centralização volta a fazer sentido? A pergunta é se o *helper* deixa de ser raso quando passa a esconder formato e campos.

## Raw Quotes

> "Cada método deve fazer uma coisa e fazê-la por completo."

> "A profundidade é mais importante do que o tamanho"

> "Não sacrifique a profundidade em prol do tamanho."
