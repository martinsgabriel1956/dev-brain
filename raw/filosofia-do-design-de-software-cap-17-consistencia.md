# Capítulo 17 — Consistência

A consistência é uma ferramenta poderosa para reduzir a complexidade de um sistema e tornar seu comportamento mais óbvio. Se um sistema é consistente, isso significa que coisas semelhantes são feitas de maneiras semelhantes, e coisas diferentes são feitas de maneiras diferentes. A consistência cria uma alavancagem cognitiva: uma vez que você aprende como algo é feito em um lugar, pode usar esse conhecimento para entender imediatamente outros lugares que utilizam a mesma abordagem. Se um sistema não for implementado de forma consistente, os desenvolvedores precisarão aprender sobre cada situação separadamente. Isso levará mais tempo.

A consistência reduz erros. Se um sistema não for consistente, duas situações podem parecer iguais quando, na verdade, são diferentes. Um desenvolvedor pode ver um padrão que parece familiar e fazer suposições incorretas com base em interações anteriores com esse padrão. Por outro lado, se o sistema for consistente, as suposições feitas com base em situações de aparência familiar serão seguras. A consistência permite que os desenvolvedores trabalhem mais rapidamente e com menos erros.

## 17.1 Exemplos de consistência

A consistência pode ser aplicada em muitos níveis em um sistema; aqui estão alguns exemplos.

**Nomes.** O Capítulo 14 já discutiu os benefícios de usar nomes de maneira consistente.

**Estilo de código.** Hoje em dia, é comum que as organizações de desenvolvimento tenham guias de estilo que restrinjam a estrutura do programa muito além das regras impostas pelos compiladores. Os guias de estilo modernos abordam uma série de questões, como indentação, posicionamento de chaves, ordem das declarações, nomenclatura, comentários e restrições a recursos da linguagem considerados perigosos. As diretrizes de estilo tornam o código mais fácil de ler e podem reduzir alguns tipos de erros.

**Interfaces.** Uma interface com múltiplas implementações é outro exemplo de consistência. Uma vez que você entende uma implementação da interface, qualquer outra implementação se torna mais fácil de compreender, pois você já conhece os recursos que ela terá de fornecer.

**Padrões de projeto.** Os padrões de projeto são soluções amplamente aceitas para certos problemas comuns, como a abordagem model-view-controller para o design de interface do usuário. Se você puder usar um padrão de projeto existente para resolver o problema, a implementação avançará mais rapidamente, terá maior probabilidade de funcionar e o seu código ficará mais óbvio para os leitores. Os padrões de projeto são discutidos com mais detalhes na Seção 19.5.

**Invariantes.** Uma invariante é uma propriedade de uma variável ou estrutura que é sempre verdadeira. Por exemplo, uma estrutura de dados que armazena linhas de texto pode impor a invariante de que cada linha seja terminada por um caractere de quebra de linha. As invariantes reduzem o número de casos especiais que devem ser considerados no código e facilitam o raciocínio sobre o comportamento do sistema.

---

**Nota do Tradutor (N.T.):**

* *Design patterns*: traduzido como "Padrões de projeto", que é a nomenclatura acadêmica e de mercado padrão no Brasil.
* *Model-view-controller*: mantido no original em inglês (frequentemente abreviado como MVC), pois é a forma como o padrão arquitetural é universalmente chamado pelos desenvolvedores brasileiros.
* *Newline character*: traduzido para "caractere de quebra de linha", a forma mais natural e tecnicamente correta em português brasileiro para se referir a caracteres como `\n`.

## 17.2 Garantindo a consistência

A consistência é difícil de manter, especialmente quando muitas pessoas trabalham em um projeto por um longo tempo. Pessoas em um grupo podem não conhecer as convenções estabelecidas em outro grupo. Os novatos não conhecem as regras, então eles violam as convenções sem querer e criam novas convenções que entram em conflito com as já existentes. Aqui estão algumas dicas para estabelecer e manter a consistência:

**Documente.** Crie um documento que liste as convenções gerais mais importantes, como as diretrizes de estilo de código. Coloque o documento em um local onde os desenvolvedores provavelmente o verão, como um lugar de destaque na Wiki do projeto. Incentive as novas pessoas que entrarem no grupo a ler o documento e incentive as pessoas que já estão na equipe a revisá-lo de vez em quando. Vários guias de estilo de diversas organizações já foram publicados na Web; considere começar com um deles.

Para convenções mais localizadas, como invariantes, encontre um local apropriado no código para documentá-las. Se você não escrever as convenções, é improvável que outras pessoas as sigam.

**Imponha.** Mesmo com uma boa documentação, é difícil para os desenvolvedores lembrarem de todas as convenções. A melhor maneira de impor as convenções é escrever uma ferramenta que verifique as violações e garantir que o código não possa ser comitado no repositório a menos que passe pelo verificador. Verificadores automatizados funcionam muito bem para convenções sintáticas de baixo nível.

