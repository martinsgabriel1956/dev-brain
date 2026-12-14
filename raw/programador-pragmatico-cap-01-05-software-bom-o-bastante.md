# Tópico 5

## Software Bom o Bastante

> *Buscando o melhor, muitas vezes estragamos o que está bom.*
>
> — *Shakespeare, Rei Lear 1.4*

Há uma piada (meio) velha sobre uma empresa que faz um pedido de 100.000 CIs (circuitos integrados) a um fabricante japonês. Parte da especificação era a taxa de defeito: um chip em 10.000. Algumas semanas depois, o pedido chegou: uma caixa grande contendo milhares de CIs e uma pequena contendo apenas dez. Anexada à caixa pequena havia uma etiqueta que dizia: "Estes são os defeituosos."

Se ao menos tivéssemos esse tipo de controle sobre a qualidade. Mas o mundo real simplesmente não nos permite produzir muita coisa que seja verdadeiramente perfeita, especialmente no caso de softwares sem bugs. O tempo, a tecnologia e o temperamento conspiram contra nós.

No entanto, isso não precisa ser frustrante. Como Ed Yourdon descreveu em um artigo na *IEEE Software*, *When good-enough software is best* [You95] (Quando o software bom o bastante é a melhor opção), você pode se disciplinar a escrever um software que seja bom o bastante — bom o bastante para os seus usuários, para os futuros mantenedores e para a sua própria paz de espírito. Você descobrirá que é mais produtivo e que seus usuários ficam mais felizes. E você pode muito bem descobrir que seus programas são, na verdade, melhores por causa do seu período de incubação mais curto.

Antes de prosseguirmos, precisamos qualificar o que estamos prestes a dizer. A expressão "bom o bastante" não implica em um código desleixado ou mal produzido. Todos os sistemas devem atender aos requisitos de seus usuários para serem bem-sucedidos e cumprir com os padrões básicos de desempenho, privacidade e segurança. Estamos simplesmente defendendo que os usuários tenham a oportunidade de participar do processo de decidir quando o que você produziu é bom o bastante para as necessidades deles.

### Envolva Seus Usuários nas Concessões

Normalmente, você está escrevendo software para outras pessoas. Com frequência, você se lembrará de descobrir o que elas querem.[8] Mas você já perguntou a elas *quão bom* elas querem que o software seja? Às vezes, não haverá escolha. Se você estiver trabalhando em marca-passos, em um piloto automático ou em uma biblioteca de baixo nível que será amplamente disseminada, os requisitos serão mais rigorosos e suas opções mais limitadas.

No entanto, se você estiver trabalhando em um produto totalmente novo, terá restrições diferentes. O pessoal do marketing terá promessas a cumprir, os usuários finais podem ter feito planos com base em um cronograma de entrega, e a sua empresa certamente terá restrições de fluxo de caixa. Seria antiprofissional ignorar os requisitos desses usuários simplesmente para adicionar novos recursos ao programa ou para polir o código só mais uma vez. Não estamos fazendo apologia ao pânico: é igualmente antiprofissional prometer prazos impossíveis e cortar caminhos básicos de engenharia para cumprir um prazo.

O escopo e a qualidade do sistema que você produz devem ser discutidos como parte dos requisitos desse sistema.

> **Dica 8: Faça da Qualidade uma Questão de Requisitos**

Muitas vezes, você estará em situações que envolvem concessões (*trade-offs*). Surpreendentemente, muitos usuários prefeririam usar um software com algumas arestas soltas hoje do que esperar um ano pela versão reluzente e cheia de firulas (e, na verdade, o que eles precisarão daqui a um ano pode ser completamente diferente de qualquer maneira). Muitos departamentos de TI com orçamentos apertados concordariam. Um ótimo software hoje é muitas vezes preferível à fantasia do software perfeito amanhã. Se você der aos seus usuários algo com que brincar logo no início, o feedback deles frequentemente o levará a uma solução final melhor (veja o Tópico 12, *Balas Traçantes*).

### Saiba a Hora de Parar

De certa forma, programar é como pintar. Você começa com uma tela em branco e certas matérias-primas básicas. Você usa uma combinação de ciência, arte e ofício para determinar o que fazer com elas. Você esboça uma forma geral, pinta o ambiente de fundo e, em seguida, preenche os detalhes. Você recua constantemente com um olhar crítico para avaliar o que fez. De vez em quando, você jogará uma tela fora e começará de novo.

Mas os artistas lhe dirão que todo o trabalho duro é arruinado se você não souber a hora de parar. Se você adicionar camada sobre camada, detalhe sobre detalhe, a pintura se perde na tinta.

Não estrague um programa perfeitamente bom com excessos de enfeites e refinamentos. Siga em frente e deixe seu código se sustentar por si só por um tempo. Ele pode não estar perfeito. Não se preocupe: ele nunca poderia ser perfeito. (No Capítulo 7, *Enquanto Você Está Codificando*, discutiremos filosofias para o desenvolvimento de código em um mundo imperfeito.)

### Seções Relacionadas Incluem

* Tópico 45, *O Poço dos Requisitos*
* Tópico 46, *Resolvendo Quebra-Cabeças Impossíveis*

### Desafios

* Observe as ferramentas de software e os sistemas operacionais que você usa regularmente. Você consegue encontrar alguma evidência de que essas organizações e/ou desenvolvedores se sentem confortáveis em lançar softwares que sabem não ser perfeitos? Como usuário, você prefere (1) esperar que eles removam todos os bugs, (2) ter um software complexo e aceitar alguns bugs, ou (3) optar por um software mais simples com menos defeitos?
* Considere o efeito da modularização na entrega de software. Levará mais ou menos tempo para fazer com que um bloco monolítico de software fortemente acoplado atinja a qualidade exigida em comparação com um sistema projetado como módulos fracamente acoplados ou microsserviços? Quais são as vantagens e desvantagens de cada abordagem?
* Você consegue pensar em softwares populares que sofrem de *inchaço de recursos* (*feature bloat*)? Ou seja, softwares que contêm muito mais recursos do que você jamais usaria, onde cada recurso introduz mais oportunidades para bugs e vulnerabilidades de segurança, além de tornar os recursos que você *realmente* usa mais difíceis de encontrar e gerenciar. Você corre o risco de cair nessa armadilha?

### Notas do Tradutor (N.T.)

1. **Trade-off:** Termo amplamente utilizado na área de TI no Brasil para descrever situações de compromisso ou escolha onde se perde de um lado para ganhar do outro. Traduzido contextualizadamente como "concessões", mas a compreensão pelo leitor brasileiro geralmente engloba o jargão em inglês.
2. **Bells-and-whistles:** Expressão idiomática traduzida como "cheia de firulas", que remete a recursos extras, muitas vezes desnecessários, adicionados apenas para impressionar.
3. **Feature bloat:** O termo técnico "feature bloat" (ou "software bloat") descreve quando um programa fica pesado e confuso por excesso de funcionalidades. Traduzido como "inchaço de recursos", mantendo a semântica original adotada por desenvolvedores brasileiros.
