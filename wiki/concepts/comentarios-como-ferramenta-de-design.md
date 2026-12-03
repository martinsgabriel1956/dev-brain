---
type: concept
title: "Comentários Como Ferramenta de Design"
aliases: ["write the comments first", "escrever comentários primeiro", "comments as design tool", "interface comment", "implementation comment"]
date_created: 2026-07-29
date_updated: 2026-12-03
source_count: 11
tags: [comentarios, documentacao, design, ousterhout, clean-code, abstracao]
skill: tech-mentor-backend
status: draft
---

# Comentários Como Ferramenta de Design

## TL;DR

Para [[wiki/entities/john-ousterhout]] (*A Philosophy of Software Design*, Caps. 12, 13 e 15), comentários não são um "mal necessário" — são a única forma de capturar a parte **informal** de uma abstração (o que não pode ser expresso em código: unidades, pré-condições, efeitos colaterais, motivo de uma decisão). Escrever o comentário de interface **antes** do corpo do método, não depois, transforma a documentação em ferramenta de design: se o comentário fica longo e precisa descrever implementação para ficar completo, isso expõe cedo que a abstração tem um problema.

## Discordância explícita com Clean Code

Robert Martin, em *Clean Code*: *"comments are, at best, a necessary evil... comments are always failures."* A alternativa proposta por Martin é extrair blocos de código em métodos com nomes longos e descritivos (ex.: `isLeastRelevantMultipleOfNextLargerPrimeFactor`) no lugar de um comentário.

Ousterhout rebate: código não consegue expressar tudo que importa (por que uma decisão foi tomada, que unidade uma variável usa, se um argumento nulo é permitido), então a ausência de comentários não é sinal de bom design — é ausência de informação. Além disso, nomes de método muito longos ainda são "crípticos" e fornecem menos informação que um comentário bem escrito; e cada vez que o método é invocado, o leitor precisa "retipar" mentalmente a documentação, porque ela não existe em lugar nenhum fora do nome.

## Quatro desculpas para não escrever comentários (Cap. 12) — e por que não seguram

1. **"Código bom se autodocumenta"** — falso para a parte informal da interface (nem tudo que importa é dedutível lendo o corpo do método).
2. **"Não tenho tempo"** — digitar código provavelmente não passa de ~10% do tempo de desenvolvimento; supondo que comentar leve o mesmo tempo, os comentários acrescentam no máximo ~10% (conta da 12.2, corrigida em 2026-12-01; os ~5% que a wiki tinha são da conta da 15.5, com outra premissa: ver "Cap. 15 em primeira mão").
3. **"Comentários ficam desatualizados"** — grandes mudanças na documentação só acompanham grandes mudanças no código, que custam mais; a revisão de código pega os obsoletos (ver seção de manutenção abaixo).
4. **"Todo comentário que já vi é ruim"** — a única desculpa com algum mérito real, segundo o autor; solução é aprender a escrever bem, não desistir.

## Duas categorias que não devem se misturar

- **Comentário de interface** — descreve o que quem usa o módulo/método precisa saber: comportamento, argumentos, retorno, efeitos colaterais, exceções, pré-condições. Não deve conter detalhes de implementação.
- **Comentário de implementação** — descreve como o código funciona por dentro, para quem for mexer ali. Se um comentário de interface precisa descrever implementação para ficar completo, isso é o red flag **Implementation Documentation Contaminates Interface** — sinal de que o módulo é raso (ver [[wiki/concepts/modulo-profundo]]).

Regra de ouro para não repetir o código: depois de escrever um comentário, pergunte "alguém que nunca viu esse código conseguiria escrever esse comentário só olhando para o código ao lado?" Se sim, o comentário não ajuda em nada.

## Escrever os comentários primeiro (Cap. 15)

Processo descrito pelo autor: comentário de interface da classe → assinaturas e comentários dos métodos públicos mais importantes (corpo vazio) → algumas iterações sobre esses comentários → variáveis de instância com comentário → só então os corpos dos métodos, com comentários de implementação conforme necessário. Três benefícios: (1) o contexto de design está fresco na cabeça, produzindo comentários melhores; (2) a escrita do comentário funciona como teste de design — comentário difícil de deixar curto e completo é sinal de abstração ruim (red flag **Hard to Describe**); (3) o processo fica mais agradável, porque achar a descrição mais simples e completa possível é uma fonte de satisfação, não drudge work adiado para o fim do projeto.

