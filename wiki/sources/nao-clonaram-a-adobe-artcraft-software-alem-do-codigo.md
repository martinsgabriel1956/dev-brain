---
type: source
title: "Não clonaram a Adobe: o ArtCraft e o que é um software além do código"
aliases: ["não clonaram a Adobe", "ArtCraft clone da Adobe", "o que é um software", "software é mais que código"]
date_created: 2026-12-09
date_updated: 2026-12-09
source_count: 0
tags: [artcraft, adobe, vibe-coding, engenharia-reversa, produto, venda-enterprise, suporte, marca, open-source, carreira, tech-mentor-ai]
skill: tech-mentor-leadership
status: stable
source_file: /home/nemomartins/Documentos/new/dev-study/raw/nao-clonaram-a-adobe-artcraft-software-alem-do-codigo.md
source_url: ""
author: "Autor não identificado com certeza (apresenta-se como \"Wayne\", provável erro de ASR; canal de baixo nível com \"guias\" e membros \"registradores\"; provavelmente o mesmo de [[wiki/sources/guia-programacao-baixo-nivel-c-arquitetura-so-embarcados]], onde aparece como \"Way\")"
date_published: "2026 (após o lançamento do ArtCraft)"
date_ingested: 2026-12-09
---

# Não clonaram a Adobe: o ArtCraft e o que é um software além do código

## TL;DR

Vídeo de opinião (YouTube, PT-BR) que parte da notícia do Canaltech sobre o [[wiki/entities/artcraft]], suíte gratuita e de código aberto em Rust que Brandon Thomas fez com ajuda do Claude como alternativa à [[wiki/entities/adobe]] e ao Office da [[wiki/entities/microsoft]]. A tese: "não clonaram a Adobe". Reproduzir funcionalidade, por [[wiki/concepts/engenharia-reversa]] ou por [[wiki/concepts/vibe-coding]], importa muito menos do que quem é da área técnica imagina, porque um software não é só código. O autor lista o que mais compõe um software: código-fonte, documentação, binário, desenvolvedores, processos ([[wiki/concepts/ci-cd]], issues, regras de merge, priorização), infraestrutura de entrega, suporte e marca. Essa lista vira a página [[wiki/concepts/software-alem-do-codigo]].

O segundo eixo é a venda. Para um cliente corporativo, o que se compra muitas vezes é a garantia de que o software vai existir daqui a 5 ou 10 anos, de que alguém atende o telefone, de que há [[wiki/concepts/sla|SLA]] e gerente de contas. Para muita indústria, o preço não importa ([[wiki/concepts/venda-corporativa-b2b]]). O autor trabalha com CFD (fluidodinâmica computacional) e diz que lá é assim. Daí vêm três consequências: produto tecnicamente melhor que não vende tem outro problema (ou o técnico pesa menos do que você acha, ou você não sabe comunicar); empresas que tiveram o código inteiro vazado não faliram; e alternativas de código aberto perdem para produtos pagos no que é camada de produto.

## Key Claims

