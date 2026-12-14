# Como uma LLM funciona por dentro: tokens, embeddings, Transformer, treinamento e modelos open source

Uma frase entra, bilhões de operações matemáticas acontece e, em menos de um segundo, sai a próxima palavra. Tudo isso é álgebra linear aplicada em escala. Isso é o que uma LLM faz, e hoje eu vou te mostrar como ela funciona por dentro.

## O que são parâmetros

Na base, uma LLM é um modelo de linguagem, e para ser considerado uma LLM precisa ter bilhões ou até trilhões de parâmetros. Mas o que são parâmetros? Cada parâmetro é um número, um valor decimal que foi ajustado durante o treinamento, e esse conjunto grande de números é o que define o comportamento do modelo.

Pensa como se fosse um botão de rádio: cada parâmetro é um ajuste minúsculo que influencia como o modelo responde. E quando você tem centenas de bilhões desses ajustes trabalhando juntos, o resultado é o que já conhecemos: o modelo consegue escrever código, textos, traduzir idiomas e até, entre aspas, raciocinar sobre problemas. Mas, para chegar nesses números, tem um processo longo.

## Tokenização

Tudo começa com a pergunta: como transformar texto em algo que um computador consiga entender? O computador não entende texto, só números. É como traduzir um livro para outra língua: antes de processar qualquer coisa, você precisa fazer a conversão.

Então, a primeira coisa que acontece é quebrar o texto em pedaços menores, e cada pedaço recebe um ID numérico. Esse processo se chama tokenização, e nem sempre um token é uma palavra inteira. A palavra "programar", por exemplo, pode ser dividida em dois tokens: "program" e "ar". Isso acontece porque o tokenizador aprende os padrões mais comuns do texto durante o treinamento, e ele é, entre aspas, inteligente suficiente, porque palavras como "programa", "programar" e "programação" compartilham o mesmo radical. Então o modelo já aprende que esses tokens estão relacionados.

E, no final, cada token vira um número inteiro. O vocabulário do modelo pode ter entre 30 e 100.000 1 tokens diferentes. É como se fosse um dicionário gigante em que cada pedaço de texto tem o seu código único. Mas o número inteiro por si só não carrega o significado: o número 4520 não diz nada sobre o que ele significa. Para isso, precisamos de algo um pouco mais sofisticado.

## Embeddings

Imagina um espaço tridimensional onde cada palavra é um ponto. Palavras com significados parecidos ficam perto uma da outra. O exemplo clássico é: rei e rainha ficam perto, gato e cachorro também, JavaScript e Python ficam em outro grupo.

Para isso funcionar, cada token é transformado num vetor, que é uma lista de números, e, no caso das LLMs, cada vetor tem centenas ou milhares de dimensões. Essas representações se chamam embeddings, que são basicamente coordenadas de significado. Cada número do vetor representa uma dimensão de significado, e quando dois vetores são parecidos, significa que as palavras têm significados próximos.

Mas o mais interessante aqui é que as relações entre as palavras viram direções nesse espaço. De novo, com exemplo clássico: pega o vetor de rei, subtrai o vetor de homem e soma o vetor de mulher, e o resultado cai bem perto do vetor de rainha. O modelo não foi programado para isso necessariamente; ele aprendeu essas relações sozinho, apenas lendo textos. E é por isso que embeddings funciona tão bem: eles transformam significado em geometria.

## O Transformer e o mecanismo de atenção

Agora que o texto virou vetores com significado, esses vetores vão precisar ser processados, e é aqui que entra a arquitetura que revolucionou a inteligência artificial nos últimos anos.

Em 2017, pesquisadores do Google publicaram paper chamado "Attention Is All You Need". Esse paper apresentou a arquitetura de Transformer e mudou a área inteira. Antes dele, os modelos de linguagem usavam redes recorrentes, que são as RNNs, que são recurrent neural networks. Elas processavam texto uma palavra por vez, em sequência, e ela era bem lenta e tinha dificuldade com textos longos, porque elas tendiam a esquecer o começo.

E o Transformer resolveu isso propondo processar todas as palavras ao mesmo tempo, em paralelo. E o mais importante é que cada palavra consegue, entre aspas, olhar para todas as outras palavras da frase, não importa a distância. Mas como isso funciona na prática? O segredo tá no mecanismo de atenção.

Nessa frase, "o gato que mora na casa do vizinho dormiu no sofá", quando o modelo processa a palavra "dormiu", ele precisa entender quem dormiu, e a resposta é "gato", que tá lá no começo da frase, separado por sete palavras. O mecanismo de self attention resolve exatamente isso. Cada palavra faz três perguntas: a query representa "o que eu tô procurando", a key responde "o que tem a oferecer" e o value carrega "qual informação eu passo adiante".

