---
type: concept
title: "Acessibilidade (em interfaces)"
aliases: ["a11y", "acessibilidade digital", "acessibilidade web", "design acessível", "design inclusivo", "accessibility"]
date_created: 2026-11-15
date_updated: 2026-12-04
source_count: 31
tags: [acessibilidade, a11y, ux, ui-design, wcag, contraste, alt-text, carga-cognitiva, html-semantico]
skill: ux-ui-mentor
status: stub
---

# Acessibilidade

Projetar para que qualquer pessoa use o produto, incluindo quem tem deficiência ou "imparidade" auditiva, motora ou cognitiva. O ponto de partida em [[wiki/sources/acessibilidade-wcag-contraste-textos-invisiveis-kiss-patterns]] é que "nós não somos quem vai utilizar aquele produto". O conceito "se agrega e muito" à usabilidade, e a referência é o [[wiki/concepts/wcag]].

## As quatro recomendações da aula

[[wiki/entities/nasser|Násser]] não tenta cobrir o WCAG inteiro ("muito texto e muitas leis") e fica com quatro pontos:

1. **[[wiki/concepts/contraste|Contraste de cor]]**: distinguir elementos, garantir legibilidade e guiar a jornada. Mire no mínimo em AA e reserve AAA para serviços de massa, como os de governo. Checkers: Contrast Ratio e [[wiki/entities/who-can-use]].
2. **Textos invisíveis**: descrições em imagens para o text-to-speech ([[wiki/concepts/texto-alternativo]]).
3. **[[wiki/concepts/kiss|KISS]]**: passo a passo, com [[wiki/concepts/feedback-do-sistema|feedback]], confirmação visual, ícones e cor bem usada.
4. **Patterns**: soluções consagradas reduzem a [[wiki/concepts/carga-cognitiva]] ([[wiki/concepts/padroes-de-interface]], [[wiki/concepts/lei-de-jakob]]). Para UI, os UI Kits e as guidelines das big techs.

Aulas anteriores do mesmo curso já tratavam a acessibilidade como contraste para idosos ([[wiki/sources/patterns-o-que-faz-uma-boa-ui-padroes]]), como "uso de patterns" e feedback ([[wiki/sources/principios-do-design-eixo-simetria-consistencia-simplicidade]]), como alt text ([[wiki/concepts/texto-alternativo]]) e como área de toque ([[wiki/concepts/area-clicavel]]).

## O que a aula não cobre

`[skill: ux-ui-mentor]` Os quatro princípios do WCAG são **POUR**: perceptível, operável, compreensível e robusto. A aula fica em perceptível (contraste, alt) e compreensível (KISS, patterns). Faltam três pontos de "operável" e "robusto":

- **Teclado e foco visível**: `outline: none` sem substituto viola o WCAG; o indicador de foco pede 3:1 contra o fundo.
- **Leitor de tela e semântica**: `<label>` em todo input, `aria-describedby` para erros, `aria-label` em ícone funcional.
- **Movimento**: respeitar `prefers-reduced-motion`.

Acessibilidade cognitiva (progressive disclosure, chunking, linguagem simples) "beneficia [...] todos em algum momento", o que dá razão ao argumento de KISS e patterns da aula.

## HTML semântico

