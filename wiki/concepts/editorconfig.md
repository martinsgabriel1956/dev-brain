---
type: concept
title: "EditorConfig"
aliases: [".editorconfig", "editor config", "editorconfig.org", "indent_style", "end_of_line", "insert_final_newline"]
date_created: 2026-12-02
date_updated: 2026-12-04
source_count: 4
tags: [ferramentas, editor, padronizacao, code-style, indentacao]
skill: lang-dynamic
status: stub
---

# EditorConfig

Arquivo `.editorconfig` que diz ao editor como formatar o básico de cada tipo de arquivo, igual para todos do time, qualquer que seja o editor `[external]` ([editorconfig.org](https://editorconfig.org/)):

```ini
root = true

[*]
end_of_line = lf
insert_final_newline = true
charset = utf-8

[*.js]
indent_style = space
indent_size = 4

[Makefile]
indent_style = tab
```

O editor procura `.editorconfig` subindo de pasta até achar um com `root = true`; as seções são globs, e a última que casa vence. Cobre só o que o editor faz ao digitar e salvar (indentação, fim de linha, espaços no fim, charset). Estilo de código fica com formatter e linter: Prettier lê o `.editorconfig` para os valores em comum `[external]`.

**Suporte:** JetBrains, Visual Studio, GitHub (na visualização) e Neovim leem nativo; VS Code, Sublime Text e outros precisam de plugin `[external]`.

## No JavaScript Ninja, semana 22, vídeo 04 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-array-like-e-editorconfig]], "não tem nada a ver com o JavaScript", mas cria "alguns padrões": fim de linha LF, final de linha, charset UTF-8, espaço com tamanho 4 para JS e tab para outros. Entra no repositório do curso a partir do desafio 22, junto com a promessa de "um padrão de codificação [...] até o final do curso".

## Terminadores de linha como convenção imposta (Ousterhout, cap. 17)

A 17.2 de [[wiki/sources/filosofia-do-design-de-software-cap-17-consistencia]] conta a guerra de terminadores de linha (Unix × Windows) num projeto do autor, resolvida com um script pre-commit. `end_of_line = lf` no `.editorconfig` ataca a mesma causa no editor, antes do commit; a checagem no hook ou no `.gitattributes` continua sendo o que impõe ([[wiki/concepts/git]]). Ver [[wiki/concepts/consistencia-no-design-de-software]].

## No JavaScript Ninja, aula bônus (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-uglifyjs-parte-1]], o projeto de exemplo começa só com um `.editorconfig`, para "ficar padrão para todos os projetos": "sempre utilize". Em [[wiki/sources/javascript-ninja-objetos-garbage-collection-e-encerramento]], o passo seguinte é o [[wiki/concepts/linter]], que cobre estilo de código, não só de editor.

## Key sources

- [[wiki/sources/javascript-ninja-array-like-e-editorconfig]]: JavaScript Ninja, semana 22, vídeo 04: .editorconfig na raiz, chaves principais, plugin por editor
- [[wiki/sources/filosofia-do-design-de-software-cap-17-consistencia]] — 17.2: terminadores de linha Unix × Windows; convenção imposta por ferramenta
- [[wiki/sources/javascript-ninja-uglifyjs-parte-1]]: JavaScript Ninja, aula bônus, vídeo 02: projeto começa com .editorconfig
- [[wiki/sources/javascript-ninja-objetos-garbage-collection-e-encerramento]]: JavaScript Ninja, aula bônus, vídeo 06: linters além do editorconfig
