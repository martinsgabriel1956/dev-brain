---
type: concept
title: "EditorConfig"
aliases: [".editorconfig", "editor config", "editorconfig.org", "indent_style", "end_of_line", "insert_final_newline"]
date_created: 2026-12-02
date_updated: 2026-12-02
source_count: 1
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

## Key sources

- [[wiki/sources/javascript-ninja-array-like-e-editorconfig]]: JavaScript Ninja, semana 22, vídeo 04: .editorconfig na raiz, chaves principais, plugin por editor
