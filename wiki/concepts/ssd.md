---
type: concept
title: "SSD (Solid State Drive)"
aliases: ["SSD", "solid state drive", "NVMe", "SATA SSD", "disco de estado sólido"]
date_created: 2026-08-13
date_updated: 2026-12-07
source_count: 3
tags: [storage, hardware, ssd, nvme, sata, flash, cs-fundamentals]
skill: tech-mentor-data
status: stub
---

# SSD (Solid State Drive)

Armazenamento que grava dados eletronicamente em [[wiki/concepts/memoria-flash]] (células NAND), **sem partes móveis**. Por isso é muito mais rápido, mais durável (~5–10 anos) e mais resistente a choque/vibração que o [[wiki/concepts/hd-disco-rigido]].

## SATA vs. NVMe

| Tipo | Velocidade | Uso |
|---|---|---|
| **SATA** | até ~600 MB/s | mais lento, ainda muito acima de HD |
| **NVMe** | vários GB/s | alto desempenho (jogos, edição de vídeo) |

> **Cuidado com form factor:** NVMe tem formatos físicos diferentes — verifique a compatibilidade com o dispositivo antes de comprar.

## Trade-off

Mais rápido e resistente, mas custo/GB maior que HD. Capacidades típicas de 256/512 GB (1–2 TB+ em setups avançados). Em [[wiki/concepts/storage-tiering]] ocupa a camada *hot*. Compartilha a tecnologia flash com [[wiki/concepts/memoria-flash]], pen drive e cartão de memória. A migração de HD para SSD marcou sistemas de arquivos modernos como o [[wiki/concepts/apfs]].

## Key Sources

- [[wiki/sources/tipos-de-armazenamento-de-dados]] — SSD (SATA/NVMe), NAND e form factors
- [[wiki/sources/tipos-de-ssd-sata-ahci-m2-pci-express-nvme-explicados]]: SSD SATA vs. NVMe em detalhe ([[wiki/concepts/ssd-sata]], [[wiki/concepts/ahci]], [[wiki/concepts/nvme]], [[wiki/concepts/pci-express]], [[wiki/concepts/m2-formato-fisico]]); M.2 é só formato

## Na aula de hardware do CS50 Understanding Technology

Malan apresenta o SSD como meio-termo: sem partes móveis, não volátil, mais lento que a RAM e bem mais rápido que o HD, com o porém de aguentar um número finito de escritas. Cita os drives híbridos (flash + pratos, com os dados mais usados na parte flash), hoje datados, e o formato de 2,5" (dito "de diâmetro", na verdade largura). O laboratório mostra um SSD de 4 TB. A aula é de 2017 e não fala de M.2 nem de NVMe. ([[wiki/sources/cs50-understanding-technology-hardware]])

## Key sources (adição 2026-12-07)

- [[wiki/sources/cs50-understanding-technology-hardware]]: SSD × HD × híbrido, finito em escritas