**Claim:** O ArtCraft não é um clone da Adobe. A engenharia reversa das funcionalidades é "muito menos relevante" do que a área técnica imagina, porque o cliente da Adobe compra mais que funcionalidade.
**Evidence:** Argumento qualitativo: o autor contrasta a funcionalidade "igualzinha" com o que a Adobe entrega aos clientes (suporte, continuidade, marca, atendimento).
**Confidence:** alta como tese de produto. `[external]` A cobertura confirma o tamanho da distância: o próprio projeto diz que o PhotoCraft está em alfa inicial e ainda não substitui o Photoshop no trabalho profissional diário ([chollometro.com](https://www.chollometro.com/ofertas/artcraft-7-alternativas-gratis-y-open-source-a-photoshop-acrobat-illustrator-premiere-y-mas-windows-mac-y-linux-2028536)), e o ArtCraft se descreve como reimplementação *clean-room*, sem copiar código nem assets da Adobe ([futurism.com](https://futurism.com/future-society/adobe-creative-suite-software-open-source-artcraft)). O vídeo diz "engenharia reversa", mas o termo é do próprio debate, não uma descrição verificada do método.

**Claim:** Software é um sistema: código-fonte, documentação, binário, desenvolvedores, processos, infraestrutura, suporte e marca. Mudar qualquer peça (os desenvolvedores somem, a cultura de processos muda, o nome muda) pode mudar o software.
**Evidence:** Perguntas retóricas: se todo mundo que desenvolvia o Windows ou o Linux sumisse, seria o mesmo software? Se eu pego tudo igual e mudo o nome, o produto não muda?
**Confidence:** alta. Os desenvolvedores como parte do programa é a tese de [[wiki/concepts/teoria-do-programa-naur]] (o programa é a teoria na cabeça do time), aqui chegada por outro caminho.

**Claim:** Suportar três plataformas (Windows, macOS, Linux) é difícil: "uma coisa é rodar, outra coisa é funcionar".
**Evidence:** O DaVinci Resolve tem versão para Linux, mas é "mais bugadinho"; o autor cita um criador ("Leon", nome possivelmente distorcido pela legenda) que não consegue editar no Resolve do Linux por recursos que quebram.
**Confidence:** média. Relato pessoal, sem detalhe técnico.

**Claim:** Na venda corporativa, o cliente compra suporte, continuidade e um canal com a empresa (diretores, SLA de resposta, canais de suporte, gerente de contas dedicado que atende pedido de feature). Para muita indústria, dinheiro não é problema.
**Evidence:** Experiência do autor na indústria de CFD; contraste com a venda para um indivíduo que quer começar a editar vídeo.
**Confidence:** alta como relato de mercado. `[skill: tech-mentor-leadership]` Bate com o papel do TAM (Technical Account Manager) em contas enterprise e com a regra de comparar opções por TCO, não por preço de licença (`strategy/solutions-architect-playbook.md`, `strategy/tech-radar-build-vs-buy.md`).

**Claim:** Se seu produto é tecnicamente melhor e o outro vende mais, "ou a parte técnica não seja tão relevante quanto você ache, ou você não saiba comunicar, ou tem alguma outra coisa ali que o cara tem e você não tem".
**Evidence:** Raciocínio do autor, sem caso concreto.
**Confidence:** média-alta. Mesma linha de [[wiki/concepts/output-vs-outcome]] e do foco excessivo do dev no código.

**Claim:** Muitas empresas tiveram a base de código inteira vazada e não faliram; "pode ter tido uma crise", mas a vida continua.
**Evidence:** Afirmação genérica, sem exemplo nomeado.
**Confidence:** alta no princípio. `[external]` Casos conhecidos: o vazamento do Twitch em 2021 e partes do código do Windows XP em 2020. Nenhum dos dois foi conferido em fonte primária nesta ingestão.

**Claim:** Pessoas comuns usam apps pagos mesmo quando há alternativas de código aberto, porque falta a estas "alguma coisa, principalmente a nível de produto".
**Evidence:** Exemplo da família do autor (mãe, pai, irmão) e os apps de celular.
**Confidence:** média-alta como observação. `[skill: tech-mentor-leadership]` O open source é "grátis em licença, mas não em operação" (`tech-radar-build-vs-buy.md`).

**Claim (da notícia lida):** O ArtCraft enfrenta dúvidas de segurança, manutenção e adoção corporativa: código em volume gerado por IA (vibe coding), posts removidos no Reddit e um único desenvolvedor sustentando muitos apps. Thomas respondeu citando 15 anos de experiência.
**Evidence:** Leitura em voz alta da matéria de Viviane França no [Canaltech](https://canaltech.com.br/apps/dev-cria-clone-gratuito-do-photoshop-word-e-excel-com-ajuda-da-ia/).
**Confidence:** alta de que a matéria diz isso. O "um único desenvolvedor" é a crítica, não um fato verificado.

## Entities & Concepts Touched

- [[wiki/entities/artcraft]] — a suíte (PhotoCraft, FilmCraft, WordCraft, GridCraft, DeckCraft etc.), em Rust, feita com Claude; criada nesta ingestão
- [[wiki/entities/adobe]] — o produto que "não foi clonado"; criada nesta ingestão
- [[wiki/entities/microsoft]] — Word, Excel e PowerPoint como alvos; Windows como exemplo de software que muda sem os devs
- [[wiki/entities/anthropic]] — o Claude usado no ArtCraft; a piada do Claude "confundido com Deus" como canal de suporte
- [[wiki/concepts/software-alem-do-codigo]] — a lista do que compõe um software; criada nesta ingestão
- [[wiki/concepts/venda-corporativa-b2b]] — o que a empresa compra além da funcionalidade; criada nesta ingestão
- [[wiki/concepts/vibe-coding]] — a crítica ao ArtCraft e o "quem cospe para cima cai na testa"
- [[wiki/concepts/engenharia-reversa]] — "muito menos relevante" do que parece para clonar um produto
- [[wiki/concepts/teoria-do-programa-naur]] — desenvolvedores como parte do software
- [[wiki/concepts/ci-cd]] — processo como parte do software
- [[wiki/concepts/sla]] — SLA de resposta na venda corporativa
- [[wiki/concepts/branding]] — a marca como componente do produto
- [[wiki/concepts/contribuir-open-source]] — por que alternativas abertas perdem no nível de produto
- [[wiki/concepts/linux]] — suporte a Linux "mais bugadinho" (DaVinci Resolve)
- [[wiki/concepts/rust-fundamentos]] — linguagem do ArtCraft
- [[wiki/concepts/local-first]] — o ArtCraft aposta em apps instalados e offline contra o modelo de assinatura em nuvem
- [[wiki/concepts/modelo-vs-produto-de-ia]] — mesma distinção (núcleo técnico × camada de produto) em outro domínio

## Open Questions

- **Autor:** o nome "Wayne" pode ser erro de legenda. O padrão (baixo nível, "guias", membros "registradores") bate com [[wiki/sources/guia-programacao-baixo-nivel-c-arquitetura-so-embarcados]], também sem autor confirmado, e que cita um servidor de simulação possivelmente com LBM (Lattice Boltzmann, um método de CFD), coerente com o autor dizer que trabalha na indústria de CFD.
- **"Leon News"**: o criador citado não foi identificado; a legenda pode ter distorcido o nome.
- **Método do ArtCraft:** "engenharia reversa" (vídeo), "vibe coding" (Canaltech) e "clean-room" (o projeto) não são a mesma coisa. Não há fonte primária sobre o processo.
- **Risco de patente:** a cobertura em inglês lembra que a Adobe tem milhares de patentes; o vídeo não toca nisso, e não se sabe de ação da Adobe ([futurism.com](https://futurism.com/future-society/adobe-creative-suite-software-open-source-artcraft)).
- **Vale para todo software?** O argumento pesa mais quanto maior o produto e a empresa (o próprio autor diz isso). Para ferramentas de dev ou commodities, o open source muitas vezes ganha (Linux em servidores, Git). O vídeo não discute onde o argumento falha.

## Raw quotes

> "uma coisa é rodar, outra coisa é funcionar"

> "um software, ele não é feito só de, só de código-fonte, só de um executável, só de uma funcionalidade"

> "muitas vezes o cliente, ele não tá comprando pela capacidade técnica. Às vezes ele tá comprando pelo suporte, por saber que aquele software daqui 5, 10 anos vai existir"

## Ver também

- [[wiki/sources/vibe-coding-limites-maturidade-profissional]] — a mesma crítica (vender vibe coding como pronto para produção) vista pelo lado da arquitetura
- [[wiki/sources/guia-programacao-baixo-nivel-c-arquitetura-so-embarcados]] — provável mesmo autor
