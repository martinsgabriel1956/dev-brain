---
type: source
title: "A Philosophy of Software Design — Livro Completo"
aliases: ["philosophy of software design completo", "ousterhout livro completo", "a philosophy of software design full book"]
date_created: 2026-07-29
date_updated: 2026-12-03
source_file: /home/nemomartins/Documentos/new/dev-study/raw/a-philosophy-of-software-design.md
source_url: ""
author: "John Ousterhout"
date_published: "2018 (1ª ed.), 2021 (2ª ed.)"
date_ingested: 2026-07-29
source_count: 0
tags: [complexidade, arquitetura, design, ousterhout, modularidade, information-hiding, tech-debt, comentarios, naming, red-flags, clean-code]
skill: tech-mentor-backend
status: stable
---

## TL;DR

Ingestão do livro inteiro (22 capítulos), lido diretamente do epub original (não mais só o capítulo 1, já coberto por [[wiki/sources/filosofia-do-design-de-software-introducao]]). A tese central se mantém do capítulo 1 até o fim: **complexidade** (dependências + obscuridade) é o único inimigo real do design de software, e o livro inteiro é uma coleção de heurísticas para reconhecê-la e combatê-la — módulos profundos, ocultamento de informação, generalidade moderada, eliminação de casos especiais, comentários como ferramenta de design, nomeação precisa, consistência, e a distinção entre programação tática e estratégica. O livro é deliberadamente uma peça de opinião ("this book is an opinion piece"), e o próprio autor marca discordâncias explícitas com *Clean Code* (Robert Martin) em três pontos: tamanho de métodos, motivo dos comentários, e getters/setters.

**Nota sobre direitos autorais:** por instrução do usuário, este ingest **não reproduz o texto do livro na íntegra** (a página de copyright do próprio epub diz "All rights reserved. No part of this book may be reproduced..."). Este documento é resumo e paráfrase com citações curtas pontuais, seguindo o mesmo padrão de [[wiki/sources/filosofia-do-design-de-software-introducao]].

## Key Claims

**Claim:** Programar taticamente (foco em "fazer funcionar" o mais rápido possível) parece racional no curto prazo mas é a causa raiz do acúmulo de complexidade; o antídoto é a programação estratégica — investir 10–20% do tempo total de desenvolvimento em design, o que se paga sozinho dentro de 6–18 meses.
**Evidence:** Cap. 3. Ousterhout introduz o "tactical tornado" — o programador que entrega rápido mas deixa rastro de destruição que outros precisam limpar — e usa Facebook ("Move fast and break things", depois trocado para "Move fast with solid infrastructure") como exemplo real de empresa que sofreu com cultura tática, contra Google e VMware como exemplos de cultura estratégica bem-sucedida. O termo "technical debt" é usado explicitamente aqui, com a ressalva de que, ao contrário de dívida financeira, dívida técnica raramente é paga por completo. O texto completo do capítulo está em [[wiki/sources/filosofia-do-design-de-software-cap-03-codigo-funcional-nao-e-suficiente]]; ele confirma que Ousterhout usa o termo, mas não o cunha.
**Confidence:** alta — capítulo inteiro dedicado ao tema, com dados qualitativos (opinião do autor, não medição controlada, o que ele mesmo admite).

**Claim:** O ocultamento de informação (information hiding, de Parnas 1972) é a técnica central para produzir módulos profundos: cada módulo deve encapsular uma decisão de design que não aparece em sua interface; o oposto — vazamento de informação (information leakage) — ocorre quando a mesma decisão de design se reflete em múltiplos módulos, criando uma dependência entre eles mesmo que nenhum dos dois exponha a informação publicamente ("back-door leakage").
**Evidence:** Cap. 5. Exemplo do servidor HTTP de um curso de design: dividir "ler a requisição" e "parsear a requisição" em duas classes obriga as duas a entenderem o formato HTTP (o Content-Length precisa ser parseado para saber onde a requisição termina), duplicando conhecimento — a correção foi fundir as duas classes. Introduz também **decomposição temporal** como causa comum de vazamento: estruturar módulos pela ordem de execução ("primeiro lemos, depois parseamos") em vez de pelo conhecimento necessário. O texto do capítulo ([[wiki/sources/filosofia-do-design-de-software-cap-05-ocultacao-de-informacao-e-vazamento]]) mostra que o livro só recomenda a fusão ("teria sido melhor"); não diz que a equipe a fez.
**Confidence:** alta — capítulo fundacional, com múltiplos sub-exemplos (parâmetros HTTP, valores default em respostas HTTP).

