---
type: concept
title: "Refatoração"
aliases: ["refactoring", "refatorar"]
date_created: 2026-07-15
date_updated: 2026-12-11
source_count: 26
tags: [refactoring, clean-code, craftsmanship, design-de-software, tech-debt]
skill: tech-mentor-backend
status: draft
---

# Refatoração

Processo de modificar a estrutura interna de um sistema de software **sem alterar seu comportamento externo**. Não é sinônimo de "reescrever" nem de "corrigir bug" — é melhorar o design do código depois que ele já foi escrito, preservando exatamente o que o sistema faz por fora.

## Dois pilares da definição

1. **Comportamento externo intacto.** Uma refatoração nunca deve ser feita ao mesmo tempo que se adiciona ou altera uma funcionalidade — ver [[wiki/concepts/dois-chapeus-kent-beck]].
2. **Estrutura interna livre para mudar** — às vezes drasticamente — desde que o resultado observável (inputs/outputs, efeitos colaterais) permaneça o mesmo.

## Por que o design degrada com o tempo

Todo sistema tende a começar organizado. A cada nova feature, cada hotfix sob pressão de prazo, o design bem pensado vai sendo "atropelado" — um `if` aqui, uma regra ali, até uma classe que começou coesa virar um [[wiki/concepts/god-object]] que ninguém tem coragem de tocar. Um compilador não se importa se o código está feio; o humano sim — código com design ruim é difícil de entender, difícil de saber tudo que precisa mudar, e por isso mais propenso a bugs. Ver [[wiki/concepts/entropia-de-software]].

### A analogia da jardinagem (Pragmatic Programmer)

[[wiki/sources/refatoracao-pragmatic-programmer-martin-fowler-2a-edicao]] registra uma analogia do *Pragmatic Programmer*: desenvolvimento de software é comparado com mais frequência a construção civil, mas essa analogia é enganosa — um prédio pronto não continua "vivo". Uma analogia mais adequada é a de jardinagem: plantas daninhas crescem, galhos saem em excesso, e é preciso podar continuamente para manter o jardim saudável. Refatoração é essa poda — uma atividade de rotina (como cortar grama), não um projeto esporádico.

### Refatoração como mudança mínima, isolada

A mesma fonte reforça a definição de Fowler com um exemplo concreto: renomear uma variável já é uma refatoração completa — muda a estrutura, não o comportamento. Isoladamente, uma única refatoração desse tipo pode parecer pequena demais para valer o esforço; o valor aparece na soma de muitas pequenas alterações feitas com frequência, não numa refatoração isolada e grande.

## Como não piorar o código refatorando

A garantia central é **cobertura de testes automatizados** — de preferência barata e rápida de rodar (base da [[wiki/concepts/piramide-de-testes]], não testes E2E). Se a funcionalidade a ser refatorada não tem testes, o primeiro passo é escrevê-los só para aquele escopo, para mapear o comportamento real antes de mexer na estrutura.

A refatoração deve avançar em **passos pequenos**, nunca reescrevendo um módulo inteiro de uma vez numa branch isolada — o risco é terminar com um estado que não entrega nem a refatoração nem funcionalidade nova, e um merge quase impossível. O processo deve permitir parar a qualquer momento sem deixar o comportamento externo do sistema quebrado; se a refatoração deixa o sistema quebrado por horas ou dias, é sinal de alerta.

### Bugs encontrados durante a refatoração

Segundo [[wiki/entities/martin-fowler]] (*Refactoring: Improving the Design of Existing Code*): um bug **já conhecido e priorizado** deve ser deixado como está — o objetivo é reproduzir exatamente o comportamento externo que existia antes da refatoração começar. Um bug **novo, ainda não mapeado**, pode ser corrigido no mesmo momento, mas só com certeza absoluta de que é de fato um bug real — senão a refatoração se mistura com mudança de comportamento.

## Quando refatorar é uma boa ideia