O modelo calcula a similaridade entre a query e a key de cada outra palavra. É um produto escalar, então basicamente multiplica os vetores e soma: quanto mais parecidos, maior resultado. A key de "gato" se encaixa bem com a query de "dormiu", então o score vai ser alto. Mas a key de "casa", por exemplo, não tem muita relação, então o score vai ser baixo. Depois, os scores passam por uma função chamada softmax, que transforma tudo em probabilidades que somam um no final, que aí vai gerar uma média ponderada dos values. Então o output de "dormiu" agora carrega muita informação de "gato", mas pouca de "casa".

E é assim que o Transformer entende contexto. Não importa se as palavras estão perto ou longe, o mecanismo de atenção conecta as que são relevantes. E o modelo não precisa fazer isso de uma vez só: ele tem múltiplas cabeças de atenção rodando em paralelo. Cada cabeça aprende a focar em aspectos diferentes; por exemplo, uma pode focar em relações gramaticais e a outra em relações semânticas. Com oito ou mais cabeças, o modelo constrói entendimento muito mais rico do texto. Mas a atenção sozinha não vai bastar. Depois dela, os dados precisam passar por mais uma etapa.

## Feed forward e as camadas empilhadas

Depois do self attention, os dados passam por uma rede feed forward. É uma rede neural densa, duas camadas com uma ativação no meio. Pensa assim: se o self attention é uma reunião onde todo mundo troca informação, o feed forward é o momento em que cada pessoa volta pra mesa e processa o que ouviu. É aqui que o modelo refina e transforma o que aprendeu da atenção.

E, no Transformer, essas duas operações se repetem dezenas ou centenas de vezes. O GPT, na versão 3, tem 96 camadas empilhadas. Cada camada refina mais a representação do texto. Na primeira camada, o modelo reconhece padrões simples, como gramática e estrutura, e lá pelo meio ele começa a entender conceitos mais abstratos, e nas camadas finais ele tá montando já as ideias complexas.

## Pré-treinamento e backpropagation

Agora que você entende arquitetura, a pergunta é: como esses bilhões ou trilhões de parâmetros chegam nos valores certos? Treinar uma LLM é basicamente um jogo de adivinhação em uma escala gigantesca. O modelo vai receber bilhões de textos da internet, livros, artigos, código, e vai tentar aprender uma tarefa simples, que é prever a próxima palavra. Na frase "O céu está a três pontos", o modelo tenta prever o que vem depois.

No começo, as previsões vão ser ruins, totalmente aleatórias, mas, conforme cada exemplo mostrado, o modelo vai ajustando seus parâmetros pouco a pouco na direção certa. Esse é o processo de backpropagation, que é a propagação reversa do erro. O modelo faz uma previsão, compara com a resposta certa e calcula o erro, e aí esse erro volta por todas as camadas, e cada parâmetro ajustado um pouco na direção que diminui o erro.

É como se fosse uma pessoa aprendendo a cozinhar: cada prato que sai ruim, ela vai ajustando a receita, mais sal, menos tempo no forno, e depois de milhares de pratos ela acerta naturalmente. E esse processo acontece com trilhões de tokens. O modelo lê basicamente uma fatia gigantesca da internet. É por isso que treinar uma LLM grande custa vários milhões de dólares em computação.

E, depois desse pré-treinamento, o modelo sabe prever a próxima palavra muito bem, mas ele ainda vai ter um problema: ele é bom em completar texto, mas não em seguir instruções.

## Fine-tuning

Depois do pré-treinamento, o modelo fica muito bom em texto, mas funciona como se fosse um autocomplete gourmetizado. Se você perguntar "qual a capital da França?", ele pode continuar com "qual a capital da Alemanha?" em vez de responder "Paris". E, para resolver isso, entra o fine-tuning, que é o ajuste fino.

A ideia é pegar o modelo pré-treinado e treinar ele de novo, mas agora com dataset bem menor e bem mais específico. Em vez de um texto aleatório da internet, o modelo recebe pares de instrução e resposta. Por exemplo, a instrução "resuma esse texto" vai ser seguida de um bom resumo; "traduza para inglês" vai ser seguida da tradução correta; "escreva um código que faz X" vai ser seguida do código correto.