**Claim:** Módulos de propósito ligeiramente geral ("somewhat general-purpose") são mais profundos que módulos especializados — mesmo quando o único uso real é especializado, a versão geral tende a ter interface mais simples, menos código de implementação, e melhor ocultamento de informação.
**Evidence:** Cap. 6. Exemplo do editor de texto: uma classe de texto com métodos `backspace(cursor)` e `deleteSelection(selection)` (especializados, espelhando a UI) resultou em vazamento de informação entre UI e classe de texto; a versão generalizada, com apenas `insert(position, text)` e `delete(start, end)`, eliminou o vazamento e ainda serviu, sem alteração, para um caso de uso totalmente diferente (find-and-replace em arquivo). *Nuance do texto do cap. 6 ([[wiki/sources/filosofia-do-design-de-software-cap-06-modulos-de-proposito-geral-sao-mais-profundos]]): para busca e substituição falta um método `findNext`, que o editor provavelmente já teria; "sem alteração" é exagero do resumo.* Regra prática: empurrar especialização para cima (UI) ou para baixo (device drivers), nunca deixá-la contaminar o núcleo genérico.
**Confidence:** alta — o autor descreve explicitamente que mudou de opinião sobre esse ponto ao longo de várias edições do curso.

**Claim:** Camadas adjacentes com abstrações parecidas são um red flag — manifestam-se como métodos pass-through (que só repassam argumentos para outro método de assinatura quase idêntica), decorators superusados, ou variáveis pass-through (que atravessam vários métodos que não as usam, só para chegar a um método de baixo nível que precisa delas).
**Evidence:** Cap. 7. Exemplo de uma classe `TextDocument` com 13 de 15 métodos públicos sendo puro pass-through para `TextArea` — sinal de divisão de responsabilidade confusa entre as duas classes. Para variáveis pass-through (ex.: certificado de segurança atravessando `main → m1 → m2 → m3`), a solução preferida do autor é um **objeto de contexto** único por instância do sistema, guardado como campo de instância nos objetos principais — mesmo reconhecendo que contextos têm as desvantagens de variáveis globais (dependências não óbvias) se usados sem disciplina. *O texto do cap. 7 ([[wiki/sources/filosofia-do-design-de-software-cap-07-camada-diferente-abstracao-diferente]]) confere e acrescenta: a regra vale também entre interface e implementação (7.4), dispatcher e várias implementações da mesma interface são duplicação aceitável (7.2), há quatro alternativas ao decorator (7.3) e a defesa do contexto é manter suas variáveis imutáveis (7.5).*
**Confidence:** alta.

**Claim:** Quando uma complexidade é inevitável, é melhor "puxá-la para baixo" (para dentro do módulo, sofrendo o desenvolvedor do módulo) do que empurrá-la para cima (para o usuário do módulo, via exceção ou parâmetro de configuração) — a maioria dos módulos tem mais usuários que desenvolvedores.
**Evidence:** Cap. 8. Parâmetros de configuração são tratados como sintoma do problema oposto: uma desculpa fácil para não resolver algo internamente. Exemplo: em vez de expor um parâmetro de "intervalo de retry" de protocolo de rede, o protocolo pode medir o tempo de resposta de requisições bem-sucedidas e computar um valor razoável sozinho. *O texto do cap. 8 ([[wiki/sources/filosofia-do-design-de-software-cap-08-puxe-a-complexidade-para-baixo]]) confere e acrescenta: o argumento a favor dos parâmetros (o usuário conhece o domínio), a pergunta antes de exportar um, padrões razoáveis e os três critérios da 8.3 para não ir longe demais, com o `backspace` na classe de texto como vazamento de informação. Ver [[wiki/concepts/puxar-complexidade-para-baixo]].*
**Confidence:** alta.

