---
type: concept
title: "Exceção vs. Erro"
aliases: ["erro vs exceção", "exception vs error", "erro de domínio", "exceção de sistema"]
date_created: 2026-06-01
date_updated: 2026-12-02
source_count: 5
tags: [fundamentos, backend, resiliencia, dominio, excecao, nodejs]
skill: tech-mentor-backend
status: draft
---

# Exceção vs. Erro

Distinção fundamental para design de sistemas resilientes: nem toda falha é igual, e a estratégia de tratamento muda radicalmente dependendo da categoria.

## Definições

### Erro de domínio

**Previsível**. Faz parte do fluxo normal da aplicação. Pode acontecer a qualquer momento e a aplicação sabe como reagir.

Exemplos:
- Campo obrigatório não enviado
- Tipo de dado inválido (`"abc"` onde se espera número)
- Usuário não encontrado
- Produto fora de estoque
- Senha incorreta

**Como tratar:** retornar uma resposta de erro com status HTTP adequado (400, 404, 422, etc.). Não lançar exceção. A aplicação continua rodando normalmente.

### Exceção

**Imprevisível**. Fora do controle da aplicação. Indica que algo no ambiente ou em uma dependência externa falhou de forma inesperada.

Exemplos:
- Conexão com banco de dados falhou
- Sistema externo indisponível
- Falta de memória no servidor
- Sem conexão com a internet
- `JSON.parse` de dado corrompido vindo de fila

**Como tratar:** [[let-it-crash]] — responder o cliente afetado, executar [[graceful-shutdown]], deixar o orquestrador recriar a instância.

## Por que a distinção importa

Tratar exceções como erros de domínio (com `try/catch` e retorno de mensagem genérica) pode:

1. **Mascarar o problema**: a aplicação parece estar funcionando, mas está num estado corrompido
2. **Impedir o reinício**: sem o `process.exit`, o orquestrador nunca recria uma instância limpa
3. **Acumular estado ruim**: cada requisição sucessiva torna o estado mais corrompido

Tratar erros de domínio como exceções (derrubar a aplicação por senha incorreta) é destruir disponibilidade por motivos evitáveis.

## Tabela de decisão

| Situação | Categoria | Estratégia |
|---|---|---|
| Email inválido | Erro de domínio | Retorna 422 |
| Usuário não existe | Erro de domínio | Retorna 404 |
| Banco de dados fora do ar | Exceção | Let it Crash |
| Memória esgotada | Exceção | Let it Crash |
| JSON malformado (input do usuário) | Erro de domínio | Retorna 400 |
| JSON malformado (dado de fila interna) | Exceção | Let it Crash (dado inesperado) |

A última linha mostra que o mesmo tipo de evento pode ser erro ou exceção dependendo da **origem**: input do usuário é previsível, dado corrompido de uma fila interna não é.

## Relação com outros conceitos

- [[let-it-crash]] — estratégia para exceções
- [[graceful-shutdown]] — implementação do encerramento após exceção
- [[asynclocalstorage]] — permite responder o cliente correto quando exceção ocorre
- [[robustez-de-sistemas]] — sistemas robustos distinguem os dois e tratam cada um adequadamente

## Lançar para cima tem custo (Ousterhout)

[[wiki/sources/filosofia-do-design-de-software-cap-08-puxe-a-complexidade-para-baixo]] lembra que lançar uma exceção por não saber tratar a condição passa o problema para todos os chamadores. Não contradiz a distinção desta página: o capítulo fala de condições que o módulo poderia resolver sozinho, não de falhas de ambiente. Ver [[wiki/concepts/puxar-complexidade-para-baixo]] e [[wiki/concepts/definir-erros-para-fora-da-existencia]].

## A definição de Ousterhout é mais larga (2026-12-01)

O cap. 10 de *A Philosophy of Software Design* ([[wiki/sources/filosofia-do-design-de-software-cap-10-defina-os-erros-para-fora-da-existencia]]) chama de exceção "qualquer condição incomum que altere o fluxo normal de controle", com ou sem `throw`: argumentos inválidos do chamador, E/S que falha, rede, *bugs*. Cobre as duas categorias desta página. O `NoSuchParameter` da 10.7 seria erro de domínio aqui; lá é exceção, agregada num tratador de topo ([[wiki/concepts/agregacao-de-excecoes]]).

O livro também separa as duas categorias, com outras palavras: a exceção que aborta a requisição atual e segue para a próxima deve ser "claramente diferenciada das exceções que são fatais para todo o sistema" (10.7). E "mascarar" tem outro sentido lá: resolver a condição embaixo, como o TCP reenviando pacotes ([[wiki/concepts/mascaramento-de-excecoes]]). O "mascarar o problema" desta página, engolir a falha e seguir, é o que a 10.9 chama de ir longe demais.

## No JavaScript Ninja, semana 28 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-ajax-parte-4-tratamento-de-erros-throw-e-try-catch]], o vocabulário do JavaScript mistura os dois: a instrução `throw` lança uma exceção, e o valor lançado costuma ser um objeto `Error` (`SyntaxError`, `TypeError`...). A aula manda procurar "erros no MDN [...] vários tipos de exceções" ([[wiki/concepts/try-catch-javascript]]).

## Key sources

- [[wiki/sources/let-it-crash-nodejs-asynclocalstorage]] — distinção central da estratégia; exemplos concretos de cada categoria
- [[wiki/sources/design-by-contract-video]] — violação de pré-condição tratada como exceção/asserção ("remédio" do contrato)
- [[wiki/sources/filosofia-do-design-de-software-cap-08-puxe-a-complexidade-para-baixo]] — cap. 8: exceção lançada por comodidade como complexidade empurrada para cima
- [[wiki/sources/filosofia-do-design-de-software-cap-10-defina-os-erros-para-fora-da-existencia]] — cap. 10: definição larga de exceção, exceção que aborta a requisição vs. fatal, e o outro sentido de "mascarar"
- [[wiki/sources/javascript-ninja-ajax-parte-4-tratamento-de-erros-throw-e-try-catch]]: JavaScript Ninja, semana 28, vídeo 04: SyntaxError do JSON.parse, throw e try/catch
