---
type: concept
title: "Props (React)"
aliases: ["props", "propriedades", "propriedades de componente"]
date_created: 2026-11-16
date_updated: 2026-12-04
source_count: 12
tags: [react, componentes, typescript]
skill: tech-mentor-frontend
status: stub
---

# Props (React)

Entradas de um componente React, passadas como atributos JSX: `<Header title="Ecoleta" />`. Para [[wiki/entities/diego-fernandes]] ([[wiki/sources/nlw-1-diego-fernandes-dia-3-front-end-react-typescript-leaflet-ecoleta]]), são "atributos que a gente envia pro componente", como o `type` e o `value` de um `input`.

- **Só leitura:** o componente não altera as próprias props. Para dado que muda, usa-se [[wiki/concepts/useState|estado]] no pai e passa-se para baixo. Quando a prop muda, o filho re-renderiza (o exemplo da aula é `title={`Contador: ${counter}`}`).
- **Tipagem:** `interface HeaderProps { title: string }`, com `title?` para opcional. Sem a prop obrigatória: "Property title is missing". Na aula, `React.FC<HeaderProps>` ([[wiki/concepts/generics-typescript]]). Hoje o padrão é `function Header({ title }: HeaderProps)`, porque o `React.FC` injetava `children` implícito e caiu em desuso.
- **`children`** é a prop do conteúdo entre as tags. Callbacks como props (`onSelect`) fazem o filho avisar o pai.
- **`key` não é prop:** o React a consome para identificar itens de lista e não a repassa ao componente.

Relacionado: [[wiki/concepts/componentizacao]], [[wiki/concepts/jsx]].

Em [[wiki/sources/nlw-1-diego-fernandes-dia-5-upload-validacao-github-deploy-ecoleta]], a prop `onFileUploaded` é uma função: o filho chama, o pai atualiza o estado ([[wiki/concepts/levantamento-de-estado]]).

## Na NLW #2, dia 1 (Diego Fernandes)

`PageHeader` recebe `title` tipado por `interface PageHeaderProps` e `React.FC<PageHeaderProps>`, e o formulário de busca entra por `props.children`, "uma propriedade automática do React". Com os tipos do React 18, o `FC` perdeu o `children` implícito: o mesmo código pede `children?: React.ReactNode` na interface. Ver [[wiki/sources/nlw-2-diego-fernandes-dia-1-react-typescript-mobile-first-proffy]].

## Na NLW #2, dia 3 (Diego Fernandes)

`description?` opcional; `Input`/`Textarea`/`Select` com `extends InputHTMLAttributes<HTMLInputElement>` e `({ label, name, ...rest })` + `{...rest}`; `options` como prop no Select; `TeacherItem` recebendo `teacher` tipado por uma `interface Teacher` exportada. Ver [[wiki/sources/nlw-2-diego-fernandes-dia-3-formulario-estado-axios-proffy]].

## Na NLW #2, dia 4 (Diego Fernandes)

`PageHeaderProps { title: string }` com `React.FC`; `options` do navigator com `tabBarIcon: ({ color, size, focused }) => ...`, uma função recebida como prop. Ver [[wiki/sources/nlw-2-diego-fernandes-dia-4-mobile-react-native-expo-navegacao-proffy]].

## Na NLW #2, dia 5 (Diego Fernandes)

`headerRight?: ReactNode` para passar um ícone-botão ao header ("receber um componente como uma propriedade"); `favorited` booleano, com a frase invertida "é só não passar nada" (o atalho é escrever só o nome). Ver [[wiki/sources/nlw-2-diego-fernandes-dia-5-listagem-filtros-api-favoritos-mobile-proffy]].

## Key sources

- [[wiki/sources/nlw-1-diego-fernandes-dia-3-front-end-react-typescript-leaflet-ecoleta]]: Header com title, React.FC e interface
- [[wiki/sources/nlw-1-diego-fernandes-dia-5-upload-validacao-github-deploy-ecoleta]]: função como prop
- [[wiki/sources/nlw-2-diego-fernandes-dia-1-react-typescript-mobile-first-proffy]]: NLW #2, Diego, dia 1: title tipado e props.children no PageHeader
- [[wiki/sources/nlw-2-diego-fernandes-dia-3-formulario-estado-axios-proffy]]: NLW #2, Diego, dia 3: HTMLAttributes, rest/spread e teacher
- [[wiki/sources/nlw-2-diego-fernandes-dia-4-mobile-react-native-expo-navegacao-proffy]]: NLW #2, Diego, dia 4: title e tabBarIcon
- [[wiki/sources/nlw-2-diego-fernandes-dia-5-listagem-filtros-api-favoritos-mobile-proffy]]: NLW #2, Diego, dia 5: ReactNode como prop e booleano
- [[wiki/sources/frontpush-spa-componentes-estrutura-app-js-componentizacao]]: FrontPUSH, React aula 05: botão que recebe destino e cor "como se ele fosse uma função"

## No React: The Complete Guide (Maximilian Schwarzmüller)

[[wiki/entities/maximilian-schwarzmuller|Maximilian Schwarzmüller]] ([[wiki/sources/react-the-complete-guide-04-escrevendo-nosso-primeiro-codigo-react]]): o React "automaticamente me dá um argumento" na função, e "props simplesmente contém todos os atributos que eu adiciono ao meu próprio componente". `<Person name="Max" age="28" />` e `{props.name}`; o mesmo componente com Manu, 29, mostra a reutilização. `age="28"` chega como string.

### Key sources (adição 2026-12-04)

- [[wiki/sources/react-the-complete-guide-04-escrevendo-nosso-primeiro-codigo-react]]

## No React: The Complete Guide, módulo 03 (Maximilian Schwarzmüller)

- Um argumento com todos os atributos; cartão de props: "tem que bater", `this.props` em classe ([[wiki/sources/react-the-complete-guide-modulo-03-11-trabalhando-com-props]]).
- `props.children` para o conteúdo entre as tags ([[wiki/concepts/children-react]]) ([[wiki/sources/react-the-complete-guide-modulo-03-12-entendendo-a-propriedade-children]]).
- Função como prop (`click={this.switchNameHandler}`) para o filho mudar o state do pai ([[wiki/sources/react-the-complete-guide-modulo-03-18-passando-referencias-de-metodos]]).
- Props diferenciam maiúsculas, ao contrário de atributos HTML ([[wiki/sources/react-the-complete-guide-modulo-03-22-solucao-do-exercicio]]).

### Key sources (adição 2026-12-04, módulo 03)

- [[wiki/sources/react-the-complete-guide-modulo-03-11-trabalhando-com-props]]
- [[wiki/sources/react-the-complete-guide-modulo-03-12-entendendo-a-propriedade-children]]
- [[wiki/sources/react-the-complete-guide-modulo-03-18-passando-referencias-de-metodos]]
- [[wiki/sources/react-the-complete-guide-modulo-03-22-solucao-do-exercicio]]
