---
type: concept
title: "Database Index"
aliases: ["índice de banco de dados", "índice composto", "índice parcial"]
date_created: 2026-04-22
date_updated: 2026-12-04
source_count: 14
tags: [banco-de-dados, performance, postgresql, index, system-design]
skill: tech-mentor-system-design
status: stable
---

# Database Index

Estrutura de dados que acelera queries ao custo de overhead em escritas.

## Tipos

```sql
-- Simples
CREATE INDEX idx_orders_user_id ON orders(user_id);

-- Composto — otimiza WHERE user_id = ? AND status = ?
CREATE INDEX idx_orders_user_status ON orders(user_id, status);

-- Parcial — indexa apenas subset dos dados
CREATE INDEX idx_orders_pending ON orders(created_at)
WHERE status = 'pending';
```

## Diagnóstico

```sql
EXPLAIN ANALYZE SELECT * FROM orders WHERE user_id = '123';
-- Seq Scan       → full table scan → precisa de índice
-- Index Scan     → usando índice → OK
-- Index Only Scan → resposta direto do índice → melhor caso
```

## Regra

Indexe colunas em `WHERE`, `JOIN ON`, `ORDER BY`, `GROUP BY`. **Índice tem custo**: cada `INSERT`/`UPDATE`/`DELETE` atualiza todos os índices. Tabela com 15 índices faz 15x mais trabalho por escrita.

## A Estrutura Por Baixo

Índices em PostgreSQL/SQLite são implementados como [[wiki/concepts/arvore]] (B-tree por padrão). Entender essa estrutura explica por que criar/atualizar índices tem custo em escrita e por que a indexação é uma das partes genuinamente difíceis de reimplementar caso alguém tentasse construir um banco de dados do zero. Ver [[wiki/sources/sql-nao-e-banco-de-dados-uncle-bob]].

## Índice Como Custo da Consistência

Um exemplo concreto de por que índice tem custo: garantir uma constraint `UNIQUE` (ex.: e-mail de usuário) exige que o banco consulte um índice — tipicamente hash — antes de confirmar cada escrita, para saber se o valor já existe. Sem esse índice, a alternativa seria varrer todos os registros a cada escrita. Isso ilustra a contrapartida de performance que garantias de [[wiki/concepts/acid|consistência forte]] impõem. Ver [[wiki/sources/acid-vs-base-garantias-bancos-de-dados]].

## SQL Direto e Certeza sobre o Índice

Uma vantagem prática de escrever SQL diretamente em vez de depender de um ORM: quem escreve a query sabe com certeza se ela está batendo o índice ou não, em vez de confiar no que o ORM gerou por baixo. Ver [[wiki/sources/orm-sql-organizacao-regras-negocio-bancos-dados]].

## Operador vs. Engenheiro no Uso do Índice

[[wiki/sources/operador-de-crud-vs-engenheiro-repertorio]] resume a diferença de forma direta: "o operador de CRUD usa o índice, o engenheiro sabe por que ele existe" — citado como exemplo do tipo de conhecimento que fica invisível atrás de um ORM ou ferramenta que "só funciona".

## Índice Hash

Além de B-tree, existe o índice **hash** — mesma ideia de um [[wiki/concepts/hashmap]]: chave (hash do valor) aponta direto para o valor, complexidade média O(1). A limitação é rígida: só serve para igualdade exata (`=`). Não funciona para range, ordenação nem prefixo (`LIKE 'Augus%'` não bate num índice hash) — para esses casos, a B-tree continua sendo a escolha certa, mesmo sendo mais lenta que hash no caso de match exato puro. Ver [[wiki/sources/indice-de-banco-de-dados]].

## Índice Espacial

Fora do escopo de B-tree/hash/GIN, existe o índice **espacial**, para geolocalização e coordenadas (ex.: "restaurantes a 2km desta posição") — inútil fora desse caso de uso. Ver [[wiki/concepts/geohash]] e [[wiki/concepts/redis-geo]] para a técnica usada na prática (geohash + sorted set).

## GIN — Índice Invertido para Texto e Dados Semi-Estruturados

Nem todo índice é B-tree. `GIN` (Generalized Inverted Index) é o tipo de índice que o PostgreSQL usa para estruturar um [[wiki/concepts/indice-invertido|índice invertido]] — necessário para [[wiki/concepts/full-text-search|Full-Text Search]] (`GIN` sobre `to_tsvector(...)`) e também usado para `JSONB`/arrays. Sem esse índice, uma query com `to_tsvector(...) @@ to_tsquery(...)` recalcula o vetor de busca em tempo de execução a cada chamada — no exemplo registrado em [[wiki/sources/full-text-search-mysql-postgresql]], isso rodou **mais lento que o próprio `LIKE`** (139ms vs. 4,9ms) até o índice `GIN` ser criado, caindo então para ~0,3–0,8ms. O equivalente no MySQL é o `FULLTEXT INDEX`, consultado via `MATCH ... AGAINST`.

