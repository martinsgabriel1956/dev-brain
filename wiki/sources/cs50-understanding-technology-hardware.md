---
type: source
title: "CS50 Understanding Technology — Hardware"
aliases: ["CS50T hardware", "aula de hardware do CS50", "Understanding Technology hardware"]
date_created: 2026-12-07
date_updated: 2026-12-07
source_count: 0
tags: [cs50, david-malan, cs-fundamentals, hardware, binario, ascii, unicode, cpu, ram, cache, hierarquia-de-memoria, hd, ssd, memoria-flash, usb, bluetooth, sistema-operacional, driver]
skill: cs-fundamentals
status: stable
source_file: /home/nemomartins/Documentos/new/dev-study/raw/cs50-understanding-technology-hardware.md
source_url: https://cs50.harvard.edu/ap/2024/curriculum/technology/weeks/hardware
author: David J. Malan (com Colton Ogden no laboratório)
date_published: 2017
date_ingested: 2026-12-07
---

# CS50 Understanding Technology — Hardware

## TL;DR

Aula "Hardware" do *CS50's Understanding Technology* (versão 2017), de [[wiki/entities/david-malan]], para quem não é da área. Vai de baixo para cima: [[wiki/concepts/sistema-binario-bit-byte|binário]] com lâmpadas contando de 0 a 7, [[wiki/concepts/transistor|transistores]] como interruptores, [[wiki/concepts/ascii|ASCII]] e [[wiki/concepts/unicode|Unicode]] (os bytes 72 e 73 viram "HI"), a [[wiki/concepts/cpu|CPU]] com [[wiki/concepts/multicore|núcleos]] e [[wiki/concepts/hyper-threading]], [[wiki/concepts/memoria-ram|RAM]], [[wiki/concepts/hd-disco-rigido|HD]], [[wiki/concepts/ssd|SSD]] e [[wiki/concepts/memoria-flash|flash]], e a [[wiki/concepts/hierarquia-de-memoria]] desenhada como um funil (disco → RAM → L3 → L2 → L1 → registradores → CPU), explicada com uma loja de doces que guarda um estoque no balcão. Fecha com portas de vídeo, USB, Wi-Fi e Bluetooth, o [[wiki/concepts/sistema-operacional]] e os [[wiki/concepts/driver-de-dispositivo|drivers]], e um laboratório em que Colton Ogden desmonta um ThinkPad, um desktop e um HD de 3,5". A parte de binário e ASCII repete a [[wiki/sources/cs50-2026-semana-0-representacao-dados-algoritmos-scratch|semana 0 do CS50]]. O que é novo para a wiki é o hardware: até aqui não havia páginas de CPU, hierarquia de memória, sistema operacional, hyper-threading nem driver.

A fonte é de 2017 e mostra a idade em alguns pontos: VGA, drives híbridos, SSD de 2,5" como padrão (hoje o M.2 NVMe domina, ver [[wiki/concepts/ssd]]) e Intel como sinônimo de CPU.

## Key Claims

**Claim:** Computadores usam base 2 porque, fisicamente, é mais fácil representar dois estados do que dez. Cada bit é um transistor, um interruptor ligado ou desligado, e um computador moderno tem bilhões deles.
**Evidence:** Três luminárias de mesa com pesos 4, 2 e 1 contando de 0 a 7. Para chegar a 8 é preciso "outra luminária", ou seja, mais um bit.
**Confidence:** alta. Bate com [[wiki/concepts/sistema-binario-bit-byte]] e [[wiki/concepts/transistor]]. A própria aula tropeça ao dizer qual estado guarda o 1 e se corrige na mesma frase.

**Claim:** O mesmo padrão de bits é número ou letra conforme o programa que o lê. Para um editor de texto, os bytes `01001000 01001001` (72 e 73) são "HI" pela tabela ASCII. Para uma calculadora, seriam números.
**Evidence:** Tabela do asciichart.com (65 = A, 97 = a) e a conversão dos dois bytes casa por casa (64 + 8 = 72; 64 + 8 + 1 = 73).
**Confidence:** alta. Já estava em [[wiki/concepts/ascii]]. O exemplo "HI" entra como mais uma demonstração.