**Claim:** A decisão de juntar ou separar dois pedaços de código deve ser guiada por complexidade total do sistema, não por regras mecânicas de tamanho ("todo método > 20 linhas deve ser quebrado"); Ousterhout discorda explicitamente de Robert Martin (*Clean Code*) nesse ponto.
**Evidence:** Cap. 9. Critérios dados: juntar se há informação compartilhada, se simplifica a interface, ou se elimina duplicação; separar se as partes são conceitualmente distintas e usadas independentemente. Cita a regra de Martin ("funções devem ser pequenas... a segunda regra é que devem ser menores ainda") e responde: "depth is more important than length: first make functions deep, then try to make them short enough to be easily read. Don't sacrifice depth for length." Introduz o red flag **Conjoined Methods** (métodos que só podem ser entendidos em conjunto). *O texto do cap. 9 ([[wiki/sources/filosofia-do-design-de-software-cap-09-melhor-juntos-ou-melhor-separados]]) confere, com duas correções: a regra das 20 linhas é critério de sala de aula (9.7), e o que o livro atribui a Martin é "até mesmo 10 linhas é algo longo demais" (9.8); e "separar se conceitualmente distintas e usadas independentemente" é paráfrase deste resumo, porque a regra explícita de separação é a 9.4 (geral × específico) e "usados juntos" aparece como indício de juntar, desde que nos dois sentidos. Acrescenta os custos de dividir, os quatro indícios, cursor e seleção, a classe de *logging* e a Figura 9.3. Ver [[wiki/concepts/juntar-ou-separar]] e [[wiki/concepts/metodos-siameses]].*
**Confidence:** alta — desacordo explícito e nomeado, não inferido.

**Claim:** "Definir erros para fora da existência" (define errors out of existence) — redesenhar a semântica de uma operação para que a condição de erro deixe de existir — é a técnica mais eficaz para reduzir a complexidade desproporcional causada por exceções.
**Evidence:** Cap. 10. Três exemplos concretos: (1) o comando `unset` do Tcl, que o próprio autor admite ter sido um erro de design ao lançar erro para variável inexistente, em vez de simplesmente garantir que a variável não existe mais; (2) deleção de arquivo aberto no Unix (adia a deleção até o último handle fechar) vs. Windows (recusa a deleção, obrigando o usuário a caçar e matar o processo); (3) `substring` do Java, que lança `IndexOutOfBoundsException` para índices fora do intervalo, em vez de simplesmente truncar como Python faz em list slices. Um estudo citado (Yuan et al., USENIX OSDI 2014) encontrou que mais de 90% das falhas catastróficas em sistemas distribuídos vieram de tratamento de erro incorreto — não do erro em si. *O texto do cap. 10 ([[wiki/sources/filosofia-do-design-de-software-cap-10-defina-os-erros-para-fora-da-existencia]]) confere os três exemplos e o estudo (92%, "tratamento incorreto de erros não fatais sinalizados explicitamente no software", conferido no artigo); acrescenta as exceções secundárias, o exemplo em Java dos *tweets* e a definição larga de exceção, que inclui valores de retorno especiais. Ver [[wiki/concepts/definir-erros-para-fora-da-existencia]].*
**Confidence:** alta — um dos capítulos mais citável do livro, com estudo empírico externo referenciado.

**Claim:** Além de definir erros para fora da existência, há três técnicas complementares para reduzir onde exceções precisam ser tratadas: **mascarar** (tratar no nível mais baixo possível, ex.: TCP reenviando pacotes perdidos sem expor isso ao chamador; NFS travando a aplicação em vez de propagar erro de servidor fora do ar), **agregar** (um único handler no topo captura várias exceções distintas, ex.: parâmetros ausentes de URL em um servidor HTTP; RAMCloud "promove" erros pequenos — objeto corrompido — para o mesmo mecanismo de recuperação de crash de servidor inteiro, reduzindo a quantidade de mecanismos de recuperação distintos), e **simplesmente travar a aplicação** quando não há nada sensato a fazer (memória esgotada, erro de I/O em disco).
**Evidence:** Cap. 10, seções 10.6–10.8, com exemplos de TCP, NFS, RAMCloud e `malloc`/`ckalloc` em C. *O texto do cap. 10 confere. Detalhes que o resumo não tinha: a promoção no RAMCloud "eleva consideravelmente o custo da recuperação" e só vale porque corrupção é rara; agregar é o oposto de mascarar quanto à propagação; a conclusão (10.10) só cita três técnicas e deixa travar de fora; e a 10.9 põe o limite (só esconder o que não importa fora do módulo). Ver [[wiki/concepts/mascaramento-de-excecoes]] e [[wiki/concepts/agregacao-de-excecoes]].*
**Confidence:** alta.