## Índice Também é Dado — Custo de Manutenção a Cada Escrita

Um índice composto (ex.: `account_id` + `created_at` para acelerar a tela de extrato) não é uma estrutura estática: qualquer `INSERT`/estorno que muda esses campos obriga o índice a se atualizar junto com a tabela. Isso reforça o "índice tem custo" já registrado acima — a pergunta de qual índice criar vem do padrão de acesso real (qual tela precisa responder rápido), não de indexar toda coluna por padrão. Ver [[wiki/concepts/buffer-pool]] para o porquê de o banco buscar páginas, não linhas isoladas — a mesma razão pela qual índices reduzem custo de leitura ao reduzir páginas tocadas. Ver [[wiki/sources/como-um-banco-de-dados-funciona-por-dentro]].

## Na NLW #1, dia 5 (Mayk Brito)

Em [[wiki/sources/nlw-1-dia-5-banco-de-dados-sqlite-cadastro-pesquisa-ecoleta]], a busca do Ecoleta usa `LIKE '%termo%'`. Com curinga no início, nenhum índice B-tree ajuda e o banco percorre a tabela inteira, o que é irrelevante com três registros e caro com milhões. `[skill: tech-mentor-data]` O B-tree só serve `LIKE 'abc%'`; para texto livre, use full-text search (FTS5 no SQLite).

## Key Sources

- [[wiki/sources/banco-de-dados]]
- [[wiki/sources/como-um-banco-de-dados-funciona-por-dentro]] — índice como dado que precisa de manutenção a cada escrita; ligação entre índice e páginas/buffer pool
- [[wiki/sources/sql-nao-e-banco-de-dados-uncle-bob]]
- [[wiki/sources/acid-vs-base-garantias-bancos-de-dados]] — índice hash como mecanismo de garantia de unicidade (e-mail único)
- [[wiki/sources/orm-sql-organizacao-regras-negocio-bancos-dados]]
- [[wiki/sources/escalar-leituras-banco-de-dados-entrevista-tier-s]] — índice como o **primeiro** degrau a checar antes de escalar leituras: tabela sem índice com milhões de linhas ~500ms → ~2ms com índice; junto com connection pooling resolve ~80% dos gargalos de entrevista. Exemplo do encurtador de URL: índice no `public_code` da query de redirecionamento
- [[wiki/sources/operador-de-crud-vs-engenheiro-repertorio]] — "operador usa o índice, engenheiro sabe por que ele existe"
- [[wiki/sources/full-text-search-mysql-postgresql]] — GIN como índice invertido para Full-Text Search; custo de rodar sem índice vs. com índice
- [[wiki/sources/indice-de-banco-de-dados]] — demonstração visual de B-tree se reordenando a cada inserção e busca resolvida em O(log n); índice hash (match exato, O(1), sem range) e índice espacial como tipos adicionais

- [[wiki/sources/decisoes-de-arquitetura-tradeoffs-e-contexto-bernardo-lobato]] — índice como solução mais barata para lentidão por consulta pesada, antes de cogitar quebrar a aplicação em serviços.
- [[wiki/sources/nlw-1-dia-5-banco-de-dados-sqlite-cadastro-pesquisa-ecoleta]]: LIKE com curinga inicial não usa índice

## Key sources (adição 2026-11-10)

- [[wiki/sources/lazy-load-eager-load-economia-dados-react-trpc]] — queries complexas indexadas para calcular regras por item, mesmo assim caras em eager

## Como exemplo de currículo (2026-12-04)

Em [[wiki/sources/curriculo-google-metodo-xyz-galego]], Galego usa uma otimização real como bullet [[wiki/concepts/metodo-xyz|XYZ]]: requisições de ~5 s para ~1 s "através da normalização e indexação de tabelas no Postgres", corrigido depois para indexar foreign keys. O índice é o que explica o ganho de leitura; ver a ressalva em [[wiki/concepts/normalizacao-de-dados]].

- [[wiki/sources/curriculo-google-metodo-xyz-galego]]

## No exemplo STAR (2026-12-04)

[[wiki/sources/metodo-star-galego]]: índices nas tabelas aparecem de novo como a Ação de um exemplo de currículo, junto com I/O assíncrono (15 → 2 min). O exemplo não separa quanto veio de cada mudança.

- [[wiki/sources/metodo-star-galego]]
