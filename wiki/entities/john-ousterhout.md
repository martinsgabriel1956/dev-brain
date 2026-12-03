---
type: entity
title: "John Ousterhout"
aliases: ["ousterhout", "philosophy of software design"]
date_created: 2026-07-09
date_updated: 2026-12-03
source_count: 27
tags: [autor, complexidade, arquitetura, deep-modules, professor]
skill: tech-mentor-backend
status: draft
---

## Quem É

Professor de ciência da computação em Stanford, criador da linguagem Tcl, e autor de *A Philosophy of Software Design* (2018) — livro que define complexidade de software e propõe módulos profundos como estratégia central de design.

## Contribuições relevantes para o wiki

**Definição de complexidade:** "qualquer coisa relacionada à estrutura de um sistema de software que dificulta entender e modificar o sistema". Uma base de código ruim, por essa definição, é simplesmente uma base de código difícil de mudar sem causar bugs.

**Módulos profundos (deep modules) vs. módulos rasos (shallow modules):** módulos profundos escondem muita funcionalidade atrás de uma interface simples — a complexidade fica encapsulada, o consumidor não precisa (mas pode) olhar por dentro. Módulos rasos expõem pouca funcionalidade atrás de uma interface relativamente complexa — multiplicam o número de peças que quem lê o código precisa rastrear. Ver [[wiki/concepts/modulo-profundo]].

## Relevância na era da IA

Citado em [[wiki/sources/fundamentos-de-software-importam-mais-que-nunca-na-era-da-ia]] como base teórica para dois problemas de agentes de IA: (1) LLMs tendem a produzir código com módulos rasos por padrão, o que dificulta a própria IA explorar e entender a base de código depois; (2) módulos profundos permitem tratar a implementação como "caixa cinza" — o humano projeta e revisa a interface, delega a implementação à IA, sem precisar acompanhar cada linha.

## Do capítulo introdutório (fonte primária)

[[wiki/sources/filosofia-do-design-de-software-introducao]] é a primeira citação de primeira mão do próprio livro no wiki (as anteriores vinham de uma palestra de Matt Pocock citando o autor). Nela, Ousterhout enquadra as duas estratégias gerais contra complexidade — eliminar (código mais simples e óbvio) e encapsular ([[wiki/concepts/modulo-profundo|design modular]]) — e argumenta que design de software é processo contínuo, nunca uma fase única: ver [[wiki/concepts/modelo-cascata-vs-desenvolvimento-incremental]]. Também introduz o método de trabalho do livro inteiro: reconhecer [[wiki/concepts/red-flags-de-design]] via [[wiki/concepts/code-review]], já que é mais fácil ver problemas de design no código de outra pessoa do que no próprio.

## Livro completo (2026-07-29)

[[wiki/sources/filosofia-do-design-de-software-livro-completo]] cobre os 22 capítulos do livro. Além dos temas já registrados acima, o autor discorda explicitamente de Robert Martin (*Clean Code*) em três pontos nomeados — tamanho de método vs. profundidade ([[wiki/concepts/red-flags-de-design]]), motivo dos comentários existirem ([[wiki/concepts/comentarios-como-ferramenta-de-design]]) — e do guia de estilo de nomenclatura do Go ([[wiki/concepts/naming]]). Também formula, com vocabulário próprio, a distinção entre [[wiki/concepts/tech-debt-como-ferramenta|programação tática e estratégica]] (Cap. 3) e o conceito de [[wiki/concepts/ocultamento-de-informacao|ocultamento de informação]] de David Parnas (Cap. 5), central para módulos profundos.

## Debate Histórico com Uncle Bob, e o Primeiro Dado Empírico

[[wiki/sources/uncle-bob-direito-de-nao-ler-codigo-agentes-ia]] recupera o debate público — travado por anos, sem acordo — entre Ousterhout e [[wiki/entities/uncle-bob]] sobre função pequena (*Clean Code*) vs. módulo profundo. A fonte argumenta que, com agentes de IA como novo "leitor" mensurável, esse debate ganha pela primeira vez um jeito de ser medido empiricamente. Num estudo controlado citado (sem nome/link, tratar como direcional): quebrar métodos e classes densos em helpers menores, isoladamente, deu **empate** — a explicação apontada foi que extração de código redistribui complexidade em vez de eliminá-la, reforçando o argumento central de Ousterhout de que módulo profundo, não tamanho de função, é o que importa. Ver [[wiki/concepts/modulo-profundo]] e [[wiki/concepts/codigo-grepavel]] para a exceção onde a quebra em funções menores ajudou (por buscabilidade, não por profundidade).