**Claim:** "Projetar duas vezes" (design it twice) — considerar ao menos duas alternativas radicalmente diferentes antes de escolher uma interface ou implementação — produz designs melhores mesmo quando a primeira ideia parece obviamente correta, e o hábito de nunca considerar uma segunda alternativa é uma armadilha comum de pessoas muito inteligentes.
**Evidence:** Cap. 11. Exemplo recorrente do livro (classe de texto de editor): comparar interface line-oriented, character-oriented e range-oriented explicitamente lado a lado leva a identificar os defeitos de cada uma e chegar à terceira, superior. O autor estima que o exercício raramente custa mais que 1–2 horas para uma classe pequena. *O texto do cap. 11 ([[wiki/sources/filosofia-do-design-de-software-cap-11-projete-duas-vezes]]) confere: "talvez você não precise de mais do que uma ou duas horas". Acrescenta os fatores de comparação (facilidade de uso para quem chama acima de simplicidade, generalidade e eficiência), o sinal de alerta que leva à API por intervalos, as implementações candidatas (lista de linhas, blocos fixos, *gap buffer*) e o efeito no aprendizado do designer. Ver [[wiki/concepts/projetar-duas-vezes]].*
**Confidence:** alta.

**Claim:** Comentários não são um "mal necessário" (discordância explícita de *Clean Code*) — são a única forma de capturar a parte informal de uma abstração (o que não pode ser expresso em código), e por isso são fundamentais, não um sintoma de fracasso de design.
**Evidence:** Cap. 12. Cita diretamente Robert Martin: "comments are, at best, a necessary evil... comments are always failures." Ousterhout responde que código não consegue expressar tudo (unidades, pré-condições, efeitos colaterais, motivo de uma decisão) e que a alternativa de Martin (extrair blocos em métodos com nomes longos tipo `isLeastRelevantMultipleOfNextLargerPrimeFactor`) produz nomes crípticos que fornecem menos informação que um comentário bem escrito, além de obrigar o leitor a "retipar" a documentação toda vez que o método é invocado. O texto do cap. 12 está em [[wiki/sources/filosofia-do-design-de-software-cap-12-por-que-escrever-comentarios]]; os exemplos que ele dá do que o código não expressa são descrição de alto nível, significado do resultado, justificativa de decisão e condições de chamada (unidades e efeitos colaterais devem vir do cap. 13).
**Confidence:** alta — segunda discordância nomeada e explícita com Robert Martin.

**Claim:** Comentários bons descrevem coisas que não são óbvias a partir do código — nem repetindo o código (mesmo nível de detalhe) nem ficando vagos; a interface de um método deve ser documentável de forma completa mas simples, e se isso for difícil, é sinal (red flag "Hard to Describe") de que o próprio design tem um problema.
**Evidence:** Cap. 13. Exemplo extenso da classe `IndexLookup` de um sistema de storage distribuído: a primeira versão do comentário de interface vazava detalhes de implementação (nomes de RPCs internos, parâmetros de configuração privados) — a versão corrigida foca só no que o usuário da classe precisa saber. Red flag nomeado: "Implementation Documentation Contaminates Interface". *O texto do cap. 13 ([[wiki/sources/filosofia-do-design-de-software-cap-13-comentarios-devem-descrever-o-que-nao-e-obvio]]) confere quanto ao `IndexLookup`, mas não tem o quadro *Hard to Describe*, que é do cap. 15 (como já diz [[wiki/concepts/red-flags-de-design]]); os quadros do cap. 13 são *Comment Repeats Code* (13.2) e *Implementation Documentation Contaminates Interface* (13.5). O cap. 13 também traz precisão × intuição, as quatro categorias de comentário e o `designNotes` (13.7), que este resumo punha no cap. 16.*
**Confidence:** alta.

**Claim:** A prática de "escrever os comentários primeiro" (antes do corpo do método) não é só sobre qualidade da documentação — é uma ferramenta de design: forçar-se a escrever o comentário de interface antes da implementação expõe cedo se a abstração é boa (comentário curto e completo) ou ruim (comentário longo, ou que precisa descrever implementação para ficar completo).
**Evidence:** Cap. 15. O autor descreve seu próprio processo: interface da classe → assinaturas e comentários dos métodos públicos mais importantes (corpo vazio) → variáveis de instância → só então os corpos dos métodos. Argumenta que adiar comentários para o fim do projeto quase garante que eles nunca sejam escritos ou sejam de baixa qualidade, porque o contexto de design já foi esquecido. *O texto do cap. 15 ([[wiki/sources/filosofia-do-design-de-software-cap-15-escreva-os-comentarios-primeiro]]) confere. Acrescenta a iteração sobre os comentários antes do código (15.2), o canário na mina de carvão e o quadro Difícil de Descrever (15.3), a ressalva de que o comentário só mede complexidade se for completo, e o custo de ~5% (15.5), número diferente dos ~10% da 12.2.*
**Confidence:** alta.

