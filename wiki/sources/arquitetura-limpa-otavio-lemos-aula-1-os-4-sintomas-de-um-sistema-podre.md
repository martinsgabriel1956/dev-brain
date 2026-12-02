---
type: source
title: "Os 4 Sintomas de um Sistema Podre (curso de Otávio Lemos, aula 1)"
aliases: ["Aula 1 - Os 4 Sintomas de Um Sistema Podre", "rigidez fragilidade imobilidade viscosidade", "sintomas de sistema podre otávio lemos"]
date_created: 2026-12-01
date_updated: 2026-12-01
source_count: 0
tags: [clean-architecture, design-de-software, design-rot, rigidez, fragilidade, imobilidade, viscosidade, acoplamento, coesao, ci-cd, uncle-bob, curso]
skill: tech-mentor-backend
status: draft
source_file: "/home/gabriel-martins/Documentos/dev-brain/raw/arquitetura-limpa-otavio-lemos-aula-1-os-4-sintomas-de-um-sistema-podre.md"
source_url: ""
author: "Otávio Lemos"
date_published: ""
date_ingested: 2026-12-01
---

# Os 4 Sintomas de um Sistema Podre (curso de Otávio Lemos, aula 1)

## TL;DR

Segunda aula (cerca de 10 minutos) do curso de Arquitetura Limpa de [[wiki/entities/otavio-lemos]], ainda motivacional. Ela apresenta os quatro [[wiki/concepts/sintomas-de-design-podre|sintomas de design podre]]: **rigidez** (mudança pequena vira cascata de mudanças), **fragilidade** (mudar um módulo quebra outro), **imobilidade** (não dá para extrair e reutilizar uma parte) e **viscosidade**, que pode ser de projeto (a gambiarra é mais fácil que a mudança certa) ou de ambiente (build e testes lentos empurram para atalhos). Os quatro são ligados a [[wiki/concepts/acoplamento]] alto e [[wiki/concepts/coesao]] baixa. A aula não cita a origem, mas a lista, as definições e até o efeito sobre a gerência vêm do artigo *Design Principles and Design Patterns* (2000) de Robert Martin ([[wiki/entities/uncle-bob]]).

## Key Claims