## Discutido em Bate-Papo entre Praticantes (Não é Fonte Primária do Livro)

[[wiki/sources/filosofia-design-software-podcast-eduardo-matos-otavio-santana-mauricio-linhares]] é a primeira fonte no wiki que discute o livro *de segunda mão* — dois engenheiros experientes ([[wiki/entities/otavio-santana]] e [[wiki/entities/mauricio-linhares]]) comentando os conceitos a partir de experiência própria, não citando o texto diretamente. Traz vocabulário do Cap. 2 (change amplification, cognitive load, unknown unknowns) ainda não nomeado nas duas ingestões anteriores do livro — ver [[wiki/concepts/sintomas-de-complexidade-ousterhout]] — e exemplos adicionais de má/boa API (Java I/O, cliente HTTP do Go, `file_get_contents` do PHP) complementares aos já registrados em [[wiki/concepts/modulo-profundo]].

## Catálogo aberto por convite do autor

Na seção 1.1 (na versão completa em [[wiki/sources/filosofia-do-design-de-software-cap-01-traducao-revisada]]), Ousterhout pede ao leitor que lhe envie bons exemplos de código e os sinais de alerta que descobrir ("eu adoraria ouvir sobre eles"). Ele trata o próprio catálogo de [[wiki/concepts/red-flags-de-design]] como incompleto e aberto a contribuições, de acordo com o tom de "peça de opinião" que ele mesmo dá ao livro.

## Capítulo 2 em primeira mão (2026-11-25)

[[wiki/sources/filosofia-do-design-de-software-cap-02-natureza-da-complexidade]] traz o texto do cap. 2, que até então a wiki só conhecia pelo podcast e por uma citação do livro completo. Ali Ousterhout define complexidade como algo relativo à tarefa ("o que um desenvolvedor vivencia em um determinado momento"), pesa cada parte pelo tempo gasto nela ($C = \sum_p c_p t_p$), nomeia os três [[wiki/concepts/sintomas-de-complexidade-ousterhout|sintomas]] e as duas [[wiki/concepts/causas-de-complexidade-ousterhout|causas]], e defende "tolerância zero" porque a [[wiki/concepts/complexidade-incremental|complexidade é incremental]]. O texto também corrige a leitura do podcast: amplificação de mudanças não exige dependência oculta.

## Capítulo 3 em primeira mão (2026-11-25)

[[wiki/sources/filosofia-do-design-de-software-cap-03-codigo-funcional-nao-e-suficiente]] traz o texto do cap. 3: [[wiki/concepts/programacao-tatica-vs-estrategica]], o [[wiki/concepts/tornado-tatico]], a régua de 10 a 20% e o payback de 6 a 18 meses, que ele marca como opinião sem dados. Corrige um registro antigo da wiki: ele não cunha "dívida técnica", só usa o termo.

## Capítulo 4 em primeira mão (2026-11-25)

[[wiki/sources/filosofia-do-design-de-software-cap-04-modulos-devem-ser-profundos]] traz o texto do cap. 4. Ousterhout define módulo como qualquer unidade com interface e implementação, inclusive um método, e divide a interface em parte formal e informal ([[wiki/concepts/interface-formal-e-informal]]). Chama de falsa abstração a que omite um detalhe importante ([[wiki/concepts/abstracao]]), mede [[wiki/concepts/modulo-profundo|profundidade]] como custo (interface) contra benefício (funcionalidade) e cunha "classitis" para o excesso de classes pequenas ([[wiki/concepts/classite]]). Os exemplos são a E/S do Unix e o coletor de lixo (profundos), a lista encadeada e um método de uma linha (rasos) e o I/O do Java (classite).

## Capítulo 5 em primeira mão (2026-11-25)