**Claim:** Nomes precisos e usados de forma consistente evitam bugs reais, não só melhoram legibilidade — Ousterhout discorda explicitamente do guia de estilo de nomenclatura do Go (que recomenda nomes curtos, até de uma letra).
**Evidence:** Cap. 14. Conta a história de um bug de 6 meses no sistema operacional distribuído Sprite: a variável `block` era usada tanto para bloco físico em disco quanto para bloco lógico dentro de um arquivo — os dois sentidos se confundiram em um ponto do código e um bloco de disco não relacionado foi zerado. O autor cita e rebate Andrew Gerrand (Go): "long names obscure what the code does" — para Ousterhout, legibilidade é julgada por quem lê, não por quem escreve, e nomes ambíguos (`ch`, `d`) tendem à confusão do mesmo tipo do bug do `block`. *O texto do cap. 14 ([[wiki/sources/filosofia-do-design-de-software-cap-14-escolhendo-nomes]]) confere. Acrescenta a imagem que o nome cria (14.2), os exemplos de precisão (`getCount`, `blinkStatus`, `result`, `selection`), os três requisitos de consistência (14.4), as palavras extras (14.5) e a concordância com Gerrand sobre distância entre declaração e uso. Os 6 meses são o tempo para achar o bug.*
**Confidence:** alta — terceira discordância explícita e nomeada (desta vez com a comunidade Go, não com Robert Martin).

**Claim:** Ao modificar código existente, "ficar estratégico" significa deixar o sistema com a estrutura que teria se tivesse sido projetado desde o início considerando aquela mudança — não fazer "a menor alteração possível que funcione".
**Evidence:** Cap. 16. Reforça a distinção tática/estratégica do Cap. 3 aplicada a manutenção contínua, e dá regras concretas para manter comentários atualizados: colocá-los perto do código que descrevem (não em arquivos de cabeçalho distantes), documentar no código, não na mensagem de commit, evitar duplicação (usar um arquivo central `designNotes` para decisões cross-module sem lugar óbvio, como o caso de "zombie servers" no RAMCloud), e revisar o diff antes de commitar para checar se a documentação ainda bate com o código.
**Confidence:** alta.

**Claim:** Consistência (mesmos nomes, mesmo estilo, mesmos padrões para situações similares) cria alavancagem cognitiva: uma vez aprendido um padrão, o leitor pode assumir com segurança que ele se repete em outro lugar — o oposto (inconsistência) faz suposições familiares se tornarem perigosas.
**Evidence:** Cap. 17. Regras práticas: documentar convenções em lugar visível, automatizar checagem (ex.: script pre-commit que rejeita commits com caractere de retorno de carro, resolvendo um problema real de terminadores de linha Unix/Windows em um projeto do autor), seguir "quando em Roma, faça como os romanos" ao entrar em código novo, e nunca mudar uma convenção estabelecida só porque "tenho uma ideia melhor" sem justificativa forte o bastante para atualizar todos os usos antigos.
**Confidence:** alta.

**Claim:** Herança de implementação (não herança de interface) é uma fonte relevante de complexidade porque cria dependências bidirecionais entre classe pai e subclasses (vazamento de informação via variáveis de instância compartilhadas); TDD é tática, não estratégica, porque foca em fazer o próximo teste passar, não em desenhar a abstração inteira de uma vez; design patterns e getters/setters são bons só quando usados com critério, não por hábito.
**Evidence:** Cap. 19 ("Software Trends"), que avalia OOP/herança, agile, unit tests, TDD, design patterns e getters/setters pela mesma régua de complexidade do resto do livro. Sobre TDD: "the units of development should be abstractions, not features... don't create the abstraction in pieces over time; design it all at once." Sobre getters/setters: são métodos rasos que expõem estado interno — a exposição em si é o problema de design, não a ausência do getter/setter.
**Confidence:** alta — capítulo de síntese que aplica os princípios anteriores a modismos de indústria.