Com poucos milhares de exemplos de alta qualidade, o modelo vai conseguir aprender o formato de como responder perguntas, seguir instruções e ser útil pros usuários. Os parâmetros são os mesmos bilhões de antes, mas agora eles estão alinhados para um comportamento mais útil. É como se fosse um pianista que sabe tocar vários estilos, mas depois faz um curso mais intensivo para se especializar em um estilo.

Mas ainda tem um outro problema: o modelo pode gerar respostas úteis, mas também pode gerar conteúdo tóxico ou alucinar informações. Para alinhar o modelo com que a gente espera, entra uma outra técnica.

## RLHF

Imagina que o modelo saiba responder perguntas, mas de vez em quando dá uma resposta perigosa ou tóxica. Como você ensina a ele o que é uma boa resposta sem ter que programar milhares de regras? A solução é deixar humanos avaliarem. Esse processo se chama RLHF, que é reinforcement learning from human feedback, ou aprendizado por reforço com feedback humano.

O processo funciona em etapas. Primeiro, o modelo gera várias respostas pra mesma pergunta. Depois, avaliadores humanos rankeiam essas respostas: qual é a mais útil, qual é a mais precisa e qual é a mais segura. Com esses ranks, treina um segundo modelo, chamado reward model, que é o modelo de recompensa. Ele aprende a prever qual resposta [um] humano preferiria.

E aí entra o reforço: a LLM principal gera respostas, o reward model dá uma nota e a LLM ajusta seus parâmetros para maximizar essa nota. É como um aluno que tem um professor particular corrigindo cada resposta. É isso que faz a diferença entre o modelo que apenas completa texto e um assistente que conversa de forma útil e segura.

## Inferência, temperatura e geração autorregressiva

Agora que você entende como o modelo é treinado, vamos ver o que acontece quando você manda uma mensagem. Quando você manda "explique recursão" pro ChatGPT, o texto é tokenizado, vira embeddings e passa por todas as camadas do Transformer. No final da última camada, o modelo produz uma distribuição de probabilidade sobre todo o vocabulário: cada token possível recebe uma probabilidade de ser o próximo.

Você provavelmente já deve ter reparado que, se mandar a mesma pergunta duas vezes, a resposta é muito provavelmente diferente. Às vezes é mais direta ou seca e às vezes é mais criativa. Isso acontece por causa da forma como o modelo escolhe a próxima palavra. Existe um parâmetro que controla essa aleatoriedade, que chama temperature. Com temperatura zero, o modelo sempre escolhe a palavra mais provável; o resultado é previsível e repetitivo. Com a temperatura alta, as probabilidades ficam mais distribuídas e o modelo faz escolhas mais criativas e também mais imprevisíveis. E isso é intencional: a temperatura permite controlar o equilíbrio entre precisão e criatividade.

E esse processo é autorregressivo: o modelo gera uma palavra, adiciona ela ao input e roda tudo de novo para gerar a próxima, uma palavra de cada vez, até decidir que a resposta tá completa. Cada palavra gerada é alimentada de volta. É por isso que LLMs conseguem gerar textos longos e coerentes, porque cada nova palavra leva em consideração tudo que veio antes.

## Alucinação

Mas essa mesma capacidade de gerar textos convincentes esconde risco. O modelo às vezes gera informações que parecem corretas, com total confiança, mas que são completamente inventadas. Ele pode usar uma biblioteca em Python que não existe ou dar um dado estatístico errado, por exemplo. Isso se chama alucinação.

Isso acontece porque o modelo não armazena fatos como se fosse um banco de dados; ele aprende padrões estatísticos do texto. Então ele sabe que, por exemplo, Brasil e Copa aparecem juntos frequentemente, mas o ano específico é uma aposta probabilística. É por isso que LLMs precisam de verificação quando a precisão de fatos importa. Mas alucinações não são a única limitação.

## Janela de contexto

Imagina que você tá no meio de uma conversa longa com ChatGPT. Lá pela centésima resposta, ele começa a repetir coisas ou esquece o que você disse no começo. Isso acontece por causa de uma limitação fundamental. Lembra que o self attention compara cada token com todos os outros? Esse custo vai crescendo com [o] quadrado do número de tokens, ou seja, dobrar o contexto significa quatro vezes mais cálculos. Por isso, toda LLM tem um limite, que chama janela de contexto.

Imagina uma mesa de escritório: tudo que tá em cima da mesa o modelo vê e usa, mas quando a mesa enche, o que tava lá no começo vai caindo no chão. Se a conversa for ficando longa demais, as mensagens mais antigas vão saindo do contexto. O modelo literalmente esquece o que foi dito no começo. Mas, apesar dessas limitações, as LLM já mudaram como a gente interage com computadores.