[[wiki/sources/filosofia-do-design-de-software-cap-05-ocultacao-de-informacao-e-vazamento]] traz o texto do cap. 5: [[wiki/concepts/ocultamento-de-informacao]] a partir do artigo de [[wiki/entities/david-parnas]] (1972), vazamento pela interface e pela porta dos fundos, [[wiki/concepts/decomposicao-temporal]] e os exemplos do servidor HTTP dos alunos. Corrige dois registros da wiki: decomposição temporal é "uma causa comum" de vazamento, não "a mais comum", e o livro recomenda fundir as classes de leitura e análise, sem dizer que a equipe fundiu.

## Capítulo 6 em primeira mão (2026-11-26)

[[wiki/sources/filosofia-do-design-de-software-cap-06-modulos-de-proposito-geral-sao-mais-profundos]] traz o texto do cap. 6. Ousterhout conta que começou preferindo o uso específico e mudou de ideia revisando projetos de alunos; hoje acha que a superespecialização "talvez seja a maior causa isolada de complexidade". Propõe módulos um tanto de uso geral ([[wiki/concepts/modulo-de-proposito-geral]]), com a classe de texto do editor e a classe `History` de desfazer como exemplos, e [[wiki/concepts/eliminar-casos-especiais]] com a seleção vazia. Corrige um registro da wiki: a classe geral precisa de `findNext` para busca e substituição, não serve "sem alteração".

## Capítulo 7 em primeira mão (2026-11-27)

[[wiki/sources/filosofia-do-design-de-software-cap-07-camada-diferente-abstracao-diferente]] traz o texto do cap. 7: [[wiki/concepts/camada-diferente-abstracao-diferente]], [[wiki/concepts/metodo-de-repasse]] (`TextDocument` com 13 de 15 métodos de repasse), decorators rasos, interface por caracteres sobre armazenamento por linhas e [[wiki/concepts/objeto-de-contexto]] contra variáveis de passagem. Confere com o resumo do livro completo. O autor admite o limite da própria solução: "Infelizmente, não encontrei uma solução melhor do que contextos."

## Capítulo 8 em primeira mão (2026-11-27)

[[wiki/sources/filosofia-do-design-de-software-cap-08-puxe-a-complexidade-para-baixo]] traz o texto do cap. 8: [[wiki/concepts/puxar-complexidade-para-baixo]] (interface simples acima de implementação simples), a classe de texto por caracteres, [[wiki/concepts/parametro-de-configuracao]] como desculpa fácil, o intervalo de retentativa medido e os três critérios da 8.3, com o `backspace` como vazamento. Confere com o resumo do livro completo.

## Capítulo 9 em primeira mão (2026-12-01)

[[wiki/sources/filosofia-do-design-de-software-cap-09-melhor-juntos-ou-melhor-separados]] traz o texto do cap. 9: [[wiki/concepts/juntar-ou-separar]] (custos de dividir, quatro indícios, quatro regras), cursor e seleção separados com `Position`, a classe de *logging* dissolvida, a Figura 9.3 sobre como dividir métodos e [[wiki/concepts/metodos-siameses]]. A 9.8 é a resposta direta a *Clean Code*. Corrige um detalhe do resumo do livro completo: a regra das 20 linhas é de sala de aula, não atribuída a Martin.

## Cap. 10: o erro do `unset` (2026-12-01)

[[wiki/sources/filosofia-do-design-de-software-cap-10-defina-os-erros-para-fora-da-existencia]] traz o autor criticando o próprio design: no Tcl, `unset` lançava erro para variável inexistente, e ele chama isso de "um dos maiores erros que cometi no design do Tcl" (10.2). O capítulo também usa o RAMCloud, sistema de armazenamento do seu grupo, como exemplo de [[wiki/concepts/agregacao-de-excecoes]]: objetos corrompidos são promovidos a *crash* de servidor para reaproveitar um único mecanismo de recuperação. As quatro técnicas do capítulo: [[wiki/concepts/definir-erros-para-fora-da-existencia]], [[wiki/concepts/mascaramento-de-excecoes]], agregação e abortar ([[wiki/concepts/let-it-crash]]).