`[external]` A aula de box model do [[wiki/entities/frontpush|FrontPUSH]] recomenda [[wiki/concepts/html-semantico|tags semânticas]] só pelo Google; o ganho mais documentado é de acessibilidade: header, nav, main e footer viram landmarks para leitores de tela (https://developer.mozilla.org/en-US/docs/Glossary/Semantics) ([[wiki/sources/box-model-tudo-e-caixa-tags-semanticas-padding-margin-border]]).

## Na NLW #1, dia 2 (Mayk Brito)

Em [[wiki/sources/nlw-1-dia-2-media-queries-formulario-javascript-ecoleta]], [[wiki/entities/mayk-brito|Mayk Brito]] tira o `outline` dos inputs mas avisa: "o importante é você colocar algum efeito visual para o cara saber que ele está no campo. Por isso que o Outline vem por padrão". `[external]` O `<label for>` da aula aponta para o `name`, não para o `id`, e o rótulo fica desassociado do campo (https://developer.mozilla.org/en-US/docs/Web/HTML/Element/label). Ver [[wiki/concepts/formulario-html]].

## Na NLW #1, dia 3 (Mayk Brito)

Em [[wiki/sources/nlw-1-dia-3-itens-de-coleta-modal-pagina-de-resultados-ecoleta]], [[wiki/entities/mayk-brito|Mayk Brito]] põe um `label` no campo de busca em vez de só o texto do layout, porque esse texto "não consegue ser lido pelos leitores". Esconde o texto "Fechar" com `font-size: 0.01px` para o leitor ainda achar o link. A fonte registra o que falta:
- itens clicáveis feitos de `li`, sem teclado;
- o modal sem foco nem Esc;
- texto escondido de jeito frágil;
- `h1` por card.

Ver [[wiki/concepts/modal]].

Em [[wiki/sources/nlw-1-diego-fernandes-dia-3-front-end-react-typescript-leaflet-ecoleta]]: acerto em `fieldset`/`legend` e no `alt` das imagens; erro nos itens de coleta como `li` com `onClick`, sem foco, teclado ou estado anunciado. O certo seria `button aria-pressed` ou checkbox.

## `order` e a ordem do HTML (FrontPUSH, módulo de Flexbox)

Em [[wiki/sources/frontpush-order-e-align-self]], [[wiki/entities/nasser|Násser]] usa `order` para mostrar o texto antes da ilustração no mobile. `[external]` O leitor de tela e o Tab seguem o HTML, não o `order`; o melhor é escrever o HTML na ordem de leitura e reordenar só o visual (WCAG 1.3.2 e 2.4.3: https://www.w3.org/WAI/WCAG21/Understanding/meaningful-sequence.html).

Em [[wiki/sources/nlw-1-diego-fernandes-dia-4-mobile-react-native-expo-ecoleta]], "no React Native nós não temos nenhum componente que ele tem um valor semântico [...] a gente não precisa de significado". No mobile, a semântica vai em `accessibilityRole`, `accessibilityLabel` e `accessibilityState`, que os itens de coleta não têm.

## Na NLW #2, dia 2 (Mayk Brito)

Em [[wiki/sources/nlw-2-dia-2-landing-page-grid-pagina-de-estudo-proffy]], o `label` "vai ajudar muito a acessibilidade", e tirar o outline "não é uma prática muito, muito adequada". O substituto (linha com `:focus-within::after`) cobre só o input; os select ficam sem indicador para quem navega com Tab. Ver [[wiki/concepts/indicador-de-foco]].

## Na NLW #2, dia 3 (Mayk Brito)

Em [[wiki/sources/nlw-2-dia-3-formulario-dar-aulas-javascript-proffy]], tirar o `id` dos campos de horário (para não duplicar ao clonar) desliga os labels "Das" e "Até" dos campos; o leitor de tela não anuncia o rótulo. Input dentro do label, ou ids únicos gerados no clone, mantêm a ligação.

## Link ativo (FrontPUSH, Sass aula 05)

Em [[wiki/sources/frontpush-nesting-aninhamento-sass]], o link da página atual fica rosa com uma classe `.active`. `[external]` Para leitor de tela, `aria-current="page"` no link; o estilo pode mirar o atributo e dispensar a classe.

## Na NLW #2, dia 1 (Diego Fernandes)

A raiz em porcentagem é defendida "principalmente também para acessibilidade", e o `alt` serve "para a gente descrever exatamente o que aquela imagem está querendo dizer". Ficam dois detalhes: o ícone do WhatsApp com `alt` repete o texto do botão (seria `alt=""`), e a linha de foco substitui o `outline` removido. Ver [[wiki/sources/nlw-2-diego-fernandes-dia-1-react-typescript-mobile-first-proffy]].

## Na NLW #2, dia 3 (Diego Fernandes)

Botão "Buscar" no lugar de submeter ao mudar o horário, porque "o botão seria muito melhor" para a acessibilidade; mas os horários repetem `id`/`htmlFor`, e a label da segunda linha aponta para o campo da primeira. Ver [[wiki/sources/nlw-2-diego-fernandes-dia-3-formulario-estado-axios-proffy]].

## Na NLW #2, dia 4 (Diego Fernandes)

O voltar do header é um `BorderlessButton` só com imagem, sem `accessibilityLabel`; as abas ganham rótulo pelo `tabBarLabel`. Ver [[wiki/sources/nlw-2-diego-fernandes-dia-4-mobile-react-native-expo-navegacao-proffy]].

Em [[wiki/sources/frontpush-dom-parte-3-eventos-addeventlistener-target-keydown]], o clique vai numa `div.box`, que não recebe foco nem responde a Enter e Espaço. Ação de interface vai num `<button>`.

## No Lighthouse (FrontPUSH, otimização aula 05)

Em [[wiki/sources/frontpush-google-pagespeed-core-web-vitals-acessibilidade-meta-tags]], a nota de acessibilidade do PageSpeed seria "basicamente tipografia", mais contraste, `alt` e tamanho de botão e input. A categoria roda o axe-core: contraste, `alt`, `label`, nome acessível, `lang`, ARIA, ordem de títulos e alvos de toque; tamanho de fonte não está entre as auditorias de acessibilidade.

## Texto visível não é auditoria de a11y (FrontPUSH, otimização aula 06)

Em [[wiki/sources/frontpush-relatorio-pagespeed-imagens-render-blocking-dom-regra-80-20]], "Garanta que o texto continue visível" é chamado de acessibilidade. É um aviso de desempenho sobre webfonts ([[wiki/concepts/webfonts]]); a categoria de acessibilidade do Lighthouse roda o axe-core.

## Movimento reduzido (FrontPUSH, otimização aula 07)

Em [[wiki/sources/frontpush-otimizacao-de-animacoes-pipeline-renderizacao-transform-opacity-compositor]], a animação só é cortada por desempenho no celular. Falta `@media (prefers-reduced-motion: reduce)` (no GSAP, `gsap.matchMedia()`) para quem tem vestibulopatia ou enxaqueca (WCAG 2.3.3).

## Grade de motion sem movimento reduzido (FrontPUSH, motion aula 01)

Em [[wiki/sources/frontpush-introducao-motion-design-css-animations-grade-do-curso]], a grade do mini curso de animação não cita `prefers-reduced-motion`. O slide tem um tópico "Vantagens e boas práticas motion" que a fala não detalha. WCAG 2.2.2 (Pause, Stop, Hide, A) e 2.3.3 (Animation from Interactions, AAA) ([[wiki/concepts/motion-design]]).

## Piscar, vermelho e movimento (FrontPUSH, motion aula 02)

Em [[wiki/sources/frontpush-como-usar-o-motion-vantagens-boas-praticas-pontos-de-atencao]], os recursos de atenção (vermelho, piscar, movimento) aparecem sem limites. `[external]` WCAG 1.4.1 (cor não é o único sinal), 3.3.1 (erro identificado em texto), 2.3.1 (até três flashes por segundo), 2.2.2 (pausar o que se move por mais de 5 s). `prefers-reduced-motion` segue fora do curso.

## Loops infinitos (FrontPUSH, básico CSS aula 03)

Em [[wiki/sources/frontpush-propriedade-animation-parte-1-keyframes-from-to-duration-direction-fill-mode]], [[wiki/entities/nasser|Násser]] deixa "infinite e alternate" na "grande maioria das minhas animações". `[external]` WCAG 2.2.2: movimento automático com mais de 5 s ao lado de outro conteúdo precisa de pausa; `animation-play-state: paused` ou `prefers-reduced-motion` resolvem ([[wiki/concepts/wcag]]).

## Três loops infinitos (FrontPUSH, básico CSS aula 05)

Em [[wiki/sources/frontpush-propriedade-animation-pratica-keyframes-parent-box-varias-animacoes]], três animações `infinite`, uma trocando de cor a cada segundo. Abaixo do limite de clarões da WCAG 2.3.1, mas sem pausa (2.2.2) e sem `prefers-reduced-motion`.

## Impedimento temporário e o mouse quebrado (Rocketseat, aulas 01 a 03)

O módulo de acessibilidade da [[wiki/entities/rocketseat]] ([[wiki/entities/joseph-oliveira|Joseph Oliveira]]) amplia a definição: acessibilidade é "tornar a experiência da Web melhor para todos", e o motivo para usá-la pode ser deficiência, preferência pessoal ou impedimento temporário. O exemplo é do instrutor: com o mouse quebrado, chegou ao site pelo teclado, mas não sabia onde estava ([[wiki/concepts/navegacao-por-teclado]], [[wiki/concepts/indicador-de-foco]]). A legenda serve a surdos, a quem está em lugar barulhento e a quem prefere ler ([[wiki/sources/rocketseat-acessibilidade-01-anexo-documento-acessibilidade]]). A aula 03 mostra a prática em sites reais: `lang`, logo SVG sem redundância, `aria-hidden` em ícone decorativo e `alt` gerado por IA no Facebook ([[wiki/concepts/aria]], [[wiki/concepts/tecnologia-assistiva]]).

## Key Sources

- [[wiki/sources/acessibilidade-wcag-contraste-textos-invisiveis-kiss-patterns]] — aula dedicada: nós não somos o usuário; contraste A/AA/AAA; textos invisíveis; KISS; patterns e guidelines
- [[wiki/sources/box-model-tudo-e-caixa-tags-semanticas-padding-margin-border]] — tags semânticas (motivo dado: SEO; ganho documentado: landmarks)
- [[wiki/sources/nlw-1-dia-2-media-queries-formulario-javascript-ecoleta]]: outline e foco; label for sem id
- [[wiki/sources/frontpush-css-classes-e-ids-seletores-link-style-css]]: `list-style: none` faz o Safari/VoiceOver deixar de anunciar a lista; ver [[wiki/concepts/listas-html]]
- [[wiki/sources/nlw-1-dia-3-itens-de-coleta-modal-pagina-de-resultados-ecoleta]]: label na busca; texto oculto; lacunas de teclado e foco
- [[wiki/sources/frontpush-intro-flexbox-flex-container-flex-item]]: `order` no slide do Flexbox; muda só a ordem visual `[external]`
- [[wiki/sources/frontpush-flex-direction-flex-wrap-flex-flow]]: `row-reverse`/`column-reverse` mudam só a ordem visual `[external]`
- [[wiki/sources/nlw-1-diego-fernandes-dia-3-front-end-react-typescript-leaflet-ecoleta]]: fieldset certo; li clicável inacessível
- [[wiki/sources/frontpush-order-e-align-self]]: `order` para reordenar texto e ilustração no mobile; a ordem lida continua a do HTML `[external]`
- [[wiki/sources/nlw-1-diego-fernandes-dia-4-mobile-react-native-expo-ecoleta]]: RN sem semântica não é RN sem acessibilidade
- [[wiki/sources/nlw-2-dia-2-landing-page-grid-pagina-de-estudo-proffy]]: NLW #2, dia 2: label, outline e foco no select
- [[wiki/sources/frontpush-mentoria-pratica-com-css-grid]]: mentoria de grid: reposicionar áreas muda só o visual, como `order` `[external]`
- [[wiki/sources/nlw-2-dia-3-formulario-dar-aulas-javascript-proffy]]: NLW #2, dia 3: labels soltos nos campos clonados
- [[wiki/sources/frontpush-nesting-aninhamento-sass]]: link ativo: `.active` × `aria-current`
- [[wiki/sources/nlw-2-diego-fernandes-dia-1-react-typescript-mobile-first-proffy]]: NLW #2, Diego, dia 1: rem, alt e linha de foco
- [[wiki/sources/nlw-2-diego-fernandes-dia-3-formulario-estado-axios-proffy]]: NLW #2, Diego, dia 3: botão Buscar; ids repetidos
- [[wiki/sources/nlw-2-diego-fernandes-dia-4-mobile-react-native-expo-navegacao-proffy]]: NLW #2, Diego, dia 4: botão de voltar sem rótulo
- [[wiki/sources/frontpush-dom-parte-3-eventos-addeventlistener-target-keydown]]: FrontPUSH, JavaScript aula 10: clique em div sem acesso pelo teclado
- [[wiki/sources/frontpush-google-pagespeed-core-web-vitals-acessibilidade-meta-tags]]: FrontPUSH, otimização aula 05: acessibilidade no PageSpeed
- [[wiki/sources/frontpush-relatorio-pagespeed-imagens-render-blocking-dom-regra-80-20]]: FrontPUSH, otimização aula 06: aviso de fonte classificado como a11y
- [[wiki/sources/frontpush-otimizacao-de-animacoes-pipeline-renderizacao-transform-opacity-compositor]]: FrontPUSH, otimização aula 07: falta prefers-reduced-motion
- [[wiki/sources/frontpush-introducao-motion-design-css-animations-grade-do-curso]]: FrontPUSH, mini curso de CSS Animations, aula 01: grade sem prefers-reduced-motion
- [[wiki/sources/frontpush-como-usar-o-motion-vantagens-boas-praticas-pontos-de-atencao]]: FrontPUSH, mini curso de CSS Animations, aula 02: cor, piscar e movimento sem limites
- [[wiki/sources/frontpush-propriedade-animation-parte-1-keyframes-from-to-duration-direction-fill-mode]]: FrontPUSH, mini curso de CSS Animations, básico CSS aula 03: infinite alternate como padrão × WCAG 2.2.2
- [[wiki/sources/frontpush-propriedade-animation-pratica-keyframes-parent-box-varias-animacoes]]: FrontPUSH, mini curso de CSS Animations, básico CSS aula 05: três loops infinitos sem pausa
- [[wiki/sources/rocketseat-acessibilidade-01-introducao-a-acessibilidade-na-web]]: Rocketseat, acessibilidade aula 01: impedimento temporário e o mouse quebrado
- [[wiki/sources/rocketseat-acessibilidade-01-anexo-documento-acessibilidade]]: Rocketseat, documento do Notion: "melhor para todos"; 12 critérios da WCAG 2.1
- [[wiki/sources/rocketseat-acessibilidade-02-guidelines-de-acessibilidade]]: Rocketseat, acessibilidade aula 02: WAI, POUR, níveis e `alt` vazio
- [[wiki/sources/rocketseat-acessibilidade-03-funcionalidades-da-web-acessivel]]: Rocketseat, acessibilidade aula 03: inspeção da WAI e do Facebook