**Claim:** O ASCII usava 7 bits (8 no "ASCII estendido", no máximo 256 padrões), pouco para línguas asiáticas e símbolos. O Unicode é um superconjunto que cobre essas línguas e os emoji, cujo padrão de bits o mundo "padronizou".
**Evidence:** Exposição oral com a tabela ASCII na tela.
**Confidence:** alta no essencial. A wiki precisa de dois ajustes: o "ASCII estendido" não é um padrão único, e sim várias code pages (ISO-8859-x, Windows-1252), e o Unicode é superconjunto como charset, não como encoding ([[wiki/concepts/unicode]]).

**Claim:** A CPU faz o trabalho, e cada núcleo é um "cérebro" que executa uma coisa por vez. Com hyper-threading, cada núcleo se apresenta ao sistema operacional como dois, para aproveitar o tempo ocioso. A máquina Windows mostrada tinha 1 soquete, 2 núcleos e 4 processadores lógicos.
**Evidence:** Captura da aba CPU do Gerenciador de Tarefas (1,94 GHz, anunciada como 2 GHz, turbo até 2,81 GHz) e do System Profiler de um MacBook Pro (3,1 GHz, 2 núcleos, sem menção a hyper-threading).
**Confidence:** alta para a contagem de núcleos e threads lógicas. A frase "o computador acha que tem mais poder do que realmente tem" é a ressalva certa: as duas threads lógicas dividem as unidades de execução de um núcleo e não dobram o desempenho (inferência da wiki, ver [[wiki/concepts/hyper-threading]]).

**Claim:** 1 GHz significa "1 bilhão de coisas por segundo", como somas, multiplicações ou "imprimir na tela".
**Evidence:** Leitura da velocidade no Gerenciador de Tarefas.
**Confidence:** baixa como está dita. GHz conta ciclos de clock. Quantas instruções cabem num ciclo varia (IPC), e imprimir na tela leva milhares de instruções e passa pelo sistema operacional. Simplificação didática a corrigir em [[wiki/concepts/cpu]].

**Claim:** A RAM é volátil e é onde vivem os programas e arquivos em uso. O disco é não volátil e guarda tudo com o computador desligado. No HD, a energia serve só para ler e escrever, não para manter os dados.
**Evidence:** Pentes de RAM (desktop e laptop, com o entalhe assimétrico); HD com pratos e cabeça de leitura; animação mostrando partículas magnetizadas por um eletroímã na cabeça, que inverte a polaridade conforme o sentido da corrente.
**Confidence:** alta. Bate com [[wiki/concepts/memoria-ram]] e [[wiki/concepts/hd-disco-rigido]]. A animação também diz que os pedaços de um arquivo se espalham pelos pratos e que um "arquivo extra especial" guarda onde está cada um, que é o papel dos metadados do sistema de arquivos (inferência da wiki).

**Claim:** O HD gira a 7.200 ou 10.000 rpm, bem mais devagar que os elétrons na RAM, e uma pancada pode fazer a cabeça riscar o prato. O SSD não tem partes móveis, é muito mais rápido, mas aguenta um número finito de escritas. Os drives híbridos (SSD + HD) mantêm na parte flash os dados mais usados.
**Evidence:** Exposição oral; SSD de 2,5" aberto, parecido com um pente de RAM.
**Confidence:** alta para HD e SSD (bate com [[wiki/concepts/ssd]] e [[wiki/concepts/memoria-flash]]). O drive híbrido ficou datado. "2,5 polegadas de diâmetro" deveria ser largura do formato.

**Claim:** A memória do computador é um funil. Em cima fica o disco (maior, mais lento, mais barato por byte); embaixo, a CPU. No caminho estão a RAM (GB), o cache L3 (MB), o L2 (KB a MB), o L1 (KB) e os registradores (1, 4 ou 8 bytes). Cada nível é menor, mais rápido e mais caro que o de cima, e o objetivo é que a CPU nunca espere por dados.
**Evidence:** Diagrama do funil, a cena da loja de doces (ir ao estoque × manter um estoque no balcão) e os tamanhos reais de cache: Windows com L1 128 KB, L2 512 KB, L3 4 MB; MacBook Pro com 256 KB de cache e L3 de 4 MB, sem L1 informado.
**Confidence:** alta. Bate com a skill (`hardware-for-engineers.md`: registradores < 1 ns, L1 ~1 ns com 32–64 KB por núcleo, L2 ~4 ns, L3 ~10–40 ns compartilhado, RAM ~60–100 ns) [skill: cs-fundamentals]. Os 128 KB de L1 da máquina Windows provavelmente somam os dois núcleos (32 KB de instrução + 32 KB de dados por núcleo), o que é inferência da wiki.