**Claim:** Simplicidade e performance não são opostos — código mais simples costuma ser mais rápido (menos casos especiais, menos cruzamentos de camada), e quando performance realmente importa, a técnica é desenhar em torno do "caminho crítico" (a menor quantidade de código para o caso comum), isolando casos especiais fora dele.
**Evidence:** Cap. 20. Estudo de caso real: a classe `Buffer` do sistema RAMCloud foi redesenhada em torno do caminho crítico de alocação, reduzindo de 6 checagens de condição e 3 chamadas de método para 1 checagem (via a nova variável `availableAppendBytes`) e 1 método — resultado: 2x mais rápido (8.8ns → 4.75ns por operação) e 20% menos código (1886 → 1476 linhas). A régua geral: nunca otimizar por intuição, sempre medir antes e depois.
**Confidence:** alta — exemplo com números concretos de medição, não só argumento qualitativo.

**Claim:** Uma habilidade central de design é separar o que importa do que não importa e estruturar o sistema em torno do que importa — erros de design em ambas as direções (tratar coisas demais como importantes, ou não perceber que algo importante precisa ser exposto) causam problemas distintos.
**Evidence:** Cap. 21, capítulo de fechamento antes da conclusão. Reusa o exemplo da interface Java de I/O (Cap. 4): forçar todo desenvolvedor a saber sobre buffering (quase sempre desejado) é tratar algo sem importância como importante. Conecta explicitamente com escrita técnica e com "bom gosto" como capacidade central de um bom designer de software.
**Confidence:** alta.

## Segunda tradução do capítulo 1

O capítulo 1 e a seção 1.1 também existem como tradução do usuário, comparada com a de julho em [[wiki/sources/filosofia-do-design-de-software-cap-01-traducao-revisada]]. A comparação mostra que "define errors out of existence" já tem três versões em português na wiki.

## Entities & Concepts Touched

- [[wiki/sources/filosofia-do-design-de-software-cap-01-traducao-revisada]]
- [[wiki/entities/john-ousterhout]]
- [[wiki/concepts/modulo-profundo]]
- [[wiki/concepts/ocultamento-de-informacao]]
- [[wiki/concepts/tech-debt-como-ferramenta]]
- [[wiki/concepts/refatoracao]]
- [[wiki/concepts/naming]]
- [[wiki/concepts/red-flags-de-design]]
- [[wiki/concepts/definir-erros-para-fora-da-existencia]]
- [[wiki/concepts/projetar-duas-vezes]]
- [[wiki/concepts/comentarios-como-ferramenta-de-design]]
- [[wiki/concepts/decidir-o-que-importa]]
- [[wiki/concepts/arquitetura-de-software]]
- [[wiki/concepts/modelo-cascata-vs-desenvolvimento-incremental]]
- [[wiki/concepts/code-review]]
- [[wiki/concepts/complexidade-acidental]]

## Capítulos com página própria

- Cap. 1: [[wiki/sources/filosofia-do-design-de-software-introducao]] e [[wiki/sources/filosofia-do-design-de-software-cap-01-traducao-revisada]]
- Cap. 2: [[wiki/sources/filosofia-do-design-de-software-cap-02-natureza-da-complexidade]], com o texto completo da frase "dependencies and obscurity" citada abaixo
- Cap. 3: [[wiki/sources/filosofia-do-design-de-software-cap-03-codigo-funcional-nao-e-suficiente]], com tática vs. estratégica, tornado tático e o caso Facebook
- Cap. 4: [[wiki/sources/filosofia-do-design-de-software-cap-04-modulos-devem-ser-profundos]], com interface formal e informal, falsa abstração, Figura 4.1, Unix I/O, [[wiki/concepts/classite]] e o caso comum simples
- Cap. 5: [[wiki/sources/filosofia-do-design-de-software-cap-05-ocultacao-de-informacao-e-vazamento]], com vazamento pela porta dos fundos, [[wiki/concepts/decomposicao-temporal]], `getParams` e valores padrão
- Cap. 6: [[wiki/sources/filosofia-do-design-de-software-cap-06-modulos-de-proposito-geral-sao-mais-profundos]], com [[wiki/concepts/modulo-de-proposito-geral]], a classe de texto do editor, as três perguntas, a classe `History` e [[wiki/concepts/eliminar-casos-especiais]]
- Cap. 7: [[wiki/sources/filosofia-do-design-de-software-cap-07-camada-diferente-abstracao-diferente]], com [[wiki/concepts/camada-diferente-abstracao-diferente]], [[wiki/concepts/metodo-de-repasse]], decorators, interface vs. implementação e [[wiki/concepts/objeto-de-contexto]]
- Cap. 8: [[wiki/sources/filosofia-do-design-de-software-cap-08-puxe-a-complexidade-para-baixo]], com [[wiki/concepts/puxar-complexidade-para-baixo]], a classe de texto por caracteres, [[wiki/concepts/parametro-de-configuracao]] e os limites da 8.3
- Cap. 9: [[wiki/sources/filosofia-do-design-de-software-cap-09-melhor-juntos-ou-melhor-separados]], com [[wiki/concepts/juntar-ou-separar]], cursor e seleção, a classe de *logging*, a Figura 9.3, [[wiki/concepts/metodos-siameses]] e a resposta a *Clean Code*
- Cap. 10: [[wiki/sources/filosofia-do-design-de-software-cap-10-defina-os-erros-para-fora-da-existencia]], com [[wiki/concepts/definir-erros-para-fora-da-existencia]], [[wiki/concepts/mascaramento-de-excecoes]], [[wiki/concepts/agregacao-de-excecoes]], o `unset` do Tcl, Unix vs. Windows, `substring`, NFS, RAMCloud e `ckalloc`
- Cap. 11: [[wiki/sources/filosofia-do-design-de-software-cap-11-projete-duas-vezes]], com [[wiki/concepts/projetar-duas-vezes]], a classe de texto em três interfaces, implementações candidatas e o aparte sobre pessoas inteligentes
- Cap. 12: [[wiki/sources/filosofia-do-design-de-software-cap-12-por-que-escrever-comentarios]], com as quatro desculpas, comentários e abstração (`substring`), custo de ~10%, documentação contra carga cognitiva e incógnitas desconhecidas, e a resposta a *Clean Code*
- Cap. 13: [[wiki/sources/filosofia-do-design-de-software-cap-13-comentarios-devem-descrever-o-que-nao-e-obvio]], com precisão × intuição, as quatro categorias de comentário, o `IndexLookup`, comentários de implementação (o quê e por quê) e [[wiki/concepts/documentacao-intermodular]]
- Cap. 14: [[wiki/sources/filosofia-do-design-de-software-cap-14-escolhendo-nomes]], com o bug do `block`, precisão e consistência de nomes, palavras extras e o estilo Go

