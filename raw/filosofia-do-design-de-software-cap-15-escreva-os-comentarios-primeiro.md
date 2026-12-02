# Capítulo 15 — Escreva os Comentários Primeiro

*(Use os Comentários Como Parte do Processo de Design)*

Muitos desenvolvedores deixam para escrever a documentação apenas no final do processo de desenvolvimento, depois que a codificação e os testes de unidade estão concluídos. Essa é uma das maneiras mais garantidas de se produzir uma documentação de baixa qualidade. O melhor momento para escrever os comentários é no início do processo, à medida que você escreve o código. Escrever os comentários primeiro faz com que a documentação se torne parte do processo de design. Isso não apenas produz uma documentação melhor, como também resulta em designs superiores e torna o processo de redigir a documentação mais agradável.

> **N.T.:** O termo "design" foi mantido em inglês, pois é a nomenclatura padrão e consagrada no vocabulário técnico de desenvolvimento de software no Brasil para se referir à concepção, estrutura e arquitetura de um sistema.

## 15.1 Comentários adiados são comentários ruins

Quase todos os desenvolvedores que já conheci adiam a escrita de comentários. Quando questionados sobre por que não escrevem a documentação mais cedo, eles dizem que o código ainda está mudando. Se escreverem a documentação cedo, dizem eles, terão que reescrevê-la quando o código mudar; é melhor esperar até que o código se estabilize. No entanto, suspeito que também haja outro motivo: eles veem a documentação como um trabalho maçante; assim, adiam isso o máximo possível.

Infelizmente, essa abordagem tem várias consequências negativas. Primeiro, adiar a documentação muitas vezes significa que ela nunca chega a ser escrita. Uma vez que você começa a adiar, é fácil adiar um pouco mais; afinal, o código estará ainda mais estável em mais algumas semanas. Quando o código indiscutivelmente se estabiliza, há uma grande quantidade dele, o que significa que a tarefa de escrever a documentação se tornou enorme e ainda menos atraente. Nunca há um momento conveniente para parar por alguns dias e preencher todos os comentários que faltam, e é fácil racionalizar que a melhor coisa para o projeto é seguir em frente e corrigir bugs ou desenvolver a próxima nova funcionalidade. Isso criará ainda mais código não documentado.

Mesmo que você tenha a autodisciplina para voltar e escrever os comentários (e não se engane: você provavelmente não tem), os comentários não serão muito bons. A essa altura do processo, você já se desconectou mentalmente. Na sua cabeça, esse trecho de código está pronto; você está ansioso para passar para o seu próximo projeto. Você sabe que escrever comentários é a coisa certa a se fazer, mas não tem graça nenhuma. Você só quer se livrar disso o mais rápido possível. Assim, você dá uma passada rápida pelo código, adicionando comentários apenas o suficiente para parecer aceitável. A essa altura, já faz um tempo desde que você projetou o código, então suas memórias do processo de design estão ficando confusas. Você olha para o código enquanto escreve os comentários, de modo que os comentários apenas repetem o código. Mesmo se você tentar reconstruir as ideias de design que não são óbvias pelo código, haverá coisas das quais você não vai se lembrar. Dessa forma, faltam aos comentários algumas das informações mais importantes que eles deveriam descrever.

## 15.2 Escreva os comentários primeiro

Eu uso uma abordagem diferente para escrever comentários, onde os escrevo logo no início:

- Para uma nova classe, começo escrevendo o comentário de interface da classe.
- Em seguida, escrevo os comentários de interface e as assinaturas para os métodos públicos mais importantes, mas deixo os corpos dos métodos vazios.
- Faço algumas iterações sobre esses comentários até sentir que a estrutura básica parece adequada.
- Neste ponto, escrevo as declarações e os comentários para as variáveis de instância mais importantes da classe.
- Por fim, preencho os corpos dos métodos, adicionando comentários de implementação conforme a necessidade.
- Enquanto escrevo os corpos dos métodos, geralmente descubro a necessidade de métodos e variáveis de instância adicionais. Para cada novo método, escrevo o comentário de interface antes do corpo do método; para variáveis de instância, preencho o comentário ao mesmo tempo em que escrevo a declaração da variável.

Quando o código está finalizado, os comentários também estão. Nunca há um acúmulo de comentários não escritos.

A abordagem de focar nos comentários primeiro tem três benefícios. Primeiro, ela produz comentários melhores. Se você escrever os comentários enquanto está projetando a classe, as principais questões de design estarão frescas na sua mente, então é fácil registrá-las. É melhor escrever o comentário de interface para cada método antes do seu corpo, para que você possa focar na abstração e na interface do método sem se distrair com a sua implementação. Durante o processo de codificação e testes, você notará e corrigirá problemas com os comentários. Como resultado, os comentários melhoram ao longo do desenvolvimento.

## 15.3 Comentários são uma ferramenta de design

O segundo, e mais importante, benefício de escrever os comentários no início é que isso melhora o design do sistema. Comentários fornecem a única maneira de capturar totalmente as abstrações, e boas abstrações são fundamentais para um bom design de sistema. Se você escrever comentários descrevendo as abstrações no início, poderá revisá-los e ajustá-los antes de escrever o código de implementação. Para escrever um bom comentário, você deve identificar a essência de uma variável ou trecho de código: quais são os aspectos mais importantes dessa coisa? É importante fazer isso no início do processo de design; caso contrário, você estará apenas escrevendo código no improviso.