**Claim:** A banda de um USB depende da versão do cabo e da porta. Um SSD externo rápido ligado por um cabo USB antigo fica limitado pelo cabo. Bluetooth tem alcance curto de propósito, para ligar seus dispositivos ao seu computador e não aos dos outros.
**Evidence:** Tipos A, B e C, mini e micro USB; no laboratório, o plástico azul por dentro do conector como sinal de USB 3.
**Confidence:** alta. Bate com [[wiki/concepts/memoria-flash]], que já dizia que a velocidade do pen drive depende da interface.

**Claim:** O sistema operacional fica gravado no disco, é carregado na RAM quando o computador liga e é o que sabe falar com teclado, mouse, tela, memória e disco. Faz isso por meio de drivers de dispositivo, software feito para um modelo específico de impressora, câmera ou scanner. Hardware novo passa a funcionar quando se baixa o driver do fabricante.
**Evidence:** Exposição oral.
**Confidence:** alta no essencial. "Aperta o botão e o SO vai do disco para a RAM" pula o firmware (BIOS/UEFI) e o bootloader, que é inferência da wiki. Ver [[wiki/concepts/sistema-operacional]] e [[wiki/concepts/driver-de-dispositivo]].

**Claim:** A placa-mãe é o hub em que tudo se conecta, com soquete de CPU, slots de RAM, slots PCI para placas de vídeo e de som, cabos SATA para HD e drive óptico, e portas traseiras. A CPU precisa de dissipador e ventoinha porque esquenta.
**Evidence:** Laboratório com o desktop aberto, uma placa-mãe sem CPU, um conjunto cooler + dissipador da Intel, um SSD de 4 TB e um pendrive de 128 GB.
**Confidence:** média. A aula descreve a placa-mãe como "um pedaço grande de silício ou de material parecido com plástico". Placas de circuito costumam ser de fibra de vidro com trilhas de cobre, e o silício fica nos chips, não na placa (inferência da wiki).

## Entities & Concepts Touched

- [[wiki/entities/david-malan]]
- [[wiki/concepts/cs50]]
- [[wiki/concepts/sistema-binario-bit-byte]]
- [[wiki/concepts/transistor]]
- [[wiki/concepts/ascii]]
- [[wiki/concepts/unicode]]
- [[wiki/concepts/cpu]] (novo)
- [[wiki/concepts/multicore]]
- [[wiki/concepts/hyper-threading]] (novo)
- [[wiki/concepts/memoria-ram]]
- [[wiki/concepts/hd-disco-rigido]]
- [[wiki/concepts/ssd]]
- [[wiki/concepts/memoria-flash]]
- [[wiki/concepts/hierarquia-de-memoria]] (novo)
- [[wiki/concepts/arquitetura-de-computadores]]
- [[wiki/concepts/sistema-operacional]] (novo)
- [[wiki/concepts/driver-de-dispositivo]] (novo)
- [[wiki/concepts/hardware-e-software]]

## Open Questions

- A captura do MacBook Pro mostra "256 KB" sem dizer o nível; pela posição na tela, deve ser L2 por núcleo. A fonte não confirma.
- O laboratório usa um desktop e um ThinkPad antigos. A aula não fala de M.2, NVMe nem de SoCs de desktop como os Apple Silicon, que juntam CPU, GPU e RAM no mesmo pacote e levam o "sistema em um chip", citado aqui só para tablets, consoles e Raspberry Pi, aos computadores pessoais.
- Trechos que a legenda automática deixou ambíguos estão registrados em [[wiki/log]], na entrada desta ingestão.

## Raw quotes

> "it's just that they have a smaller vocabulary" — Malan, sobre computadores contarem do mesmo jeito que nós, só com dois dígitos.
