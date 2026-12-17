---
type: concept
title: "Windows"
aliases: ["Microsoft Windows", "Windows OS"]
date_created: 2026-07-20
date_updated: 2026-12-17
source_count: 3
tags: [sistema-operacional, windows, desktop, cs-fundamentals]
skill: cs-fundamentals
status: stub
---

# Windows

Sistema operacional de desktop da Microsoft, lançado pela primeira vez em 1985 (Windows 1.0) como interface gráfica sobre o MS-DOS. É o sistema mais amplamente utilizado do mundo, com versões marcantes como Windows 95, XP, 7, 10 e 11.

## Vantagens

- Roda em praticamente qualquer PC/notebook de qualquer fabricante — ampla compatibilidade de hardware.
- Executa uma faixa larga de cargas: jogos pesados, escritório, programação.
- Interface amigável, baixa barreira de entrada para iniciantes.

## Desvantagens

- Requisitos de sistema pesados deixam hardware antigo/fraco lento.
- Atualizações frequentes e por vezes invasivas (loops de atualização).
- Maior alvo de vírus e malware por ser o SO mais instalado do mundo.
- Kernel panic do Windows é a Tela Azul da Morte (BSOD) — ver [[wiki/concepts/kernel]].

## Kernel

Windows NT é um [[wiki/concepts/kernel|kernel]] híbrido (monolítico com elementos de microkernel).

## Exclusão de arquivo em uso (Ousterhout, cap. 10)

[[wiki/sources/filosofia-do-design-de-software-cap-10-defina-os-erros-para-fora-da-existencia]] (10.4) usa o Windows como contraexemplo: não deixa excluir um arquivo aberto por um processo, e o usuário precisa achar e encerrar o processo, ou reiniciar a máquina. O [[wiki/concepts/unix]] adia a liberação dos dados e retorna sucesso. `[external]` O quadro mudou em parte: `DeleteFile` marca o arquivo para exclusão quando o último descritor fecha (se ele foi aberto com compartilhamento de exclusão), e desde o Windows 10 1709 o NTFS aceita exclusão com semântica POSIX, igual à do Unix (https://learn.microsoft.com/en-us/windows/win32/api/winbase/nf-winbase-deletefile, https://learn.microsoft.com/en-us/windows-hardware/drivers/ddi/ntddk/ns-ntddk-_file_disposition_information_ex). Que virou o padrão no 1903 só aparece em fonte secundária; não verificado.

## Windows 95: atrasado e bem-sucedido

Fowler usa o Windows 95 como contraexemplo para quem mede sucesso por prazo: atrasou muito e foi um enorme sucesso para os negócios da Microsoft [[wiki/sources/what-is-failure-martin-fowler]]. Ver [[wiki/concepts/sucesso-de-projeto-de-software]].

## Key Sources

- [[wiki/sources/8-sistemas-operacionais-explicados]] — panorama comparativo de propósito e mercado
- [[wiki/sources/filosofia-do-design-de-software-cap-10-defina-os-erros-para-fora-da-existencia]] — 10.4: recusa de excluir arquivo em uso como contraexemplo; semântica POSIX opcional desde o Windows 10 1709
- [[wiki/sources/what-is-failure-martin-fowler]] — Windows 95 como projeto atrasado e bem-sucedido
