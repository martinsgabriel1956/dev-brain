---
type: concept
title: "Coesão"
aliases: ["cohesion", "alta coesão", "baixa coesão"]
date_created: 2026-04-25
date_updated: 2026-12-10
source_count: 10
tags: [coesao, software-design, clean-code, arquitetura]
skill: tech-mentor-backend
status: stub
---

# Coesão

Coesão mede o **quanto as responsabilidades dentro de uma unidade (função, classe, módulo) estão relacionadas entre si**.

Alta coesão = tudo dentro da unidade serve ao mesmo propósito.  
Baixa coesão = a unidade mistura responsabilidades não relacionadas.

## Exemplo

```typescript
// baixa coesão — mistura parsing, validação e envio de e-mail
function processarFormulario(dados: string) {
  const parsed = JSON.parse(dados);
  if (!parsed.email) throw new Error("Email obrigatório");
  sendEmail(parsed.email, "Bem-vindo!");
}

// alta coesão — cada função tem um foco claro
function parseFormulario(dados: string): FormData { ... }
function validarFormulario(form: FormData): void { ... }
function enviarBoasVindas(email: string): void { ... }
```

## Relação com acoplamento

O alvo de design é **alta coesão dentro de módulos + baixo [[acoplamento]] entre módulos**. São conceitos complementares, não substitutos.

- Alta coesão garante que mudanças ficam localizadas dentro de um módulo
- Baixo acoplamento garante que mudanças em um módulo não afetam outros

## Relações

- [[acoplamento]] — complemento direto: coesão (interno) + acoplamento (externo)
- [[metricas-de-acoplamento]] — como o lado "acoplamento" desse par é quantificado (instabilidade I = Ce/(Ca+Ce), abstração, distância da sequência principal)
- [[single-responsibility]] — SRP é a diretriz que leva a alta coesão
- [[efeito-colateral]] — unidades com baixa coesão tendem a ter efeitos colaterais espalhados
- [[wiki/concepts/granularidade-de-mudanca]] — o mesmo critério de coesão aplicado a mudanças organizacionais e de processo, não só a código

## God Object e Data Clumps: Baixa Coesão em Dois Formatos Opostos

[[wiki/sources/9-code-smells-como-identificar-codigo-ruim]] ilustra baixa coesão em duas direções opostas. Uma [[wiki/concepts/god-object|god object]] junta responsabilidades que deveriam estar separadas (autenticação + banco de dados + notificação na mesma classe) — coesão baixa por excesso de agrupamento indevido. Já um [[wiki/concepts/data-clumps|data clump]] é o oposto: variáveis que deveriam estar agrupadas (nome, e-mail, idade de um mesmo usuário) circulam soltas como parâmetros separados — coesão baixa por falta de agrupamento onde ele faria sentido. Os dois problemas usam o mesmo critério ("o que pertence junto deveria estar estruturalmente junto"), só que em direções contrárias.

## Além do Código: Coesão em Mudanças de Processo

O critério de coesão não se limita a funções e módulos. [[wiki/sources/3-dicas-colocar-conhecimento-em-pratica]] aplica o mesmo raciocínio a mudanças de processo ou tecnologia: ao separar uma mudança grande em partes menores, as partes precisam continuar fazendo sentido isoladamente — não é qualquer corte, é um corte coeso. Ver [[wiki/concepts/granularidade-de-mudanca]] para o desenvolvimento completo desse argumento.

## Coesão do Módulo via Bounded Context

[[wiki/sources/bounded-context-contextos-delimitados-bernardo-lobato]] liga coesão a bounded context: cada módulo mantém apenas o que interessa à sua responsabilidade (o suporte não carrega detalhes de produto de vendas). Ver [[wiki/concepts/bounded-context]].

Em [[wiki/sources/frontpush-modules-js-import-export-default]], `retângulo.js` junta só funções de retângulo e `string.js` só de string: coesão por arquivo, apresentada como "modularização de código JavaScript".

## Os quatro indícios de Ousterhout (cap. 9)

[[wiki/sources/filosofia-do-design-de-software-cap-09-melhor-juntos-ou-melhor-separados]] lista quando dois trechos devem ficar juntos: compartilham informação; são usados juntos, nos dois sentidos (o cache usa *hash table*, mas a tabela serve a muito mais); cabem numa categoria comum; um não se entende sem o outro. O livro não usa a palavra coesão, mas os indícios funcionam como definição operacional dela. Ver [[wiki/concepts/juntar-ou-separar]].

## Coesão e rigidez (curso de Otávio Lemos)

Em [[wiki/sources/arquitetura-limpa-otavio-lemos-aula-1-os-4-sintomas-de-um-sistema-podre]], a coesão define onde a feature mora: num sistema coeso, ela fica em um ou dois módulos e a mudança é local; num sistema pouco coeso, está espalhada e cada alteração toca vários módulos (rigidez). Ver [[wiki/concepts/sintomas-de-design-podre]].

## Coesão por ator (aula 12 de Otávio Lemos)

A aula liga o SRP à coesão, mas o critério do SRP não é "fazer uma coisa": é juntar o que responde ao mesmo ator e separar o que responde a atores diferentes ([[wiki/sources/arquitetura-limpa-otavio-lemos-aula-12-single-responsibility-principle]]).

## Decorador mantém o objeto coeso (Yegor Bugayenko)

[[wiki/sources/traits-e-mixins-nao-sao-oop-yegor-bugayenko]] contrasta dois jeitos de adicionar comportamento: o [[wiki/concepts/mixin-oop|mixin]] soma métodos à própria classe, que cresce e perde foco; o [[wiki/concepts/decorator-pattern|decorador]] põe a função nova em outro objeto, por cima, e o original continua pequeno e coeso.

## Key sources

- [[wiki/sources/acoplamento-abstracao-estado]]
- [[wiki/sources/3-dicas-colocar-conhecimento-em-pratica]] — coesão como critério para dividir mudanças de processo, não só código
- [[wiki/sources/9-code-smells-como-identificar-codigo-ruim]] — god object (agrupamento indevido) e data clumps (falta de agrupamento devido) como baixa coesão em direções opostas
- [[wiki/sources/bounded-context-contextos-delimitados-bernardo-lobato]] — módulo mantém só o que interessa ao seu contexto
- [[wiki/sources/vertical-slice-organizar-codigo-por-funcionalidade-bernardo-lobato]] — alta coesão como benefício do Vertical Slice: todo o código de uma funcionalidade agrupado na slice
- [[wiki/sources/frontpush-modules-js-import-export-default]]: FrontPUSH, JavaScript aula 17: módulos coesos por assunto
- [[wiki/sources/filosofia-do-design-de-software-cap-09-melhor-juntos-ou-melhor-separados]] — cap. 9: quatro indícios de que dois trechos pertencem juntos
- [[wiki/sources/arquitetura-limpa-otavio-lemos-aula-1-os-4-sintomas-de-um-sistema-podre]] — feature concentrada vs. espalhada; coesão contra a rigidez
- [[wiki/sources/arquitetura-limpa-otavio-lemos-aula-12-single-responsibility-principle]]: aula 12: coesão pelo critério do ator
- [[wiki/sources/traits-e-mixins-nao-sao-oop-yegor-bugayenko]] — mixin incha a classe; decorador preserva coesão
