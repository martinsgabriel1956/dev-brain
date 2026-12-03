---
type: concept
title: "Git"
aliases: ["git", "git init", ".git", "controle de versão"]
date_created: 2026-08-11
date_updated: 2026-12-03
source_count: 12
tags: [git, controle-de-versao, cli, tech-mentor-leadership]
skill: tech-mentor-infra
status: stub
---

# Git

Sistema de controle de versão distribuído. Página guarda-chuva para os fluxos e comandos Git já documentados em detalhe em páginas específicas.

## git init e a pasta `.git`

Segundo [[wiki/sources/comandos-basicos-linux-todo-dev-precisa-conhecer-galego]], `git init` não cria nada visível, mas gera a pasta **oculta `.git`** (um diretório — `ls -l` mostra o `d`). É onde o Git guarda o estado do repositório: branch atual, arquivos staged, etc. Deletar `.git` obriga a reconfigurar o repositório do zero.

## Git ≠ GitHub

Segundo [[wiki/entities/andre-casciotti]] ([[wiki/sources/o-que-estudar-guia-para-iniciantes-andre-casciotti]]), **Git** é o sistema de versionamento em si — funciona mesmo só localmente, sem nenhum servidor remoto. **GitHub** é um repositório **descentralizado** onde uma empresa guarda seus fontes (às vezes on-premises, via GitHub Enterprise; o mecanismo por trás pode também ser GitLab, Bitbucket ou outro). Recomendação para quem está começando: aprender o *porquê* o Git funciona como funciona (o que cada comando realmente faz ao estado do repositório), não só decorar comandos.

## Páginas relacionadas

- [[wiki/concepts/git-flow]] · [[wiki/concepts/trunk-based-development]]
- [[wiki/concepts/rebase-vs-merge]] · [[wiki/concepts/atomic-commits]]
- [[wiki/concepts/comandos-basicos-linux]]

## Atomic commits e cherry-pick

[[wiki/sources/como-ser-otimo-programador-sem-usar-o-cerebro]] usa o Git como ferramenta de planejamento via commits atômicos ([[wiki/concepts/atomic-commits]]) e cita `cherry-pick` como motivo para o menor commit possível.

**Atualização 2026-10-26:** Versionar arquivos `.tf` mostra histórico e quem mudou a infraestrutura ([[wiki/concepts/infraestrutura-como-codigo]]).

## No FrontPUSH: por que versionar

Na aula de ambiente do [[wiki/entities/frontpush]] ([[wiki/sources/frontpush-configurando-o-ambiente-git-node-yarn-vs-code-extensoes]]), [[wiki/entities/nasser|Násser]] dá dois motivos para o Git: voltar a uma versão estável quando uma atualização sobe com bug, e organizar time em que cada um sobe um pedaço do código. Vale "mesmo que a gente esteja mexendo com HTML"; em time, "é obrigatório". GitHub e GitLab aparecem como "repositórios online" que usam o Git, o que reforça a distinção Git ≠ GitHub acima. Instalação: Git for Windows (com o Git Bash) antes do [[wiki/entities/vs-code]], para o editor detectá-lo; `sudo apt install git` no Linux. `[external]` A aula diz que o Git for Windows instala "um núcleo do Linux"; na verdade traz Bash e utilitários portados (MSYS2), sem kernel: https://gitforwindows.org/.

Em [[wiki/sources/nlw-1-diego-fernandes-dia-5-upload-validacao-github-deploy-ecoleta]]: `git init` no monorepo, `.gitignore`, `git remote add origin`, `git push origin master` e o conselho "um git commit para cada [...] feature". "O Git [...] chega a ser [...] tão importante quanto a linguagem de programação."

Em [[wiki/sources/frontpush-introducao-javascript-es6-ecmascript]], o Git volta a ser instalado na aula 02 do módulo de JavaScript, junto do VS Code e do Node.

