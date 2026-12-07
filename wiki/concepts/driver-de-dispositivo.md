---
type: concept
title: "Driver de dispositivo"
aliases: ["driver", "device driver", "driver de dispositivo"]
date_created: 2026-12-07
date_updated: 2026-12-07
source_count: 1
tags: [sistema-operacional, hardware, cs-fundamentals]
skill: cs-fundamentals
status: stub
---

# Driver de dispositivo

Software especial que ensina o [[wiki/concepts/sistema-operacional]] a falar com um modelo específico de hardware: uma impressora, câmera ou scanner. O SO já vem com vários. Quando não reconhece um dispositivo, geralmente porque ele não existia quando o SO foi instalado, o driver se baixa do site do fabricante ([[wiki/sources/cs50-understanding-technology-hardware]]).

É o ponto concreto em que hardware e software se encontram: o hardware muda, e o SO se adapta trocando só esse pedaço de software ([[wiki/concepts/hardware-e-software]]).

Inferência da wiki: em sistemas como Linux e Windows, boa parte dos drivers roda no espaço do [[wiki/concepts/kernel]], por isso um driver com bug pode derrubar a máquina inteira.

## Key sources

- [[wiki/sources/cs50-understanding-technology-hardware]]
