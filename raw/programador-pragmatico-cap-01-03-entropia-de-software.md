# Tópico 3

## Entropia de Software

Embora o desenvolvimento de software seja imune a quase todas as leis da física, o aumento inexorável da entropia nos atinge em cheio. Entropia é um termo da física que se refere à quantidade de "desordem" em um sistema. Infelizmente, as leis da termodinâmica garantem que a entropia no universo tenda a um grau máximo. Quando a desordem aumenta no software, chamamos isso de "apodrecimento de software" (*software rot*). Algumas pessoas podem chamá-lo pelo termo mais otimista, "dívida técnica", com a noção implícita de que pagarão isso de volta algum dia. Provavelmente não vão.

Qualquer que seja o nome, no entanto, tanto a dívida quanto o apodrecimento podem se espalhar incontrolavelmente.

Existem muitos fatores que podem contribuir para o apodrecimento do software. O mais importante parece ser a psicologia, ou cultura, em ação em um projeto. Mesmo se você for uma equipe de uma pessoa só, a psicologia do seu projeto pode ser uma coisa muito delicada. Apesar dos melhores planos e das melhores pessoas, um projeto ainda pode experimentar ruína e decadência durante sua vida útil. No entanto, há outros projetos que, apesar de enormes dificuldades e contratempos constantes, lutam com sucesso contra a tendência da natureza em direção à desordem e conseguem se sair muito bem.

O que faz a diferença?

Nos centros das cidades, alguns prédios são bonitos e limpos, enquanto outros são carcaças apodrecidas. Por quê? Pesquisadores no campo do crime e da decadência urbana descobriram um mecanismo de gatilho fascinante, um que transforma muito rapidamente um prédio limpo, intacto e habitado em uma ruína destruída e abandonada. [5]

Uma janela quebrada.

Uma única janela quebrada, deixada sem conserto por um período de tempo substancial, instiga nos habitantes do prédio um senso de abandono — a sensação de que as autoridades não se importam com o local. Então, outra janela é quebrada. As pessoas começam a jogar lixo. Piche e grafite aparecem. Danos estruturais graves começam. Em um espaço de tempo relativamente curto, o prédio fica danificado além do desejo do proprietário de consertá-lo, e o senso de abandono se torna realidade.

Por que isso faria diferença? Psicólogos fizeram estudos [6] que mostram que a desesperança pode ser contagiosa. Pense no vírus da gripe em locais fechados. Ignorar uma situação claramente quebrada reforça a ideia de que talvez nada possa ser consertado, que ninguém se importa, que tudo está fadado ao fracasso; todos pensamentos negativos que podem se espalhar entre os membros da equipe, criando uma espiral viciosa.

> **Dica 5: Não Conviva com Janelas Quebradas**
>
> Não deixe "janelas quebradas" (designs ruins, decisões erradas ou código mal escrito) sem conserto. Conserte cada uma assim que for descoberta. Se não houver tempo suficiente para consertar adequadamente, então feche-a com tapumes (*board it up*). Talvez você possa comentar o código problemático, exibir uma mensagem de "Não Implementado" ou substituir por dados fictícios (*dummy data*). Tome alguma providência para evitar danos maiores e para mostrar que você está no controle da situação.

Vimos sistemas limpos e funcionais se deteriorarem muito rapidamente assim que as janelas começam a quebrar. Existem outros fatores que podem contribuir para o apodrecimento do software, e abordaremos alguns deles em outro momento, mas a negligência acelera o apodrecimento mais rápido do que qualquer outro fator.

Você pode estar pensando que ninguém tem tempo para sair limpando todos os cacos de vidro de um projeto. Se for assim, é melhor você se planejar para arrumar uma caçamba de lixo ou se mudar para outro bairro. Não deixe a entropia vencer.

### Primeiro, Não Cause Danos

O Andy teve uma vez um conhecido que era obscenamente rico. A casa dele era imaculada, cheia de antiguidades de valor inestimável, objetos de arte e assim por diante. Um dia, uma tapeçaria que estava pendurada perto demais de uma lareira pegou fogo. O corpo de bombeiros correu para salvar o dia — e a casa dele. Mas antes de arrastarem suas mangueiras grandes e sujas para dentro de casa, eles pararam — com o fogo em chamas — para desenrolar um tapete entre a porta da frente e a origem do incêndio.

Eles não queriam sujar o carpete.

Isso soa bem extremo. Certamente a principal prioridade do corpo de bombeiros é apagar o incêndio, que se dane o dano colateral. Mas eles claramente haviam avaliado a situação, estavam confiantes em sua capacidade de controlar o fogo e tomaram o cuidado de não causar danos desnecessários à propriedade. É assim que deve ser com o software: não cause danos colaterais só porque há uma crise de algum tipo. Uma janela quebrada já é demais.

Uma janela quebrada — um trecho de código mal projetado, uma decisão de gestão ruim com a qual a equipe deve conviver durante a duração do projeto — é tudo o que basta para iniciar o declínio. Se você se encontrar trabalhando em um projeto com várias janelas quebradas, é muito fácil escorregar para a mentalidade de "Todo o resto desse código é uma porcaria, vou apenas seguir a maré". Não importa se o projeto esteve bem até este ponto. No experimento original que levou à "Teoria das Janelas Quebradas", um carro abandonado ficou intocado por uma semana. Mas assim que uma única janela foi quebrada, o carro foi depenado e virado de cabeça para baixo em poucas horas.

Pela mesma lógica, se você estiver em um projeto onde o código é impecavelmente lindo — escrito de forma limpa, bem projetado e elegante — você provavelmente terá um cuidado extra para não estragá-lo, assim como os bombeiros. Mesmo que haja um incêndio acontecendo (prazo apertado, data de lançamento, demonstração em feira de negócios, etc.), você não vai querer ser o primeiro a fazer bagunça e causar danos adicionais.

Apenas diga a si mesmo: "Sem janelas quebradas."

### Seções Relacionadas Incluem

* Tópico 10, *Ortogonalidade*
* Tópico 40, *Refatoração*
* Tópico 44, *Nomeando as Coisas*

### Desafios

* Ajude a fortalecer sua equipe inspecionando a vizinhança do seu projeto. Escolha duas ou três janelas quebradas e discuta com seus colegas quais são os problemas e o que poderia ser feito para consertá-los.
* Você consegue perceber quando uma janela é quebrada pela primeira vez? Qual é a sua reação? Se foi o resultado da decisão de outra pessoa, ou de um decreto da gerência, o que você pode fazer a respeito?

### Notas do Tradutor (N.T.)

1. **Apodrecimento de software (*Software rot*):** Termo comum no meio técnico, muitas vezes também tratado como parte da "dívida técnica", referindo-se à degradação gradativa e perda de qualidade e manutenibilidade do código-fonte.
2. **Feche-a com tapumes (*Board it up*):** A expressão faz uma analogia direta à prática de pregar tábuas de madeira nas janelas e portas de casas abandonadas nos EUA para evitar invasões ou mais vandalismo. No contexto de software, refere-se a isolar a parte ruim ou incompleta do código para que não prejudique o restante do sistema.