**Claim:** Os sintomas de apodrecimento estão ligados a acoplamento (grau de dependência entre módulos) e coesão (cada módulo responsável por poucas coisas). [[wiki/entities/kent-beck]] diria que acoplamento e coesão são "as métricas fundamentais da engenharia de software".
**Evidence:** Fala da aula. `[external]` Em *Tidy First?*, Beck baseia sua teoria de design em acoplamento e coesão de Yourdon e Constantine (*Structured Design*) e formula a "equivalência de Constantine": custo do software ≈ custo de mudá-lo ([Tidy First? no O'Reilly](https://www.oreilly.com/library/view/tidy-first/9781098151232/ch30.html), [newsletter de Beck](https://tidyfirst.substack.com/p/constantines-equivalence)).
**Confidence:** média para a frase atribuída a Beck: a ideia bate com *Tidy First?*, mas a formulação "métricas fundamentais" não foi localizada. Os conceitos são de Constantine, não de Beck.

**Claim:** **Rigidez** é quando toda mudança, mesmo a menor, demora muito: você altera um módulo, descobre que ele está acoplado a outro, que depende de um terceiro, e uma mudança de dois dias vira semanas. Se o sistema é coeso, a feature mora em um ou dois módulos; se não, está espalhada.
**Evidence:** Fala da aula. `[external]` Martin (2000): "A design is rigid if a single change causes a cascade of subsequent changes in dependent modules" ([cópia do artigo, SDSU](https://eli.sdsu.edu/courses/fall19/cs635/Principles_and_Patterns.pdf)).
**Confidence:** alta: definição fiel à fonte primária.

**Claim:** A rigidez vira política de gerência: o gerente (ou líder) percebe que mudanças simples demoram e passa a pedir menos mudanças. "Um problema de design chega [a] afetar até a gerência e chega [a] criar uma política de gerência."
**Evidence:** Fala da aula; Martin diz que o que começa como deficiência de design acaba virando "adverse management policy" `[external]` (mesmo artigo).
**Confidence:** alta como paráfrase do artigo; o efeito em si é anedótico.

**Claim:** **Fragilidade** é quando alterar um módulo "dá pau" em outros, sem relação aparente: como o mecânico que conserta o motor e o vidro elétrico para de abrir. Gerente e desenvolvedores passam a ter medo de mudar.
**Evidence:** Analogia do carro na aula. Martin: "the tendency of the software to break in many places every time it is changed" `[external]`.
**Confidence:** alta. Na aula, "arquitetura sólida" é usada como oposto de frágil; ver o trocadilho com SOLID em [[wiki/concepts/single-responsibility-principle]].

**Claim:** **Imobilidade** é a incapacidade de extrair uma parte do sistema para reusar em outro lugar, porque a "bagagem" do módulo vem junto. Exemplo: uma validação de e-mail escrita de forma desacoplada e coesa pode ir para outro sistema; acoplada, fica presa.
**Evidence:** Fala da aula. Martin acrescenta a consequência: o software "is simply rewritten instead of reused" `[external]`.
**Confidence:** alta.

**Claim:** **Viscosidade de projeto** é quando a mudança que quebra o design (o "hack", a gambiarra) é mais fácil que a que preserva o design: "é mais fácil fazer a coisa errada do que a coisa certa".
**Evidence:** Fala da aula; Martin: "It is easy to do the wrong thing, but hard to do the right thing" `[external]`.
**Confidence:** alta.

**Claim:** **Viscosidade de ambiente** é quando o ambiente é lento: compilação demorada leva a mudanças que evitam recompilar tudo; testes end-to-end e de integração lentos fazem o time dar menos push. Regra de bolso citada: um pipeline de CI deveria durar "um cafezinho", não "um almoço", muito menos "a noite inteira".
**Evidence:** Fala da aula ("Esses dias eu vi dizer que existem três pipelines de integração contínua"). O exemplo de compilação é o de Martin; o de CI é atualização do autor.
**Confidence:** média: a regra dos três pipelines não tem fonte identificada. Ver [[wiki/concepts/ci-cd]] e [[wiki/concepts/loop-de-feedback-rapido]].

**Claim:** Um sistema frágil, rígido, imóvel e viscoso precisa de muita gente para ser mantido; quanto melhor a arquitetura, menos desenvolvedores são necessários.
**Evidence:** Fecho da aula, retomando a promessa da aula 0 ([[wiki/sources/arquitetura-limpa-otavio-lemos-aula-0-motivando-a-arquitetura-limpa]]).
**Confidence:** média: promessa sem números, como na aula 0.

## Precisões e tensões com a wiki

1. **Origem não citada.** A aula apresenta os quatro sintomas como se fossem do curso; são de Martin (2000), reaparecem em *Agile Software Development* (2002) com mais três (complexidade desnecessária, repetição desnecessária, opacidade). Registrado em [[wiki/concepts/sintomas-de-design-podre]].
2. **"Não tem a ver com Single Responsibility Principle".** A legenda diz "não", mas o contexto (cada módulo responsável por uma coisa, "que [a gente vai] ver mais para frente") indica que o autor disse que coesão *tem a ver* com o SRP. Mantido literal no raw; tratado aqui como provável erro de legenda.
3. **Rigidez × fragilidade × amplificação de mudanças.** A rigidez de Martin é quase a *change amplification* de Ousterhout; a fragilidade se parece com as *unknown unknowns*. Ver [[wiki/concepts/sintomas-de-complexidade-ousterhout]]: Martin olha para o efeito da dependência; Ousterhout, para o custo cognitivo.
4. **Imobilidade e DRY.** Reusar pressupõe extrair; a aula liga reuso a baixo acoplamento, não a eliminar duplicação de texto. Ver [[wiki/concepts/dry]].

## Entities

- [[wiki/entities/otavio-lemos]]: autor e professor do curso
- [[wiki/entities/uncle-bob]]: autor original dos quatro sintomas (não citado na aula)
- [[wiki/entities/kent-beck]]: citado sobre acoplamento e coesão

## Concepts

- [[wiki/concepts/sintomas-de-design-podre]]: os quatro sintomas (criado neste ingest)
- [[wiki/concepts/acoplamento]]: causa comum de rigidez, fragilidade e imobilidade
- [[wiki/concepts/coesao]]: feature concentrada em poucos módulos
- [[wiki/concepts/single-responsibility-principle]]: anunciado para mais adiante no curso
- [[wiki/concepts/sintomas-de-complexidade-ousterhout]]: taxonomia vizinha de sintomas
- [[wiki/concepts/ci-cd]]: viscosidade de ambiente no pipeline
- [[wiki/concepts/loop-de-feedback-rapido]]: feedback lento como causa de atalhos
- [[wiki/concepts/dry]]: reuso que a imobilidade impede
- [[wiki/concepts/clean-architecture]]: o curso propõe a arquitetura como remédio

## Open Questions

- A citação de Beck ("métricas fundamentais da engenharia de software") não foi localizada literalmente.
- A regra dos três pipelines (cafezinho, almoço, noite inteira) não tem fonte identificada.
- Trechos ambíguos (ver o log): "extrair vídeos do sistema" (talvez "pedaços" ou "módulos"), "sido o projeto" (talvez "ou seja, o projeto"), "comemos o próprio desenvolvedor" (talvez "mesmo o próprio").

## Raw quotes

- "um problema de design chega afetar até a gerência e chega criar uma política de gerência"
- "um problema relacionado com motor que foi consertado gera um problema no vidro"
- "É quando é mais fácil fazer a coisa errada do que a coisa certa."
- "um que demora um cafezinho, um que demora um almoço e um que demora a noite inteira"

## Key Sources

- [[wiki/sources/arquitetura-limpa-otavio-lemos-aula-2-o-que-e-arquitetura-de-software]] — aula seguinte do curso: o que é arquitetura de software