## Comentário Como Sintoma de Naming Fraco (Visão Convergente com Clean Code, Neste Ponto)

[[wiki/sources/9-code-smells-como-identificar-codigo-ruim]] traz um exemplo pontual que, nesse caso específico, converge com a posição de Clean Code (não com Ousterhout): `if age > 16` com o comentário "idade para tomar cerveja" em cima é apresentado como sinal de que o código não está claro o suficiente — a correção sugerida é nomear a variável diretamente (`idade_para_tomar_cerveja_alemanha = 16`), eliminando o comentário. A fonte reconhece explicitamente que isso não é regra absoluta ("às vezes realmente precisa" de comentário) — o caso citado é especificamente sobre um comentário substituível por naming melhor de uma constante, não um argumento geral contra comentários de interface como os que Ousterhout defende acima.

## Manutenção — como não deixar comentários ficarem obsoletos

- Manter o comentário perto do código que descreve (não em header file distante).
- Documentar no código, não na mensagem de commit.
- Evitar duplicação — se não há um lugar óbvio para uma decisão que atravessa módulos, usar um arquivo central (`designNotes`) com referências curtas a partir de cada ponto afetado.
- Revisar o diff antes de commitar, checando se a documentação ainda bate com o código.
- Comentários mais abstratos (de nível mais alto que o código) envelhecem melhor, porque só mudanças de comportamento geral os invalidam — não qualquer edição de detalhe.

## Relação com outros conceitos

- [[wiki/concepts/modulo-profundo]] — a qualidade do comentário de interface é o teste prático de quão profundo um módulo realmente é.
- [[wiki/concepts/red-flags-de-design]] — Comment Repeats Code, Implementation Documentation Contaminates Interface e Hard to Describe são os três red flags de comentários catalogados no livro.
- [[wiki/concepts/naming]] — nomes e comentários são as duas ferramentas do livro para reduzir obscuridade; Ousterhout defende as duas contra a posição de Martin de eliminar comentários em favor de nomes de método extremamente longos.
- [[wiki/concepts/refatoracao]] — regras de manutenção de comentários (Cap. 16) aplicadas especificamente ao contexto de modificar código já existente.

## "A Utopia do Código Autodocumentado" Contrariada pelos Projetos Open Source Mais Citados

[[wiki/sources/filosofia-design-software-podcast-eduardo-matos-otavio-santana-mauricio-linhares]] escolhe o Cap. 15 como o trecho mais valioso do livro, reforçando a discordância com Clean Code por um caminho empírico: projetos amplamente reconhecidos como referência de qualidade — API pública do Google, o kernel Linux, a JVM, o Spring — usam comentários extensivamente, contrariando a "utopia" de que código suficientemente bem escrito dispensaria documentação. O argumento não é uma citação do livro, mas converge diretamente com a posição de Ousterhout já registrada acima.

## Documentação extensa como sinal de alerta (cap. 2)

No cap. 2.3, Ousterhout diz que "a necessidade de documentação extensa costuma ser um alerta vermelho de que o design não está muito adequado", e que a melhor forma de reduzir a obscuridade é simplificar o design ([[wiki/sources/filosofia-do-design-de-software-cap-02-natureza-da-complexidade]]). Isso não contradiz a defesa dos comentários feita nesta página: o design reduz o quanto há para explicar, e o comentário registra o que o código não consegue expressar. O que acende o alerta é ter de documentar muito para compensar uma estrutura ruim (conciliação desta wiki).

## Documentação como investimento (cap. 3)

A 3.2 lista "escrever uma boa documentação" entre os investimentos proativos da programação estratégica, ao lado de testar alternativas de design ([[wiki/sources/filosofia-do-design-de-software-cap-03-codigo-funcional-nao-e-suficiente]], [[wiki/concepts/programacao-tatica-vs-estrategica]]). Os caps. 12 a 16 desenvolvem a ideia.

## Cap. 12 em primeira mão (2026-12-01)