- **Refatoração oportunista** (a mais comum e recomendada): imediatamente antes de adicionar uma funcionalidade nova muito parecida com um comportamento já existente. A alternativa ruim é duplicar o método/código, o que obriga a alterar em múltiplos lugares sempre que a regra compartilhada mudar no futuro.
- Quando o código está difícil de entender (lógica confusa, duplicação) e é preciso se embrenhar nele de qualquer forma para dar manutenção.
- Se a refatoração necessária ultrapassa horas/dias de esforço, o caminho é registrá-la como [[wiki/concepts/tech-debt-como-ferramenta|débito técnico]] para um momento mais oportuno, em vez de insistir ali.

Existem também **refatorações planejadas** (revisões de código dedicadas), mais raras que as oportunistas.

### As duas motivações de Fowler

Segundo [[wiki/sources/refatoracao-pragmatic-programmer-martin-fowler-2a-edicao]], Fowler resume as motivações para refatorar em duas: (1) você entendeu melhor o código e quer refletir esse entendimento na estrutura; (2) uma alteração planejada seria difícil de fazer no estado atual do código, e refatorar facilita essa mudança. A recomendação é alternar continuamente entre adicionar funcionalidade e refatorar, nunca parar de fazer as duas ao longo da vida do sistema.

### Seis situações do Pragmatic Programmer

A mesma fonte lista seis gatilhos concretos do *Pragmatic Programmer* para decidir refatorar:

1. **Duplicação** — viola DRY (*don't repeat yourself*).
2. **Falta de ortogonalidade** — código muito acoplado, que pede desacoplamento.
3. **Conhecimento desatualizado** — você aprendeu algo novo sobre requisitos ou domínio que o código ainda não reflete.
4. **Mudança de prioridades no uso real** — usuários reais revelam que partes tidas como importantes não são, e vice-versa.
5. **Oportunidade de melhoria de performance** — refatorar mantendo o comportamento, mas com melhor desempenho.
6. **Quando um teste está passando** — contraintuitivo, mas é o momento de maior segurança para alterar: o teste de regressão avisa se o comportamento quebrou.

### Code smells como gatilho para decidir refatorar (com cautela)

[[wiki/sources/9-code-smells-como-identificar-codigo-ruim]] acrescenta um filtro prático antes de agir sobre um [[wiki/concepts/code-smells|code smell]]: um smell não é prova determinística de que o código precisa ser refatorado. A régua proposta — compreensível? testável? baixo acoplamento? alta coesão? modular? fácil manutenção? — decide se vale a pena agir. O aviso final da fonte é análogo ao já registrado acima para [[wiki/concepts/red-flags-de-design]]: não varrer a code base caçando smells para corrigir sem antes considerar se a melhoria vale o custo naquele caso concreto.

## Quando NÃO refatorar

- Algoritmo complicado (às vezes proprietário) que funciona desde a primeira versão e não precisa ser entendido/alterado agora — refatorar só compensa se for necessário mexer internamente naquele código.
- Quando reescrever do zero é mais barato que refatorar — decisão arriscada, pois só dá para saber que algo é "difícil de refatorar" depois de já ter se debruçado sobre o código por um tempo.

## Benefícios (por que vale o esforço)

1. Freia a degradação contínua do design.
2. Aumenta a manutenibilidade — código refatorado é mais legível para quem for mexer nele depois (frequentemente você mesmo).
3. Ajuda a encontrar bugs e comportamentos inesperados, como efeito colateral de entender melhor a estrutura interna.
4. Contraintuitivamente, **acelera** a entrega: segundo Fowler, investir no design interno reduz o tempo de entrega de features futuras, porque adicionar comportamento a um código bem desenhado é mais rápido que a um código degradado.

## Gestão e o hábito da refatoração

Refatoração idealmente não é um "projeto" à parte que precisa de aprovação — é incorporada no tempo normal de desenvolvimento de uma feature, do mesmo jeito que se reserva tempo para escrever testes. Com gestão pouco técnica, a recomendação prática é simplesmente não pedir permissão para esse tempo embutido. Com gestão técnica, vale abrir a discussão sobre quando uma refatoração deixa de ser oportunista e deve virar item priorizado de débito técnico.

## "Ficar estratégico" ao modificar código existente (Ousterhout)

[[wiki/sources/filosofia-do-design-de-software-livro-completo]] (Cap. 16) discute manutenção contínua sob a mesma régua tática/estratégica do Cap. 3 (ver [[wiki/concepts/tech-debt-como-ferramenta]]): ao corrigir bug ou adicionar feature em código existente, o objetivo estratégico não é "a menor mudança possível que funcione" — é deixar o sistema com a estrutura que teria se tivesse sido projetado desde o início considerando aquela mudança. Regras práticas complementares para manter a refatoração e a documentação sustentáveis ao longo do tempo:

- **Comentários perto do código, não em arquivo de cabeçalho distante** — a chance de um comentário ser atualizado cai com a distância até o código que ele descreve.
- **Documentação no código, não na mensagem de commit** — um desenvolvedor futuro raramente vai vasculhar o log do git para entender uma decisão; se a informação importa depois, ela precisa estar no código.
- **Evitar duplicação de documentação** — se não há um lugar óbvio único para uma decisão cross-module, o autor recomenda um arquivo central `designNotes` com referências curtas a partir de cada ponto do código afetado (o cap. 16 remete à 13.7; o exemplo dos "zombie servers" do RAMCloud é só da 13.7).
- **Revisar o diff antes de commitar** — checagem manual de que cada mudança de código tem a documentação correspondente atualizada.

A raiz disso está no cap. 3 (3.2), que chama de **investimento reativo** o hábito de, ao descobrir um problema de design, consertá-lo em vez de ignorar ou remendar ([[wiki/sources/filosofia-do-design-de-software-cap-03-codigo-funcional-nao-e-suficiente]], [[wiki/concepts/programacao-tatica-vs-estrategica]]).

## Extract Interface: uma refatoração estrutural de tipos, não de comportamento

[[wiki/sources/extract-interface-xunitpatterns]] cataloga uma refatoração de Fowler mais restrita que as discutidas acima: **Extract Interface** — quando vários clientes usam apenas um subconjunto da interface de uma classe, ou duas classes compartilham parte do seu contrato, extrai-se esse subconjunto para uma interface própria. Diferente das refatorações de design/legibilidade tratadas nas seções anteriores, esta é puramente uma mudança de **vocabulário de tipos**: nada no comportamento observável muda. Ganhou relevância prática além do código de produção como pré-requisito técnico para instalar [[wiki/concepts/test-doubles|Test Doubles]] via [[wiki/concepts/dependency-injection|Dependency Injection]] em linguagens estaticamente tipadas — ver [[wiki/concepts/extract-interface]].

## Extract Method: a refatoração-irmã que remove duplicação de comportamento, não de tipos

[[wiki/sources/extract-method-xunitpatterns]] agora fecha, com fonte primária dedicada, uma lacuna citada de passagem em [[wiki/sources/testcase-class-xunitpatterns]]: **Extract Method**, refatoração de Fowler fácil de confundir com Extract Interface pelo nome parecido. Enquanto Extract Interface muda o vocabulário de *tipos* que os clientes enxergam, Extract Method extrai código duplicado (tipicamente entre Test Methods) para um método nomeado — no vocabulário de testes, um **Test Utility Method**. Meszaros a recomenda especificamente para evitar **Test Code Duplication**; o método extraído pode ficar na própria [[wiki/sources/testcase-class-xunitpatterns|Testcase Class]] ou ser movido para uma Testcase Superclass ou um Test Helper — nenhum dos dois com página própria ainda. Ver [[wiki/concepts/extract-method]].

## Relacionado

[[wiki/concepts/dois-chapeus-kent-beck]] · [[wiki/concepts/tech-debt-como-ferramenta]] · [[wiki/concepts/boy-scout-rule]] · [[wiki/concepts/piramide-de-testes]] · [[wiki/concepts/god-object]] · [[wiki/concepts/entropia-de-software]] · [[wiki/concepts/essential-complexity]] · [[wiki/concepts/accidental-complexity]] · [[wiki/entities/martin-fowler]] · [[wiki/entities/kent-beck]] · [[wiki/concepts/comentarios-como-ferramenta-de-design]] · [[wiki/concepts/extract-interface]] · [[wiki/concepts/extract-method]]

## Refatorar é o que torna seguro começar simples

[[wiki/sources/como-evitar-overengineering-kiss-yagni-decisoes-embasadas-abordagem-evolutiva]] afirma que alterar e refatorar código simples para algo maior é muito mais fácil do que cortar partes de algo inflado. Não apresenta dados. Ver [[wiki/concepts/abordagem-evolutiva]].

## Na NLW #1, dia 2 (Mayk Brito)

Em [[wiki/sources/nlw-1-dia-2-media-queries-formulario-javascript-ecoleta]], [[wiki/entities/mayk-brito|Mayk Brito]] abre o dia com uma refatoração para iniciantes: refatorar é "refazer algumas coisas do nosso código para torná-lo um pouquinho mais fácil de dar manutenção depois", e "faz parte da vida do dev". O `main.css` crescido vira três arquivos (`main`, `home`, `responsive`) e a página continua igual: "as coisas ainda estão funcionando igual".

## Na NLW #2, dia 2 (Mayk Brito)

Em [[wiki/sources/nlw-2-dia-2-landing-page-grid-pagina-de-estudo-proffy]], [[wiki/entities/mayk-brito|Mayk]] reorganiza o CSS do Proffy em `styles/main.css` e `styles/partials/page-landing.css` ("a gente chama isso de refatorar") e diz que o HTML pode mudar "quantas vezes forem necessárias, até que você atinja o layout que você deseja".

## Na NLW #2, dia 3 (Mayk Brito)

Em [[wiki/sources/nlw-2-dia-3-formulario-dar-aulas-javascript-proffy]]: "refatorar é melhorar o seu código, é você reescrever parte do seu código a fim de melhorá-lo". Como o cabeçalho e os campos se repetem entre as páginas, o CSS sai para `partials/header.css` e `partials/forms.css`, importados por study e give-classes.

## Na NLW #2, dia 4 (Mayk Brito)

Em [[wiki/sources/nlw-2-dia-4-back-end-node-express-nunjucks-proffy]], a estrutura do Proffy vira `src/` (views, server.js) e `public/` (images, scripts, styles), e as rotas ganham funções nomeadas (`pageLanding`, `pageStudy`, `pageGiveClasses`) porque "me parece um pouquinho mais organizado".

## Na NLW #2, dia 5 (Mayk Brito)

Em [[wiki/sources/nlw-2-dia-5-banco-de-dados-sqlite-proffy]], o `server.js` encolhe: dados fake vão para `fake-data.js`, as listas e a conversão de horas para `utils/format.js` e as rotas para `pages.js`. Mayk vai "bem devagar" por um feedback de que estava rápido, e confere que o erro esperado ("proffys is not defined") é o único.

## `designNotes` vem do cap. 13 (2026-12-02)

O `designNotes` citado acima entre as regras do cap. 16 está no texto da 13.7 de [[wiki/sources/filosofia-do-design-de-software-cap-13-comentarios-devem-descrever-o-que-nao-e-obvio]], com o exemplo dos zumbis do RAMCloud e o do `enum Status`. O cap. 16 o retoma na 16.4 só como remissão à 13.7, sem os zumbis (ver seção "Cap. 16 em primeira mão"). Ver [[wiki/concepts/documentacao-intermodular]].

## Cap. 16 em primeira mão (2026-12-02)

[[wiki/sources/filosofia-do-design-de-software-cap-16-modificando-codigo-existente]] traz o texto do cap. 16. Confere a régua acima (a estrutura que o sistema teria se tivesse sido projetado com a mudança em mente) e acrescenta três coisas que o resumo não tinha: (1) a frase "se você não está melhorando o design, provavelmente o está piorando" (16.1), que não admite mudança neutra; (2) as exceções que o autor aceita, refatoração de três meses contra solução rápida de duas horas sob prazo, ou mudança que cria incompatibilidade para muitas equipes, com a ressalva de procurar uma alternativa de dias e pedir tempo para voltar depois; (3) a recomendação de que toda organização reserve uma pequena fração do esforço total para limpeza, sem dizer quanto. O `designNotes` aparece na 16.4 só como remissão à 13.7; os zumbis do RAMCloud não estão no cap. 16. A N.T. lembra que a "solução rápida e malfeita" é a gambiarra.

## Trocar uma convenção é refatoração do projeto inteiro (cap. 17, 2026-12-03)

A 17.2 de [[wiki/sources/filosofia-do-design-de-software-cap-17-consistencia]] limita a refatoração por gosto: "ideia melhor" não justifica introduzir uma segunda convenção. Trocar uma convenção exige informação nova e significativa e a atualização de todos os usos antigos, sem deixar rastro da velha; mesmo assim, quem não souber pode reintroduzi-la. Na leitura da wiki, não contradiz a 16.1 ("se não melhora, piora"): melhorar o design de um trecho não autoriza mudar a convenção só nele ([[wiki/concepts/consistencia-no-design-de-software]]).

## Testes unitários como condição da refatoração (cap. 19, 2026-12-03)

A 19.3 de [[wiki/sources/filosofia-do-design-de-software-cap-19-tendencias-de-software]]: sem suíte de testes, grandes mudanças estruturais são perigosas, os desenvolvedores evitam refatorar, minimizam cada mudança e a complexidade se acumula; com boa suíte, refatoram com confiança. O caso do Tcl: trocar o interpretador por um compilador de byte-code mexeu em quase todo o motor, e só um bug passou dos testes depois do alpha. Converge com "Refatorar é o que torna seguro começar simples" acima.

## O gráfico de Fowler sobre design e velocidade (bliki, 2007)

O benefício 4 acima (investir no design acelera a entrega) tem versão própria no bliki: [[wiki/sources/design-stamina-hypothesis-martin-fowler]]. Fowler admite que é hipótese, porque não dá para medir produtividade nem qualidade de design, e a trata como axioma de toda a obra dele. Ver [[wiki/concepts/design-stamina-hypothesis]].

## Quando limpar compensa: juros contra principal (Fowler, 2019)

[[wiki/sources/technical-debt-martin-fowler]] põe números na decisão: feature de 4 dias leva 6 por causa do [[wiki/concepts/cruft]]; limpar custa 5. Para essa feature só, 9 dias contra 6, não compensa; com mais duas parecidas vindo, compensa. Como as estimativas são imprecisas, o conselho é refatorar aos poucos a cada mudança em vez de um grande pagamento.

## Key Sources

- [[wiki/sources/arquitetura-de-sacrificio]] — substituir *módulos individuais* (com boas fronteiras) é a alternativa incremental ao descarte total do sistema
- [[wiki/sources/o-que-e-refatoracao-quando-usar]]
- [[wiki/sources/refatoracao-pragmatic-programmer-martin-fowler-2a-edicao]]
- [[wiki/sources/filosofia-do-design-de-software-livro-completo]] — "ficar estratégico" ao modificar código existente; regras de manutenção de comentários (Cap. 16)
- [[wiki/sources/extrair-melhor-codigo-de-agentes-ia-planejamento-plan-mode-skills]] — refatoração conduzida por IA com [[wiki/concepts/plan-mode|plan mode]] e [[wiki/concepts/strategy-pattern|Strategy]]; comportamento externo (interface do front end) preservado — mas a validação do resultado é visual/estrutural, sem os testes automatizados que esta página exige como garantia
- [[wiki/sources/o-que-estudar-guia-para-iniciantes-andre-casciotti]] — "melhoria contínua" aplicada ao *aprendizado*: implementar uma versão simples primeiro e melhorar depois, uma coisa de cada vez, em vez de tentar fazer tudo perfeito de uma vez ([[wiki/concepts/aprender-com-foco-no-problema]])
- [[wiki/sources/9-code-smells-como-identificar-codigo-ruim]] — catálogo de 9 code smells com régua de seis critérios (compreensível, testável, acoplamento, coesão, modular, manutenção) para decidir se um smell concreto justifica refatoração
- [[wiki/sources/extract-interface-xunitpatterns]] — verbete de "Code Refactorings" (xUnitPatterns.com/Meszaros, conteúdo atribuído a Fowler): Extract Interface como refatoração estrutural de tipos, pré-requisito técnico para Test Doubles em linguagens estaticamente tipadas
- [[wiki/sources/extract-method-xunitpatterns]] — verbete-irmão de "Code Refactorings" (mesma proveniência host≠autor): Extract Method como refatoração de comportamento, técnica recomendada para eliminar Test Code Duplication
- [[wiki/sources/como-ser-dev-essencial-e-ganhar-mais-andre-casciotti]] — melhoria contínua: melhorar código próprio e alheio quando houver janela; refatoração como uma das bases de resolver problemas ([[wiki/concepts/resolver-problemas-como-habilidade-central]])
- [[wiki/sources/como-evitar-overengineering-kiss-yagni-decisoes-embasadas-abordagem-evolutiva]] — evoluir o simples seria mais fácil do que cortar o inflado (sem dados)
- [[wiki/sources/nlw-1-dia-2-media-queries-formulario-javascript-ecoleta]]: CSS dividido em três arquivos sem mudar o resultado
- [[wiki/sources/nlw-2-dia-2-landing-page-grid-pagina-de-estudo-proffy]]: NLW #2, dia 2: styles/ e partials/
- [[wiki/sources/nlw-2-dia-3-formulario-dar-aulas-javascript-proffy]]: NLW #2, dia 3: header.css e forms.css compartilhados
- [[wiki/sources/nlw-2-dia-4-back-end-node-express-nunjucks-proffy]]: NLW #2, dia 4: src/public e funções nomeadas
- [[wiki/sources/nlw-2-dia-5-banco-de-dados-sqlite-proffy]]: NLW #2, dia 5: utils/format, pages.js
- [[wiki/sources/filosofia-do-design-de-software-cap-03-codigo-funcional-nao-e-suficiente]]: 3.2, investimento reativo: consertar o problema de design em vez de remendar
- [[wiki/sources/filosofia-do-design-de-software-cap-16-modificando-codigo-existente]] — texto do cap. 16: estrutura "como se projetado com a mudança", "se não melhora, piora", exceções de prazo, fração do esforço para limpeza

## No JavaScript Ninja, semana 33 (Fernando Daciuk)

Como terceira fase do ciclo de [[wiki/concepts/tdd|TDD]]: em [[wiki/sources/javascript-ninja-escrevendo-os-primeiros-testes]], refatorar é reescrever "de forma a remover a duplicação, ou melhorar o teu código, mas [...] não escreve a funcionalidade nova", e "os testes têm que continuar passando". Em [[wiki/sources/javascript-ninja-escrevendo-mais-testes]], o refactor do `sum` extrai `isEmpty` e `isNumber` do `if`: "agora é o momento de você escrever código limpo".

## Key sources (adição 2026-10-07)

- [[wiki/sources/como-trabalhar-com-projeto-caotico-sem-surtar-andre-casciotti]] — refatorar sustenta a melhoria contínua: entregar "mais ou menos" agora com segurança de melhorar depois ([[wiki/concepts/melhor-possivel-com-o-tempo-disponivel]])
- [[wiki/sources/filosofia-do-design-de-software-cap-13-comentarios-devem-descrever-o-que-nao-e-obvio]] — 13.7: origem do `designNotes`
- [[wiki/sources/filosofia-do-design-de-software-cap-17-consistencia]] — 17.2: trocar convenção só com informação nova e atualização de todos os usos
- [[wiki/sources/filosofia-do-design-de-software-cap-19-tendencias-de-software]] — 19.3: testes unitários tornam a refatoração segura; compilador de byte-code do Tcl
- [[wiki/sources/javascript-ninja-escrevendo-os-primeiros-testes]]: JavaScript Ninja, semana 33, vídeo 02: Chai, --save-dev, primeiro ciclo red-green-refactor
- [[wiki/sources/javascript-ninja-escrevendo-mais-testes]]: JavaScript Ninja, semana 33, vídeo 04: isNumber com toString.call, refactor, testes como documentação
- [[wiki/sources/design-stamina-hypothesis-martin-fowler]] — fonte primária do argumento "investir no design acelera a entrega", admitido como hipótese não testável
- [[wiki/sources/technical-debt-martin-fowler]] — exemplo 4/6/9 dias de quando refatorar antes da feature compensa