## Cap. 12: comentários não são falhas (2026-12-01)

[[wiki/sources/filosofia-do-design-de-software-cap-12-por-que-escrever-comentarios]] abre o bloco de documentação (caps. 12 a 16). Ousterhout rebate as quatro desculpas para não comentar, diz que sem comentários não há abstração, estima o custo em ~10% do tempo e responde a *Clean Code*: "Comentários bem escritos não são falhas". Ver [[wiki/concepts/comentarios-como-ferramenta-de-design]].

## Cap. 13: comentários descrevem o que não é óbvio (2026-12-02)

[[wiki/sources/filosofia-do-design-de-software-cap-13-comentarios-devem-descrever-o-que-nao-e-obvio]] traz o "como" depois do "por quê" do cap. 12: comentários num nível de detalhe diferente do código (precisão ou intuição), interface separada de implementação (`IndexLookup`, `isReady`, `Buffer::copy`) e decisões entre módulos documentadas no `enum Status` ou num arquivo `designNotes` do RAMCloud ([[wiki/concepts/documentacao-intermodular]]).

## Cap. 14: escolhendo nomes (2026-12-02)

[[wiki/sources/filosofia-do-design-de-software-cap-14-escolhendo-nomes]] conta o bug mais difícil que ele já corrigiu (o `block` do Sprite, seis meses), dá as duas propriedades de bom nome (precisão e consistência) e discorda do estilo Go de Andrew Gerrand, concordando com uma regra dele: nome mais longo quanto mais longe a declaração do uso. Ver [[wiki/concepts/naming]].

## Cap. 15: escreva os comentários primeiro (2026-12-02)

[[wiki/sources/filosofia-do-design-de-software-cap-15-escreva-os-comentarios-primeiro]] descreve o processo do autor (comentário da classe, comentários de interface e assinaturas com corpo vazio, iterações, variáveis de instância, só então os corpos) e os três benefícios: comentários melhores, design melhor (o comentário como "canário na mina de carvão da complexidade", quadro **Difícil de Descrever**) e prazer em comentar. Estima o custo de comentar em ~5% do tempo e pede ao leitor que teste e conte se a experiência coincide com a dele. Ver [[wiki/concepts/comentarios-como-ferramenta-de-design]].

## Cap. 16: modificando código existente (2026-12-02)

[[wiki/sources/filosofia-do-design-de-software-cap-16-modificando-codigo-existente]]: o design maduro vem das mudanças, não da concepção inicial; ao modificar, manter-se estratégico ("se você não está melhorando o design, provavelmente o está piorando"), com exceções de prazo admitidas. Cinco regras para manter comentários: perto do código, no código e não no log de commits, sem duplicação, diff revisado antes do commit, alto nível. Retoma o `designNotes` da 13.7, sem os zumbis.

## Cap. 17: consistência (2026-12-03)

[[wiki/sources/filosofia-do-design-de-software-cap-17-consistencia]]: consistência como alavancagem cognitiva e menos erros; cinco níveis (nomes, estilo, interfaces, padrões, invariantes); documentar, impor (o script pre-commit contra *carriage returns* num projeto seu), "Em Roma, faça como os romanos" e não mudar convenções por "ideia melhor"; o limite de forçar coisas diferentes na mesma abordagem ([[wiki/concepts/consistencia-no-design-de-software]]).

## Cap. 18: o código deve ser óbvio (2026-12-03)