## No JavaScript Ninja, semana 3, vídeo 03 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-metodos-de-objeto-continuacao]], o git aparece como ferramenta de entrega: dois remotes (`origin`, o fork; `upstream`, o curso), atualizar a master pelo upstream, `checkout -b` para uma branch por desafio, `add`, `commit -m`, `push origin` e pull request. "Você não vai editar direto na master" ([[wiki/concepts/fork-e-upstream]]).

## Não usar Git como erro de iniciante

[[wiki/entities/matheus-leandro-ferreira]]: não versione no Google Drive ou no OneDrive. Git não é só backup, é como acompanhar a evolução do projeto. O mínimo para o iniciante é commit, push, pull e branch. SVN ainda funciona, mas é antigo. Repositórios no [[wiki/entities/github]] servem de portfólio para recrutador.

## Log de commits como documentação (Ousterhout, cap. 16)

A 16.3 de [[wiki/sources/filosofia-do-design-de-software-cap-16-modificando-codigo-existente]] diz que o log de commits "raramente" é o lugar onde o desenvolvedor procura informação, e manda pôr no código o que importar no futuro. A 16.4 conta com o histórico de versão para outra coisa: descobrir o que aconteceu com um comentário central quando uma referência a ele quebra. A 16.5 pede revisar o diff antes de cada commit.

## Terminadores de linha e hook pre-commit (Ousterhout, cap. 17)

A 17.2 de [[wiki/sources/filosofia-do-design-de-software-cap-17-consistencia]] conta um projeto em que editores Unix e Windows trocavam os terminadores de linha de arquivos inteiros, e o diff mostrava tudo alterado. A solução foi um script executado antes de cada commit que barrava arquivos com *carriage returns* e, rodado à mão, os consertava. Hoje o Git resolve na configuração: `.gitattributes` com `* text=auto eol=lf` normaliza na entrada, e `core.autocrlf` faz a conversão por máquina `[external]` ([git-scm.com/docs/gitattributes](https://git-scm.com/docs/gitattributes)). Ver também [[wiki/concepts/editorconfig]].

## Key Sources

- [[wiki/sources/comandos-basicos-linux-todo-dev-precisa-conhecer-galego]]
- [[wiki/sources/o-que-estudar-guia-para-iniciantes-andre-casciotti]] — distinção Git (versionamento local) vs. GitHub (repositório descentralizado)
- [[wiki/sources/como-ser-otimo-programador-sem-usar-o-cerebro]] — commits atômicos e cherry-pick como motivo
- [[wiki/sources/migrations-flyway-spring-boot-versionamento-de-banco]] — mesma disciplina de histórico imutável aplicada ao banco: scripts versionados junto do código, com [[wiki/concepts/flyway-schema-history]]
- [[wiki/sources/introducao-ao-terraform-iac-devops]] — Introdução ao Terraform: versionamento da infra
- [[wiki/sources/frontpush-configurando-o-ambiente-git-node-yarn-vs-code-extensoes]]: Git for Windows, motivos para versionar (rollback e time)
- [[wiki/sources/nlw-1-diego-fernandes-dia-5-upload-validacao-github-deploy-ecoleta]]: fluxo básico até o push
- [[wiki/sources/frontpush-introducao-javascript-es6-ecmascript]]: FrontPUSH, JavaScript aula 01: Git na próxima aula
- [[wiki/sources/javascript-ninja-metodos-de-objeto-continuacao]]: JavaScript Ninja, semana 3, vídeo 03: remotes, branch por desafio, commit e push
- [[wiki/sources/aula-bonus-erros-de-devs-iniciantes-matheus-leandro-ferreira-galego]]: Git como erro de iniciante; mínimo commit/push/pull/branch
- [[wiki/sources/filosofia-do-design-de-software-cap-16-modificando-codigo-existente]] — 16.3–16.5: log não é documentação; histórico para rastrear comentário movido; diff antes do commit
- [[wiki/sources/filosofia-do-design-de-software-cap-17-consistencia]] — 17.2: script pre-commit contra carriage returns; diff poluído por terminadores de linha