Comentários funcionam como um canário na mina de carvão da complexidade. Se um método ou variável exige um comentário longo, isso é um sinal de alerta de que você não tem uma boa abstração. Lembre-se do Capítulo 4 que as classes devem ser profundas: as melhores classes têm interfaces muito simples, mas implementam funções poderosas. A melhor maneira de julgar a complexidade de uma interface é pelos comentários que a descrevem. Se o comentário de interface para um método fornece todas as informações necessárias para usá-lo e também é curto e simples, isso indica que o método tem uma interface simples. Por outro lado, se não houver como descrever um método completamente sem um comentário longo e complicado, então o método possui uma interface complexa. Você pode comparar o comentário da interface de um método com sua implementação para ter uma ideia da profundidade do método: se o comentário da interface precisa descrever todos os principais recursos da implementação, então o método é raso. A mesma ideia se aplica a variáveis: se for necessário um comentário longo para descrever completamente uma variável, esse é um sinal de alerta sugerindo que você pode não ter escolhido a decomposição adequada da variável. No geral, o ato de escrever comentários permite avaliar suas decisões de design logo no início, para que você possa descobrir e corrigir problemas.

> ### 🚩 Sinal de Alerta: Difícil de Descrever 🚩
>
> O comentário que descreve um método ou variável deve ser simples e, ao mesmo tempo, completo. Se você achar difícil escrever esse tipo de comentário, isso é um indicador de que pode haver um problema com o design daquilo que você está descrevendo.

Obviamente, os comentários só são um bom indicador de complexidade se forem completos e claros. Se você escrever um comentário de interface de método que não forneça todas as informações necessárias para invocá-lo, ou um que seja tão enigmático que fique difícil de entender, então esse comentário não servirá como uma boa medida da profundidade do método.

---

**Notas do Tradutor (N.T.):**

- **No improviso (*hacking code*):** O termo original "hacking code" foi adaptado para "escrevendo código no improviso", pois refere-se à prática de programar de forma desestruturada, por tentativa e erro, sem o devido planejamento arquitetural.
- **Canário na mina de carvão (*canary in the coal mine*):** Mantida a tradução literal por ser uma metáfora já compreendida no Brasil, originada da prática antiga de mineradores que usavam canários para detectar gases tóxicos antes que estes afetassem os humanos (servindo como um aviso prévio de perigo).

## 15.4 Comentários antecipados são comentários divertidos

O terceiro e último benefício de escrever comentários cedo é que isso torna a prática de comentar muito mais divertida. Para mim, uma das partes mais prazerosas da programação é a fase inicial de design de uma nova classe, onde começo a dar corpo às abstrações e à estrutura dessa classe. A maior parte dos meus comentários é escrita durante essa etapa, e eles são a maneira que encontrei de registrar e testar a qualidade das minhas decisões de design. Eu busco o design que possa ser expresso de forma completa e clara com o menor número possível de palavras. Quanto mais simples forem os comentários, melhor eu me sinto em relação ao meu design; portanto, chegar a comentários simples é um verdadeiro motivo de orgulho. Se você está programando de maneira estratégica, onde o seu objetivo principal é ter um excelente design em vez de apenas escrever um código que funcione, então escrever comentários deve ser divertido, já que é assim que você consegue identificar os melhores designs.

## 15.5 Comentar cedo custa caro?

Agora vamos revisitar o argumento a favor de adiar os comentários, que é o de evitar o custo de refazê-los à medida que o código evolui. Um simples cálculo de padaria mostrará que isso não economiza muito. Primeiro, estime a fração total do tempo de desenvolvimento que você gasta digitando código e comentários juntos, incluindo o tempo para revisá-los; é improvável que isso represente mais do que cerca de 10% de todo o tempo de desenvolvimento. Mesmo que metade do total das suas linhas de código sejam comentários, escrevê-los provavelmente não representa mais do que cerca de 5% do seu tempo total de desenvolvimento. Adiar os comentários para o final economizará apenas uma fração disso, o que não é muita coisa.

Escrever os comentários primeiro significará que as abstrações estarão mais estáveis antes de você começar a escrever o código. Isso provavelmente economizará tempo durante a programação. Em contrapartida, se você escrever o código primeiro, as abstrações provavelmente evoluirão enquanto você programa, o que exigirá mais revisões de código do que a abordagem de focar primeiro nos comentários. Quando você considera todos esses fatores, é possível que, no geral, seja mais rápido escrever os comentários primeiro.

---

**Nota do Tradutor (N.T.):**

- **"Cálculo de padaria":** Expressão adaptada da original *"back-of-the-envelope calculation"*, que em inglês descreve uma estimativa matemática rápida, informal e aproximada, feita em qualquer pedaço de papel disponível (como as costas de um envelope). No Brasil, usamos coloquialmente "conta/cálculo de padaria" para transmitir exatamente o mesmo sentido prático e imediato.

## 15.6 Conclusão

Se você nunca tentou escrever os comentários primeiro, faça um teste. Insista o tempo suficiente para se acostumar. Depois, reflita sobre como isso afeta a qualidade dos seus comentários, a qualidade do seu design e a sua satisfação geral com o desenvolvimento de software. Após experimentar isso por um tempo, me diga se a sua experiência coincide com a minha, e por que sim ou por que não.