Um dos meus projetos recentes teve problemas com os caracteres de quebra de linha. Alguns desenvolvedores trabalhavam no Unix, onde as linhas são terminadas por *newlines*; outros trabalhavam no Windows, onde as linhas normalmente são terminadas por um *carriage-return* seguido por um *newline*. Se um desenvolvedor em um sistema fizesse uma pequena edição em um arquivo editado anteriormente no outro sistema, o editor às vezes substituiria todos os terminadores de linha por aqueles apropriados para aquele sistema. Isso dava a aparência de que todas as linhas do arquivo haviam sido modificadas, o que dificultava o rastreamento das mudanças significativas. Estabelecemos a convenção de que os arquivos deveriam conter apenas *newlines*, mas era difícil garantir que todas as ferramentas usadas por todos os desenvolvedores seguissem a convenção. Toda vez que um novo desenvolvedor entrava no projeto, enfrentávamos uma enxurrada de problemas com a terminação de linha enquanto esse desenvolvedor se ajustava à convenção.

Acabamos resolvendo esse problema escrevendo um pequeno script que era executado automaticamente antes de as alterações serem comitadas no repositório de código-fonte. O script verifica todos os arquivos que foram modificados e interrompe o *commit* se algum deles contiver *carriage returns*. O script também pode ser executado manualmente para reparar arquivos danificados, substituindo as sequências de *carriage-return/newline* por *newlines*. Isso eliminou instantaneamente os problemas e também ajudou a treinar os novos desenvolvedores.

As revisões de código (*code reviews*) oferecem outra oportunidade para impor as convenções e educar os novos desenvolvedores sobre elas. Quanto mais detalhistas forem os revisores de código, mais rapidamente todos na equipe aprenderão as convenções e mais limpo ficará o código.

**Em Roma...** A convenção mais importante de todas é que cada desenvolvedor deve seguir o velho ditado "Em Roma, faça como os romanos". Ao trabalhar em um novo arquivo, olhe ao redor para ver como o código existente está estruturado. Todas as variáveis e métodos públicos são declarados antes dos privados? Os métodos estão em ordem alfabética? As variáveis usam "*camel case*", como em `firstServerName`, ou "*snake case*", como em `first_server_name`? Quando você vir qualquer coisa que pareça ser uma convenção, siga-a. Ao tomar uma decisão de design, pergunte a si mesmo se é provável que uma decisão semelhante tenha sido tomada em outro lugar do projeto; em caso afirmativo, encontre um exemplo existente e use a mesma abordagem no seu novo código.

**Não mude as convenções existentes.** Resista ao impulso de "melhorar" as convenções atuais. **Ter uma "ideia melhor" não é desculpa suficiente para introduzir inconsistências.** Sua nova ideia pode de fato ser melhor, mas o valor da consistência sobre a inconsistência é quase sempre maior do que o valor de uma abordagem sobre a outra. Antes de introduzir um comportamento inconsistente, faça a si mesmo duas perguntas. Primeiro, você tem informações novas e significativas que justifiquem a sua abordagem e que não estavam disponíveis quando a antiga convenção foi estabelecida? Segundo, a nova abordagem é tão superior a ponto de valer a pena investir tempo para atualizar todos os usos antigos? Se a sua organização concordar que as respostas para ambas as perguntas são "sim", então vá em frente e faça a atualização; quando terminar, não deverá haver nenhum sinal da convenção antiga. No entanto, você ainda corre o risco de que outros desenvolvedores não conheçam a nova convenção, e por isso podem reintroduzir a abordagem antiga no futuro. No geral, reconsiderar as convenções estabelecidas raramente é um bom uso do tempo do desenvolvedor.

---

**Notas do Tradutor (N.T.):**

* **"When in Rome..."**: Referência ao ditado inglês *"When in Rome, do as the Romans do"*, que foi traduzido para o seu equivalente direto em português ("Em Roma, faça como os romanos"), significando que deve-se adaptar aos costumes e regras do ambiente em que se está.
* **Termos técnicos**: Optou-se por manter expressões consagradas do ecossistema de desenvolvimento no Brasil em inglês (como *commit*, *newlines*, *carriage-return*, *code reviews*, *camel case* e *snake case*), adicionando itálico nas primeiras menções para fluidez, já que a tradução literal desses jargões não é usual no mercado brasileiro de software.

## 17.3 Indo longe demais

Consistência significa não apenas que coisas semelhantes devem ser feitas de maneiras semelhantes, mas também que coisas distintas devem ser feitas de maneiras diferentes. Se você for excessivamente rigoroso com a consistência e tentar forçar coisas distintas em uma mesma abordagem, como usar o mesmo nome de variável para coisas que são de fato diferentes ou aplicar um padrão de projeto existente em uma tarefa que não se encaixa nele, você acabará gerando complexidade e confusão. A consistência só oferece benefícios quando os desenvolvedores têm a confiança de que “se algo se parece com um x, então realmente é um x”.

## 17.4 Conclusão

A consistência é outro exemplo da mentalidade de investimento. Exigirá um pouco de trabalho extra garantir essa consistência: trabalho para definir convenções, trabalho para criar verificadores automatizados, trabalho para buscar situações semelhantes a fim de replicá-las em novos códigos e trabalho durante as revisões de código para educar a equipe. O retorno desse investimento é que o seu código ficará mais óbvio. Os desenvolvedores conseguirão entender o comportamento do código de maneira mais rápida e precisa, e isso permitirá que eles trabalhem com mais agilidade e com menos bugs.