## O que diferencia uma LLM da outra

Mas, se a maioria compartilha a mesma base do Transformer, o que faz uma LLM ser diferente da outra? A grande maioria dos modelos, por exemplo, GPT, o Claude, o DeepSeek, o Gemini, ainda é baseada no Transformer ou em variações dele. Mesmo entre modelos com a mesma base, o resultado vai ser bem diferente. O que muda de um pro outro são três coisas.

A primeira são os dados de treinamento: qual parte da internet, quais livros, quais códigos o modelo viu durante pré-treinamento. Isso define o que ele sabe, entre aspas. O modelo que viu mais código de alta qualidade provavelmente vai ser melhor em programação; um que leu mais artigos científicos vai ter mais facilidade com pesquisa.

A segunda é o tamanho. Mais parâmetros geralmente significa mais capacidade, mas também mais custo para rodar. O modelo pequeno consegue rodar no seu celular; já o modelo gigante precisa de um data center inteiro, com milhares de GPU soldando.

E a terceira é o alinhamento. Como cada empresa fez o fine-tuning e o RLHF define a personalidade do modelo. É por isso que o Claude responde diferente do GPT, mesmo quando a pergunta é igual. Uma pode priorizar a segurança, a outra pode priorizar a criatividade, e etc. É a mesma base, mas com ajustes diferentes.

## Modelos proprietários e open source: DeepSeek e MiniMax

E tem mais uma diferença importante. Modelos como do GPT, o Claude e o Gemini são proprietários e fechados. Você só acessa eles por meio da empresa que criou ou terceiros autorizados, como a AWS e a Azure, por exemplo. O código, os pesos, os dados de treinamento, nada disso é público. Mas existe outro caminho: alguns modelos, como os do DeepSeek, do MiniMax, são open source. Os pesos são públicos; a comunidade pode estudar, modificar e rodar eles por conta própria.

O DeepSeek é uma empresa chinesa que teve impacto grande no mercado. O modelo DeepSeek R1, que foi lançado em janeiro do ano passado, viralizou e trouxe muita atenção pros modelos open source da China. E, na época, ele chegou até superar o GPT e o Claude nos benchmarks de matemática e programação competitiva, e ainda ficou próximo em tarefas de código do mundo real.

Esse modelo usa uma arquitetura chamada Mixture of Experts, com 671 bilhões de parâmetros no total, mas apenas 37 bilhões são ativados por vez. Isso faz ele ser muito mais eficiente. E outro ponto relevante foi o custo de treinamento, que foi bem menor do que as empresas americanas gastam. Enquanto modelos como GPT custam dezenas de milhões de dólares para treinar, o DeepSeek fez isso gastando muito menos, e tudo é open source sob a licença do MIT: qualquer pessoa pode baixar, modificar e usar comercialmente. Desde então, eles continuaram evoluindo. O V3.1 trouxe o modelo híbrido, consegue alternar entre raciocínio profundo e respostas diretas, e o V3.2 já tá disponível gratuitamente.

Já o MiniMax é outro caso relevante. Também é uma empresa chinesa e lançou o MiniMax-01 com uma inovação chamada Lightning Attention, que é uma alternativa ao mecanismo de atenção tradicional do Transformer. O modelo tem 456 bilhões de parâmetros e suporta um contexto de 4 milhões de tokens. Isso é 20 a 30 vezes mais do que a maioria dos modelos. E o M2.5, que foi lançado em fevereiro desse ano, compete com Claude Opus 4.5 custando 20 vezes menos, e é tudo open source.

E isso importa na prática. Com os pesos abertos, um desenvolvedor, por exemplo, consegue rodar o modelo na própria máquina, sem depender de API, sem pagar por token, sem mandar seus dados para ninguém. Dá para ajustar o modelo pro seu caso de uso específico e entender exatamente o que tá acontecendo por dentro.

## Recapitulando

Então, vamos recapitular. O texto entra, é quebrado em tokens, cada token vira um vetor com significado, esses vetores passam por dezenas de camadas de atenção e processamento e, no final, sai a próxima palavra, uma palavra por vez, até formar a resposta completa.

Mas é importante dizer que nenhuma LLM entende o que tá dizendo. Não tem consciência e não tem intenção. É só a álgebra linear sendo usada. Mas, como o resultado é tão convincente, ali entre prever padrões e compreender de verdade fica cada vez mais difícil de enxergar.

É isso. Se aprendeu algo com o vídeo, se inscreve e deixa um like, que ajuda bastante o canal. Valeu!