## Open Questions

- O capítulo introdutório já ingerido ([[wiki/sources/filosofia-do-design-de-software-introducao]]) marcava como lacuna em aberto o conceito de "define errors out of existence" e o restante do livro — ambos agora cobertos aqui; essa fonte substitui a lacuna daquela página (atualizada com backlink).
- O livro é explicitamente uma peça de opinião pessoal do autor ("this book is an opinion piece"), sem medição controlada para a maioria das afirmações centrais (ex.: os 10–20% de investimento em design, ou o prazo de 6–18 meses para o payback da programação estratégica) — vale marcar essas cifras como heurística de experiência pessoal, não resultado empírico, ao citá-las em outras páginas.
- O wiki tem hoje duas páginas de conceito paralelas e não fundidas para o mesmo conceito: [[wiki/concepts/complexidade-acidental]] (estável, 4 fontes) e uma página em inglês `accidental-complexity.md` (não tocada neste ingest) — possível achado de lint a resolver depois (fundir ou desambiguar).

## Raw Quotes

> "Complexity is caused by two things: dependencies and obscurity." (Cap. 2, retomado ao longo de todo o livro)

> "The most important thing is the long-term structure of the system... your primary goal must be to produce a great design, which also happens to work." (Cap. 3)

> "Comments are always failures. We must have them because we can't always figure out how to express ourselves without them, but their use is not a cause for celebration." — Robert Martin, citado no Cap. 12 e rebatido pelo autor.

> "Depth is more important than length: first make functions deep, then try to make them short enough to be easily read. Don't sacrifice depth for length." (Cap. 9, resposta direta a *Clean Code*)

> "Code that hasn't been executed doesn't work." (Cap. 10, sobre por que código de tratamento de exceção raramente funciona na primeira tentativa real)

## Nota: texto do cap. 16 (2026-12-02)

O resumo do cap. 16 confere com [[wiki/sources/filosofia-do-design-de-software-cap-16-modificando-codigo-existente]] quanto à régua estratégica e às regras de manutenção (perto do código, fora do `.h`, no código e não no commit, sem duplicação, diff antes do commit). Duas correções: o `designNotes` aparece na 16.4 só como remissão à 13.7, e os zumbis do RAMCloud não estão no cap. 16 (são da 13.7). O resumo omite a 16.6 (comentários de alto nível são mais fáceis de manter), as exceções de prazo da 16.1 e a referência a documentação externa da 16.4.

## Nota: texto do cap. 17 (2026-12-03)

