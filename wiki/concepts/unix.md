---
type: concept
title: "Unix"
aliases: ["UNIX"]
date_created: 2026-07-20
date_updated: 2026-12-02
source_count: 8
tags: [sistema-operacional, unix, servidor, cs-fundamentals, comunidade, open-source]
skill: cs-fundamentals
status: stub
---

# Unix

Um dos sistemas operacionais mais antigos, desenvolvido no final dos anos 60 pela AT&T como sistema multitarefa e multiusuário, voltado a servidores e computação de alto nível. Deu origem a muitos sistemas modernos, incluindo o [[wiki/concepts/linux]] (clone independente) e o [[wiki/concepts/bsd]] (descendente direto do código-fonte).

## Uso

Raramente usado por consumidores comuns — domínio de grandes corporações, bancos e centros de pesquisa. Exemplo citado: serviços nacionais de meteorologia usam sistemas baseados em Unix para processar grandes volumes de dados.

## Desvantagem

Licenciamento comercial caro — para uma empresa de 250 funcionários, o custo pode ultrapassar a casa das centenas de milhares de dólares.

## Origem como Subproduto e o Senso de Comunidade

Segundo [[wiki/sources/a-insanidade-de-ser-um-programador-hoje]], o Unix nasceu como subproduto: [[wiki/entities/ken-thompson]] queria um ambiente melhor para rodar o próprio jogo, *Space Travel*, na AT&T, e criou o Unix no processo. Depois de criado, não guardou para si — o sistema foi absorvido pela comunidade, que construiu em cima dele ao longo de décadas (incluindo os descendentes já documentados nesta página, [[wiki/concepts/linux]] e [[wiki/concepts/bsd]]). O mesmo Thompson criou o `grep` (busca recursiva de padrão de texto em arquivos) originalmente como comando privado seu, antes de virar ferramenta pública padrão. A fonte usa esse histórico como exemplo do que considera um traço raro da área de programação: pessoas compartilharem trabalho sem cobrar, permitindo que outras construam em cima — o mesmo padrão por trás do ecossistema moderno de bibliotecas open source.

## Chamada de Sistema como API e a Herança no REST

Segundo [[wiki/sources/historia-e-evolucao-das-apis-bernardo-lobato]], foi nos anos 70 que o Unix consolidou a "chamada de sistema" (system call) como forma padronizada de [[wiki/concepts/contrato-de-api|API]] entre um programa e o kernel — a filosofia de pequenas funções reutilizáveis e combináveis. A fonte credita explicitamente essa filosofia como influência de design em modelos posteriores, incluindo REST com JSON (registrado aqui como leitura do autor, sem citação formal da linhagem). Nos anos 80, o [[wiki/concepts/posix]] padronizou essas chamadas de sistema entre diferentes distribuições Unix, dando portabilidade real ao código C.

## Do teletype ao PTY

Os primeiros Unix rodavam em computadores enormes ligados a teletypes com várias sessões ([[wiki/concepts/tty-teletypewriter]]); o modelo sobrevive hoje como [[wiki/concepts/pty-pseudoterminal|PTY]] ([[wiki/sources/omxterm-terminal-web-pty-websocket-ssh-deploy-docker-traefik-otavio-miranda]]).

## E/S do Unix como interface profunda (Ousterhout)

[[wiki/sources/filosofia-do-design-de-software-cap-04-modulos-devem-ser-profundos]] (4.4 e 4.7) usa a E/S de arquivos do Unix como o exemplo de [[wiki/concepts/modulo-profundo]]. São cinco chamadas de sistema (`open`, `read`, `write`, `lseek`, `close`) com assinaturas simples sobre uma implementação de centenas de milhares de linhas, que cuida de representação em disco, diretórios, permissões, interrupções, escalonamento, cache e vários dispositivos. A implementação mudou radicalmente ao longo dos anos e as cinco chamadas não. O acesso sequencial é o padrão e o aleatório fica no `lseek`, que quem lê em sequência nem precisa conhecer: o caso comum é o mais simples.

A seção acima cita a filosofia Unix de "pequenas funções reutilizáveis e combináveis". Não contradiz o livro, mas "pequeno" muda de sentido: para Ousterhout, o que é pequeno é a interface, e a funcionalidade atrás dela é enorme.

## Exclusão de arquivo aberto (Ousterhout, cap. 10)

[[wiki/sources/filosofia-do-design-de-software-cap-10-defina-os-erros-para-fora-da-existencia]] (10.4) usa a exclusão de arquivos do Unix como exemplo de erro definido para fora da existência ([[wiki/concepts/definir-erros-para-fora-da-existencia]]). Excluir um arquivo aberto retorna sucesso: o nome sai do diretório, os processos que já o têm aberto seguem lendo e gravando, e os dados são liberados quando o último fecha. Dois erros somem: a exclusão não falha, e os processos que usam o arquivo não recebem exceção. Contraste com [[wiki/concepts/windows]].

## Key Sources

- [[wiki/sources/omxterm-terminal-web-pty-websocket-ssh-deploy-docker-traefik-otavio-miranda]] — origem TTY e sobrevivência como PTY
- [[wiki/sources/8-sistemas-operacionais-explicados]] — panorama comparativo de propósito e mercado
- [[wiki/sources/a-insanidade-de-ser-um-programador-hoje]] — origem do Unix como subproduto do jogo *Space Travel* de Ken Thompson; `grep` como exemplo de ferramenta privada que virou pública; senso de comunidade da área
- [[wiki/sources/comandos-basicos-linux-todo-dev-precisa-conhecer-galego]] — o `grep` criado por Thompson em uso cotidiano; conjunto de comandos Unix que devs e harnesses de IA rodam
- [[wiki/sources/historia-e-evolucao-das-apis-bernardo-lobato]] — chamada de sistema como API padronizada entre programa e kernel (anos 70) e sua influência de design sobre REST+JSON; POSIX como padronização de portabilidade (anos 80)
- [[wiki/sources/filosofia-do-design-de-software-cap-04-modulos-devem-ser-profundos]] — as cinco chamadas de E/S como exemplo canônico de interface profunda (4.4) e de caso comum simples (4.7)
- [[wiki/sources/filosofia-do-design-de-software-cap-10-defina-os-erros-para-fora-da-existencia]] — 10.4: exclusão de arquivo aberto como erro eliminado por definição
- [[wiki/sources/arquitetura-limpa-otavio-lemos-aula-9-programacao-orientada-a-objetos]]: struct FILE com ponteiros de função: drivers de IO como plugins do programa copy