[[wiki/sources/filosofia-do-design-de-software-cap-18-codigo-deve-ser-obvio]]: obscuridade se resolve com código óbvio, lido rápido e com a primeira suposição certa; quem decide é o revisor. Ajudam nomes, consistência, espaço em branco e comentários; atrapalham orientação a eventos, `Pair`, `List` declarado sobre `ArrayList` e o `main` do `RaftClient`, que retorna com threads ainda rodando. Fecha com três maneiras de dar informação ao leitor ([[wiki/concepts/codigo-obvio]]). `[external]` O `RaftClient` vem do Raft, algoritmo de consenso que ele criou com Diego Ongaro ([In Search of an Understandable Consensus Algorithm, USENIX ATC 2014](https://raft.github.io/raft.pdf)).

## Cap. 19: tendências de software (2026-12-03)

[[wiki/sources/filosofia-do-design-de-software-cap-19-tendencias-de-software]]: seis tendências pela régua da complexidade. Herança de interface é alavanca, herança de implementação acopla pai e filhas ([[wiki/concepts/heranca-vs-composicao]]); ágil e TDD tendem ao tático, porque o incremento deveria ser uma abstração ([[wiki/concepts/incrementos-como-abstracoes]]); testes unitários valem pela refatoração que permitem; padrões de projeto só quando cabem; getters e setters são métodos rasos ([[wiki/concepts/getters-e-setters]]). Relato próprio: a suíte de testes unitários do Tcl deixou passar um único bug no compilador de byte-code depois do alpha. `[external]` O compilador saiu no Tcl 8.0 (1997), de memória.

## Cap. 20: projetando para desempenho (2026-12-03)

[[wiki/sources/filosofia-do-design-de-software-cap-20-projetando-para-desempenho]]: design limpo e desempenho são compatíveis. O autor recusa otimizar tudo e ignorar desempenho ([[wiki/concepts/operacoes-caras]], [[wiki/concepts/microbenchmark]]), pede medição antes e depois e, sem correção fundamental, [[wiki/concepts/projetar-em-torno-do-caminho-critico|projeta em torno do caminho crítico]]. Os exemplos são do [[wiki/entities/ramcloud]]: o *kernel bypass* e a classe `Buffer`, 2× mais rápida e 20% menor depois do reprojeto.

## Cap. 21: decida o que importa (2026-12-03)

[[wiki/sources/filosofia-do-design-de-software-cap-21-decida-o-que-importa]]: o autor relê o livro como a arte de separar o que importa do que não importa ([[wiki/concepts/decidir-o-que-importa]]). Achar o que importa por [[wiki/concepts/alavancagem-no-design|pontos de alavancagem]], várias opções ou uma hipótese testada; fazer o mínimo de coisas importar; enfatizar por destaque, repetição e centralidade; evitar os dois erros (tratar demais como importante, não reconhecer o que importa). Fecha definindo bom gosto como esse discernimento ([[wiki/concepts/taste-dev]]).

## Cap. 22: conclusão (2026-12-03)

[[wiki/sources/filosofia-do-design-de-software-cap-22-conclusao]]: o autor resume o livro numa palavra, complexidade, e recapitula as quatro camadas: causas ([[wiki/concepts/causas-de-complexidade-ousterhout]]), sinais de alerta ([[wiki/concepts/red-flags-de-design]]), ideias gerais (classes profundas e genéricas, eliminar erros, separar documentação de interface e de implementação) e a mentalidade de investimento ([[wiki/concepts/programacao-tatica-vs-estrategica]]). Admite o custo inicial e vende o design pelo prazer: "um design limpo, simples e óbvio é algo belo". Com habilidade, bom design "não leva muito mais tempo" que o *quick-and-dirty*. Fecha a série de traduções do usuário (caps. 1 a 22).

## Key Sources

- [[wiki/sources/fundamentos-de-software-importam-mais-que-nunca-na-era-da-ia]]
- [[wiki/sources/filosofia-do-design-de-software-introducao]]
- [[wiki/sources/filosofia-do-design-de-software-livro-completo]]
- [[wiki/sources/uncle-bob-direito-de-nao-ler-codigo-agentes-ia]] — debate histórico com Uncle Bob e primeiro estudo controlado medindo função pequena vs. módulo profundo
- [[wiki/sources/filosofia-design-software-podcast-eduardo-matos-otavio-santana-mauricio-linhares]] — discussão de segunda mão do livro por dois praticantes, com vocabulário do Cap. 2 e exemplos adicionais de API
- [[wiki/sources/filosofia-do-design-de-software-cap-01-traducao-revisada]] — segunda tradução do cap. 1 e da 1.1, com os apartes do autor em primeira pessoa
- [[wiki/sources/filosofia-do-design-de-software-cap-02-natureza-da-complexidade]] — texto do cap. 2: definição, fórmula, sintomas, causas e complexidade incremental
- [[wiki/sources/filosofia-do-design-de-software-cap-03-codigo-funcional-nao-e-suficiente]]: texto do cap. 3, tática vs. estratégica, tornado tático, 10–20%, Facebook vs. Google/VMware
- [[wiki/sources/filosofia-do-design-de-software-cap-04-modulos-devem-ser-profundos]]: texto do cap. 4, interface formal e informal, falsa abstração, profundidade como custo-benefício, classite
- [[wiki/sources/filosofia-do-design-de-software-cap-05-ocultacao-de-informacao-e-vazamento]]: texto do cap. 5, ocultamento e vazamento, decomposição temporal, exemplos HTTP, valores padrão
- [[wiki/sources/filosofia-do-design-de-software-cap-06-modulos-de-proposito-geral-sao-mais-profundos]]: texto do cap. 6, um tanto de uso geral, editor, `History`, casos especiais
- [[wiki/sources/filosofia-do-design-de-software-cap-07-camada-diferente-abstracao-diferente]] — texto do cap. 7, camadas com abstrações diferentes, repasse, decorators, contexto
- [[wiki/sources/filosofia-do-design-de-software-cap-08-puxe-a-complexidade-para-baixo]] — texto do cap. 8, puxar a complexidade para baixo, parâmetros de configuração, limites
- [[wiki/sources/filosofia-do-design-de-software-cap-09-melhor-juntos-ou-melhor-separados]] — texto do cap. 9, juntar ou separar, métodos siameses, resposta a *Clean Code*
- [[wiki/sources/filosofia-do-design-de-software-cap-10-defina-os-erros-para-fora-da-existencia]] — texto do cap. 10, quatro técnicas contra exceções, o `unset` do Tcl e o RAMCloud
- [[wiki/sources/filosofia-do-design-de-software-cap-11-projete-duas-vezes]] — texto do cap. 11, projetar duas vezes, a classe de texto em três interfaces e o aparte sobre pessoas inteligentes
- [[wiki/sources/filosofia-do-design-de-software-cap-12-por-que-escrever-comentarios]] — texto do cap. 12, as quatro desculpas e a resposta a *Clean Code*
- [[wiki/sources/filosofia-do-design-de-software-cap-13-comentarios-devem-descrever-o-que-nao-e-obvio]] — texto do cap. 13, como escrever comentários e o `designNotes` do RAMCloud
- [[wiki/sources/filosofia-do-design-de-software-cap-14-escolhendo-nomes]] — texto do cap. 14, o bug do `block` no Sprite, precisão e consistência de nomes, resposta ao estilo Go
- [[wiki/sources/filosofia-do-design-de-software-cap-15-escreva-os-comentarios-primeiro]] — texto do cap. 15, comentários primeiro como ferramenta de design, quadro Difícil de Descrever, custo de ~5%
- [[wiki/sources/filosofia-do-design-de-software-cap-16-modificando-codigo-existente]] — cap. 16: modificar código de forma estratégica e manter comentários atualizados
- [[wiki/sources/filosofia-do-design-de-software-cap-17-consistencia]] — cap. 17: consistência, convenções, script pre-commit, "Em Roma"
- [[wiki/sources/filosofia-do-design-de-software-cap-18-codigo-deve-ser-obvio]] — cap. 18: código óbvio, espaço em branco, eventos, `Pair`, `RaftClient`, três maneiras de dar informação
- [[wiki/sources/filosofia-do-design-de-software-cap-19-tendencias-de-software]] — cap. 19: herança, ágil, testes unitários, TDD, padrões de projeto, getters e setters
- [[wiki/sources/filosofia-do-design-de-software-cap-20-projetando-para-desempenho]] — cap. 20: operações caras, medir antes e depois, caminho crítico, `Buffer` do RAMCloud
- [[wiki/sources/filosofia-do-design-de-software-cap-21-decida-o-que-importa]] — cap. 21: alavancagem, hipótese, minimizar o que importa, destaque/repetição/centralidade, os dois erros, bom gosto
- [[wiki/sources/filosofia-do-design-de-software-cap-22-conclusao]] — cap. 22: conclusão; complexidade como tema único, recapitulação, custo inicial, design como prazer e investimento