[[wiki/sources/filosofia-do-design-de-software-cap-12-por-que-escrever-comentarios]] traz o texto do cap. 12 e corrige dois pontos da lista acima. O custo: o autor estima que digitar código não passa de ~10% do tempo de desenvolvimento e que comentar, no limite superior, acrescenta outros ~10% (12.2); a wiki dizia ~5%, número que não está no texto. A desatualização (12.3) vem com um argumento, não só com disciplina: grandes mudanças na documentação só acompanham grandes mudanças no código, que custam mais, e a revisão de código pega comentários obsoletos. O capítulo também dá a razão de fundo: "sem comentários, não é possível ocultar a complexidade", porque a declaração de um método não diz, por exemplo, se o `end` de um `substring` está incluído (12.1). A documentação reduz carga cognitiva e incógnitas desconhecidas, não amplificação de mudanças (12.5). Na 12.6, Ousterhout concede que bom design reduz os comentários dentro do corpo dos métodos, o que fecha a conciliação com o cap. 2.3 feita acima.

## Comentário como erro de iniciante (Matheus Leandro Ferreira)

[[wiki/entities/matheus-leandro-ferreira]] lista não comentar como o terceiro erro mais comum do iniciante: "comentários não são enfeites"; depois de uma semana você não sabe mais o que aquele `if` fazia. A receita: comentar enquanto desenvolve, dizendo de forma objetiva o que o bloco faz, sem exagero. O caso que ele conta, um código de 2014 sem comentário nenhum que precisou manter, é o argumento de Ousterhout sobre o custo de reconstruir intenção.

## Cap. 13 em primeira mão (2026-12-02)

[[wiki/sources/filosofia-do-design-de-software-cap-13-comentarios-devem-descrever-o-que-nao-e-obvio]] traz o texto do cap. 13. Confirma a lista do TL;DR acima: unidades (13.3), pré-condições e efeitos colaterais (13.5) são exemplos do cap. 13, não do 12. Acrescenta: (1) **quatro categorias** de comentário: interface, membro de estrutura de dados, implementação e entre módulos ([[wiki/concepts/documentacao-intermodular]]); as duas primeiras são as importantes, e toda classe, variável de classe e método deve ter comentário (13.1). (2) **Nível de detalhe diferente do código**: abaixo dele, o comentário dá precisão (unidade, limites inclusivos ou exclusivos, nulo, quem libera o recurso, invariantes; 13.3); acima, dá intuição (o propósito de um bloco; 13.4). No mesmo nível, repete o código. (3) Usar no comentário palavras diferentes das do nome (13.2). (4) Documentar variáveis com substantivos, não verbos: o que representam, não como são manipuladas (13.3). Correção de atribuição: o `designNotes` da seção de manutenção abaixo é da 13.7, não do cap. 16.

## Cap. 15 em primeira mão (2026-12-02)

[[wiki/sources/filosofia-do-design-de-software-cap-15-escreva-os-comentarios-primeiro]] traz o texto do cap. 15 e completa a seção "Escrever os comentários primeiro" acima. (1) **O processo tem iteração:** depois dos comentários de interface e assinaturas com corpo vazio, o autor faz "algumas iterações" até a estrutura parecer certa, antes das variáveis de instância e dos corpos; método novo descoberto no caminho ganha o comentário de interface antes do corpo (15.2). Resultado: "Nunca há um acúmulo de comentários não escritos". (2) **Por que adiar falha** (15.1): adiar vira nunca, e o comentário escrito no fim, de memória fraca e olhando o código, repete o código. (3) **Canário na mina de carvão** (15.3): o comentário de interface completo mede a profundidade; se precisa descrever os principais recursos da implementação, o método é raso; comentário longo de variável sugere decomposição errada. Quadro **Difícil de Descrever**. A medida só vale se o comentário for completo e claro. (4) **Custo:** a 15.5 estima digitar código e comentários juntos em ≤10% do tempo, e os comentários em ≤5%. **Os ~5% que esta página tinha vêm daqui**, e a frase "mesmo assumindo metade das linhas sendo comentário" também; a correção para ~10% feita no ingest do cap. 12 vale para a conta da 12.2, que usa outra premissa (só código ≤10%, comentários somam outros ≤10%). O livro traz as duas contas sem conciliar; ambas são estimativas sem dado. A 15.5 acrescenta uma hipótese: comentar primeiro estabiliza as abstrações e "é possível" que saia mais rápido no geral.