O resumo do cap. 17 confere com [[wiki/sources/filosofia-do-design-de-software-cap-17-consistencia]]: alavancagem cognitiva, documentar as convenções, o script pre-commit contra *carriage return* (terminadores Unix × Windows), "Em Roma, faça como os romanos" e não mudar convenção por "ideia melhor". Faltam no resumo os cinco níveis da 17.1 (nomes, estilo, interfaces, padrões de projeto, invariantes), o code review como forma de impor convenções e a 17.3: consistência demais (mesmo nome ou mesmo padrão para coisas diferentes) também gera complexidade. Ver [[wiki/concepts/consistencia-no-design-de-software]].

## Nota: texto do cap. 18 (2026-12-03)

Este resumo não tem claim do cap. 18; salta do 17 para o 19. O único rastro dele na wiki era a linha *Nonobvious Code* do apêndice, em [[wiki/concepts/red-flags-de-design]]. O texto está em [[wiki/sources/filosofia-do-design-de-software-cap-18-codigo-deve-ser-obvio]]: código óbvio como remédio para a obscuridade, o review como régua, nomes, consistência, espaço em branco e comentários (18.1); orientação a eventos, contêineres genéricos (`Pair`), tipo declarado ≠ tipo alocado e o `RaftClient` que viola expectativas (18.2); e as três maneiras de dar informação ao leitor (18.3). A classe `Buffer` do exemplo de espaço em branco (`allocAux`) é a mesma do estudo de caso de desempenho do cap. 20. Ver [[wiki/concepts/codigo-obvio]].

## Nota: texto do cap. 19 (2026-12-03)

O claim do cap. 19 deste resumo confere com [[wiki/sources/filosofia-do-design-de-software-cap-19-tendencias-de-software]]. O texto acrescenta o que o resumo não tinha: a herança de interface como alavanca e medida de profundidade, as classes auxiliares e a separação de estado como remédios para a herança de implementação (19.1), o caso do compilador de byte-code do Tcl (19.3) e a exceção do teste antes na correção de bug (19.4). "Bidirecionais" é palavra do resumo, não da 19.1. Ver [[wiki/concepts/incrementos-como-abstracoes]] e [[wiki/concepts/getters-e-setters]].

## Nota: texto do cap. 20 (2026-12-03)

O claim do cap. 20 deste resumo confere com [[wiki/sources/filosofia-do-design-de-software-cap-20-projetando-para-desempenho]]: 6 condições e 3 métodos no caminho original, 1 teste com `availableAppendBytes`, 8,8 → 4,75 ns e 1.886 → 1.476 linhas. O texto acrescenta o que o resumo não tinha: a lista de operações caras e os microbenchmarks do RAMCloud (20.1), o *kernel bypass* como complexidade aceita com evidência, a regra de reverter mudanças sem ganho mensurável a menos que simplifiquem (20.2), o `totalLength` mantido de propósito e o segundo número (24 → 12 ns para criar, anexar e destruir um `Buffer`). Ver [[wiki/concepts/projetar-em-torno-do-caminho-critico]], [[wiki/concepts/operacoes-caras]], [[wiki/concepts/microbenchmark]] e [[wiki/entities/ramcloud]].

## Nota: texto do cap. 21 (2026-12-03)

O claim do cap. 21 deste resumo confere com [[wiki/sources/filosofia-do-design-de-software-cap-21-decida-o-que-importa]]: a E/S do Java como exemplo de tratar demais como importante, a escrita técnica e o bom gosto. "Capítulo de fechamento antes da conclusão" está certo. O texto acrescenta o que o resumo não tinha: a hipótese como método quando não está claro o que importa (21.1), a seção inteira de minimizar o que importa (21.2: poucos parâmetros, padrões, ocultar, tratar a exceção embaixo, calcular a configuração), a recíproca da ênfase (21.3) e o segundo erro, não reconhecer o que importa (21.4). Ver [[wiki/concepts/decidir-o-que-importa]] e [[wiki/concepts/alavancagem-no-design]].

## Nota: texto do cap. 22 (2026-12-03)

Este resumo não tinha claim da conclusão. [[wiki/sources/filosofia-do-design-de-software-cap-22-conclusao]] recapitula o livro (complexidade, dependências e obscuridade, sinais de alerta, classes profundas e genéricas, eliminar erros, interface × implementação, mentalidade de investimento), admite o custo inicial e defende o design pelo prazer e pelo retorno. Com ele, as traduções do usuário cobrem o livro inteiro, da introdução ao cap. 22.
