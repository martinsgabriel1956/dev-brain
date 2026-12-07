---
type: concept
title: "Sistema operacional"
aliases: ["sistema operacional", "SO", "operating system", "OS"]
date_created: 2026-12-07
date_updated: 2026-12-07
source_count: 1
tags: [sistema-operacional, cs-fundamentals, hardware, software]
skill: cs-fundamentals
status: stub
---

# Sistema operacional

O software que faz todo o hardware conversar entre si e com os programas: Windows, macOS, Linux. Vem pré-instalado no disco pelo fabricante, é carregado na RAM quando o computador liga e é o que desenha janelas, ícones e botões. O mais importante, segundo Malan, é que ele sabe falar com teclado e mouse, exibir na tela e mover dados entre memória e disco ([[wiki/sources/cs50-understanding-technology-hardware]]).

## Drivers

Ele fala com cada dispositivo por meio de um [[wiki/concepts/driver-de-dispositivo]]. Por isso um hardware lançado depois da instalação ainda pode funcionar: basta baixar o driver do fabricante. Malan chama isso de proteção para o futuro, possível porque o SO "é só software".

## O que a aula simplifica

"Aperta o botão e o SO vai do disco para a RAM" pula o firmware (BIOS/UEFI) e o bootloader, que carregam o [[wiki/concepts/kernel]] (inferência da wiki). O núcleo do SO, que roda em modo privilegiado, tem página própria: [[wiki/concepts/kernel]].

## Relações

- [[wiki/concepts/kernel]]: a parte privilegiada do SO.
- [[wiki/concepts/hardware-e-software]]: o SO é a camada entre os programas e o hardware.
- [[wiki/concepts/memoria-virtual]], [[wiki/concepts/thread]], [[wiki/concepts/hyper-threading]]: recursos que o SO gerencia ou enxerga.
- [[wiki/concepts/sistema-operacional-imutavel]]: uma variante de distribuição.

## Key sources

- [[wiki/sources/cs50-understanding-technology-hardware]]