## Cap. 16 em primeira mão (2026-12-02)

[[wiki/sources/filosofia-do-design-de-software-cap-16-modificando-codigo-existente]] confere a lista da seção de manutenção acima e a detalha: (1) o comentário de interface fica no arquivo de código, ao lado do corpo, e não no `.h`; quem usa a abstração lê a documentação gerada (Doxygen, Javadoc) ou a da IDE (16.2); (2) comentários de implementação vão no escopo mais restrito que cobre o código descrito, um por fase, com um resumo da estratégia no topo se ajudar (16.2); (3) quanto mais longe do código, mais abstrato (16.2 e 16.6); (4) cada decisão documentada uma vez, com referências curtas ("Veja o comentário em xyz") nos outros pontos, porque a referência obsoleta se denuncia e a cópia obsoleta não (16.4); (5) não explicar antes de uma chamada o que o método chamado faz (16.4); (6) documentação externa (especificação HTTP, manual do usuário) é referenciada, não copiada (16.4); (7) a revisão do diff antes do commit também pega código de depuração e TODOs (16.5). O `designNotes` volta na 16.4 só como remissão à 13.7.

## Interface × implementação na conclusão (cap. 22)

[[wiki/sources/filosofia-do-design-de-software-cap-22-conclusao]] lista "separar a documentação de interface da documentação de implementação" entre as três ideias gerais do livro, ao lado de classes profundas e de eliminar erros. O retorno: "a documentação clara que você escreveu há seis meses poupará seu tempo quando você retornar ao código". É o argumento do cap. 12, agora como prova de que o investimento se paga.

## Key Sources

- [[wiki/sources/filosofia-do-design-de-software-livro-completo]] — Caps. 12, 13 e 15 (as quatro desculpas, interface vs. implementação, escrever comentários primeiro, discordância com Clean Code)
- [[wiki/sources/9-code-smells-como-identificar-codigo-ruim]] — exemplo pontual de comentário substituível por naming melhor de constante (convergente com Clean Code, não com a defesa geral de Ousterhout)
- [[wiki/sources/filosofia-design-software-podcast-eduardo-matos-otavio-santana-mauricio-linhares]] — Cap. 15 escolhido como o trecho mais importante do livro; projetos open source de referência (Google, Linux, JVM, Spring) como contra-exemplo prático da "utopia do código autodocumentado"
- [[wiki/sources/filosofia-do-design-de-software-cap-02-natureza-da-complexidade]] — documentação extensa como sinal de design inadequado
- [[wiki/sources/filosofia-do-design-de-software-cap-03-codigo-funcional-nao-e-suficiente]]: 3.2, documentação como investimento proativo
- [[wiki/sources/filosofia-do-design-de-software-cap-12-por-que-escrever-comentarios]] — texto do cap. 12: as quatro desculpas, comentários e abstração, custo de ~10% (corrige ~5%), resposta a *Clean Code*
- [[wiki/sources/aula-bonus-erros-de-devs-iniciantes-matheus-leandro-ferreira-galego]]: não comentar como erro de iniciante; caso do código de 2014
- [[wiki/sources/filosofia-do-design-de-software-cap-13-comentarios-devem-descrever-o-que-nao-e-obvio]] — texto do cap. 13: quatro categorias, precisão × intuição, `IndexLookup`, `designNotes` (13.7)
- [[wiki/sources/filosofia-do-design-de-software-cap-15-escreva-os-comentarios-primeiro]] — texto do cap. 15: processo com iteração, adiar vira nunca, canário na mina de carvão, quadro Difícil de Descrever, custo de ~5% (origem do número)
- [[wiki/sources/filosofia-do-design-de-software-cap-16-modificando-codigo-existente]] — texto do cap. 16: comentário perto do código, no código e não no commit, sem duplicação, diff antes do commit, alto nível
- [[wiki/sources/filosofia-do-design-de-software-cap-22-conclusao]] — cap. 22: separar documentação de interface e de implementação como ideia geral; documentação de seis meses atrás como retorno
