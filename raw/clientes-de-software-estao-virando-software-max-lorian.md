# Empresas de software têm um problema novo: seus clientes estão virando software

> Versão em português, reescrita com palavras próprias, de "Software Companies Have a New Problem: Their Customers Are Becoming Software", de Max Lorian (assina como "Maxime", engenheiro de software sênior), publicado em 22 de setembro de 2026 no Medium.
> Fonte original: https://medium.com/@the.coding.front/software-companies-have-a-new-problem-their-customers-are-becoming-software-61df48f5ef09
>
> Não é tradução literal. O texto é protegido por direitos autorais, então este arquivo segue a ordem, os exemplos e os argumentos do autor, mas a redação é daqui e mais curta que o original. Para o texto exato, ler o original.
>
> Tags do original: AI · Artificial Intelligence · Technology · Programming · Software Engineering.

---

## Seu próximo cliente pode nunca ver o seu produto

A indústria de software se organizou em torno de um comprador humano: atrair para o site, explicar, cadastrar, ensinar a interface e gastar muito para que ele não desista no meio. O autor diz que esse comprador começa a ser outro software. Não quem paga a fatura, que segue sendo gente, mas quem descobre o produto, compara, decide se atende ao requisito e depois opera. O efeito maior seria na economia do software, não na interface.

## O cliente novo não liga para o site

Os sinais estão na infraestrutura: o MCP, da Anthropic, para ligar agentes a ferramentas; o trabalho da Shopify para agentes acharem produtos e passarem pelo checkout; o Machine Payments Protocol, da Stripe; a identificação de agentes e a cobrança por requisição, da Cloudflare.

Um agente que procura um serviço de geração de PDF ignora landing page, depoimento, gradiente e tabela de preços em três colunas. Ele quer saber o que o serviço faz, quanto custa, se é confiável, como autentica, quais são os limites e como se chama. Ou seja, talvez queira a API que o SaaS passou vinte anos escondendo.

## Software é um péssimo cliente

Gente esquece de cancelar, cria hábito, tolera produto mediano porque migrar cansa e paga por pacote que mal usa. Há muito dinheiro nisso.

Um agente não precisa agir assim. Com acesso suficiente, compara fornecedores a cada transação, calcula o custo daquela carga, lembra que ontem outro estava 18% mais barato e troca. O setor passou décadas fabricando custo de troca; APIs e protocolos já o reduziam, e os agentes vão além porque escolhem continuamente, não uma vez só.

## O SaaS não quer que você faça isso

Boa parte do negócio de SaaS transforma uma decisão em relacionamento: integração, dados importados e equipe treinada até que sair dê trabalho demais.

Com um agente por cima de vários serviços, um OCR atende as faturas porque é mais barato, outro os manuscritos porque acerta mais, um terceiro certo idioma. Nenhum deles é dono do fluxo: viraram fornecedores por baixo do software de outra empresa, o que o autor chama de rebaixamento. Já aconteceu com hardware (nuvem), bancos (processadores de pagamento) e telefonia (Twilio). O valor tende a ir para quem decide qual fornecedor será usado. Daí a disputa por plataformas de agentes, conectores e protocolos: quem é dono do agente pode acabar dono da relação com o cliente.

## Isso pode deixar o software mais honesto

Há um lado de que o autor gosta. Muito do marketing de software é teatro para comprador humano: planos desenhados para empurrar um deles, pacotes, contrato anual, preço que só aparece em reunião.

Um agente calcula custo unitário efetivo, percebe que o plano Business não serve para aquela carga e mede se o fornecedor caro entrega mais. Por isso a cobrança por uso combina com agentes: a máquina não quer "Pro", quer um número de operações bem-sucedidas dentro de uma latência e de um orçamento de erro. A unidade de competição deixaria de ser o produto e passaria a ser a tarefa. E algumas empresas descobririam que parte da lealdade dos clientes era cansaço.

## Agora as máquinas precisam de identidade

As perguntas em aberto: em nome de quem o agente age? Quanto pode gastar? Pode aceitar contrato? Que dados acessa? Como separar o agente pessoal de alguém de um crawler que raspa a base? Quem recebe o reembolso de uma compra errada? Como impedir que um agente comprometido gaste tudo o que alcança?

A resposta começa a aparecer: primitivas de pagamento na Stripe, assinatura criptográfica de tráfego automatizado na Cloudflare, MCP como parte do encanamento. A web presumiu por trinta anos que havia um humano perto do fim da requisição, e essa premissa está saindo da pilha. Pagamento, autenticação, preço, permissão e descoberta do produto precisam passar a atender máquinas.

Até o HTTP 402 (*Payment Required*), esquecido por décadas, achou serviço: no Pay Per Crawl, da Cloudflare, o robô pede a página, descobre que é paga e paga.

## A melhor interface pode ser a que ninguém vê

Com agentes, a API pode virar a interface de quem decide. Alguém pede um monitor para certos endpoints, por menos de US$ 100 por mês, com alerta no Slack; daí em diante o agente descobre, avalia, autentica, paga, opera e só relata o resultado. A venda aconteceu, e a empresa nunca conheceu o cliente.

Para o autor, isso é um problema maior do que decidir como pôr IA no produto: é preciso saber como o produto é quando ninguém está olhando para ele. O SaaS aprendeu a fazer humanos escolherem software; a próxima disputa pode ser fazer software escolhê-lo, e máquinas seriam bem mais difíceis de enrolar.

---

O autor se apresenta como Maxime, engenheiro de software sênior que acompanha a disputa das IAs de código, e convida a segui-lo no Medium.
