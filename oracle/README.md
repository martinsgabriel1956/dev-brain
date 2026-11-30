# Oracle

MCP server que expõe busca RAG (Retrieval-Augmented Generation) sobre a wiki pessoal do `dev-brain`. Qualquer client MCP compatível com transporte HTTP (Claude Web, Claude Desktop, Claude Code, Cowork) pode se conectar e consultar o conteúdo ingerido, recebendo trechos relevantes com a fonte de origem para basear a resposta.

## Como funciona

1. Um script de ingestão lê os arquivos `.md`/`.pdf`/`.epub` de `wiki/` e `raw/`, quebra o texto em chunks por seção (cada chunk começa com `Título (aliases) > Seção > Subseção`, para continuar dizendo do que trata depois de recortado; seções que são só listas de links, como `Key Sources`, ficam de fora), gera embeddings via API da OpenAI e grava tudo num arquivo SQLite (`brain.db`) com a extensão `sqlite-vec`. É incremental: arquivos com o mesmo SHA-256 da última execução são pulados e arquivos apagados do disco saem do banco.
2. O servidor MCP expõe `search_wiki(query, top_k, include_raw)`, uma busca **híbrida**: ranking vetorial (similaridade de cosseno, `vec_distance_cosine`) + ranking por palavra-chave (FTS5/BM25, sem diferenciar acento e caixa), fundidos com Reciprocal Rank Fusion. Vetores pegam paráfrases; palavras-chave pegam termos exatos (`splice`, nomes de API) que o embedding dilui. Busca **só em `wiki/`** por padrão; `include_raw=True` inclui as transcrições de `raw/` (para citação literal, ou quando a wiki não cobre o tema). Devolve 8 resultados por padrão (`SEARCH_TOP_K`); os k resultados são **k páginas diferentes** (o melhor chunk de cada): uma página longa não ocupa várias vagas, e o resto dela está a um `get_page` de distância. Cada trecho volta com a fonte e por qual caminho foi encontrado; e `get_page(page)`, que devolve o texto inteiro de qualquer fonte que a busca retorna (`wiki/...` ou `raw/...`, inclusive PDF e EPUB).
3. **Learning Engine** (revisão espaçada): cada página de `wiki/concepts/` é um cartão. `record_review(concept, grade)` registra como você se saiu (0–5) e agenda a próxima revisão com SM-2; `next_reviews(limit)` lista o que venceu hoje. Um conceito entra no deck na primeira vez que é revisado. Só a primeira revisão do dia conta: uma segunda chamada no mesmo dia (retry do client, modelo repetindo a tool) não mexe no agendamento. Cada revisão contada fica em `review_log`, só de inserção, que é o histórico da sua evolução. "Dia" é o do fuso do servidor (`TZ` na unit do systemd). As perguntas são escritas pela LLM do client a partir da página (`get_page`); o servidor só guarda o agendamento.
4. **Tutor:** a metodologia de ensino vive em `instructions.md` e é enviada a todo client no momento da conexão (campo `instructions` do MCP), então Claude, ChatGPT, Codex e Gemini seguem o mesmo método sem cada um ter seu system prompt. Dois prompts MCP iniciam sessões prontas: `revisar` (revisões vencidas) e `estudar(tema)`; no Claude Code aparecem como `/mcp__oracle__revisar` e `/mcp__oracle__estudar`. Editou o `.md`? `sudo systemctl restart oracle`.
5. Quem gera a resposta final em linguagem natural é a LLM do client que chamou a tool (Claude Web, Code, etc.) — o servidor não gera texto, só recupera contexto. É RAG puro, sem geração no lado do servidor.
6. O endpoint HTTP é protegido por um bearer token (`ORACLE_API_KEY`) — sem ele, todo request recebe 401.

## Decisões e motivações

| Decisão | Motivação |
|---|---|
| **Arquitetura: MCP server central** (em vez de conectar Claudes entre si) | Não existe comunicação Claude-para-Claude nativa entre superfícies diferentes (Web, Mobile, Code, Cowork). Um MCP server centraliza a lógica e o estado numa única fonte de verdade; cada client se conecta a ele de forma independente. |
| **Transporte HTTP** (`streamable-http`), não stdio | stdio só funciona para processos locais. Para Web e outras superfícies remotas acessarem o mesmo server, é necessário um endpoint HTTP público. |
| **Python** | Ecossistema de RAG/embeddings mais maduro que Node para esse tipo de pipeline (SDK oficial do MCP, `sqlite-vec`, `tiktoken`), e o projeto é greenfield — sem legado a considerar. |
| **SQLite + `sqlite-vec`** num arquivo local da VPS (antes: Turso) | Servidor e banco na mesma máquina: sem rede entre eles, sem fornecedor extra, sem token de banco. Busca por força bruta leva milissegundos no volume de uma wiki pessoal (~dezenas de milhares de chunks); índice ANN seria otimização prematura. WAL permite o ingest escrever enquanto o servidor lê. |
| **8 resultados por busca**, não 5 | As 3 falhas que sobraram com 5 resultados estavam todas em 6º lugar (disputa de vocabulário: "login", "URL", negação). Com 8, hit de 88% para 100%, ao custo de ~3 trechos a mais por chamada, que a LLM do client filtra. Reranking exigiria modelo local ou API paga para o mesmo ganho. |
| **Busca só na wiki por padrão**, `raw/` sob demanda | Cada transcrição de `raw/` tem um resumo em `wiki/sources/`: o mesmo conteúdo indexado duas vezes, e a versão bruta (mais longa e repetitiva) tomava o topo das páginas curadas. Medido com `eval_search.py`: hit@5 de 88% para 96% e MRR de 0,68 para 0,75 só com a wiki. `raw/` continua indexado (para `include_raw`) e legível pelo `get_page`. |
| **Busca híbrida (vetor + FTS5) com RRF**, não só vetorial | Busca puramente vetorial devolvia listas de backlinks que citavam o termo em vez da página que o explica, com similaridade ~0.5. FTS5 já vem no SQLite (zero dependência), e RRF funde rankings sem precisar calibrar escalas de score diferentes. |
| **OpenAI `text-embedding-3-small`** para embeddings, em vez de Voyage AI (recomendação oficial da Anthropic) | A Anthropic não tem modelo de embedding próprio — recomenda Voyage AI como parceira. Optou-se por manter o custo mínimo: `text-embedding-3-small` custa ~$0.02/1M tokens, e o volume de conteúdo pessoal (milhares de artigos) gira em torno de centavos de dólar no total. |
| **Ingestão na VPS via cron, sem CI** | A VPS dá `git pull` periodicamente e roda `ingest.py`. Como o ingest é incremental, cada execução só paga embeddings dos arquivos que mudaram. |
| **VPS (Hostinger KVM 1) com systemd + Caddy** (antes: Railway) | Custo fixo e máquina própria. systemd mantém o processo vivo; Caddy faz HTTPS automático (Let's Encrypt) e é o único exposto à internet — o servidor Python escuta só em `127.0.0.1`. Sem Docker: um processo Python não precisa de container numa máquina dedicada. |
| **Auth via bearer token estático**, não OAuth | Uso pessoal, um único "client" (você, em diferentes superfícies). Um token fixo comparado no header já corta acesso não autorizado ao endpoint público; OAuth completo seria complexidade sem benefício aqui. |
| **RAG puro (sem geração no servidor)** | O servidor só recupera e retorna contexto relevante; a resposta em linguagem natural é responsabilidade da LLM que chamou a tool. Mantém o server simples e desacoplado de qual modelo está consultando. |

### Trade-offs conhecidos

- **Mobile (app Claude) não tem suporte a MCP custom** no momento — essa superfície fica de fora do alcance do oráculo.
- **Token único e estático**, sem rotação ou escopo por client. Suficiente para uso pessoal; se mais gente precisar de acesso, migrar para um token por client ou OAuth.

## Estrutura do projeto

```
oracle/
  config.py        # variáveis de ambiente e parâmetros (banco, porta, embedding, chunking)
  db.py            # SQLite + sqlite-vec: schema, troca atômica de chunks por fonte, busca
  chunking.py      # quebra de texto em chunks com overlap (tiktoken)
  ingest.py        # ingestão incremental: wiki/ e raw/ -> embeddings -> brain.db
  instructions.md  # metodologia do tutor, enviada aos clients via MCP instructions
  learning.py      # Learning Engine: SM-2, reviews + review_log, resolução segura de páginas (wiki/ e raw/)
  server.py        # servidor MCP (FastMCP): tools search_wiki, get_page, next_reviews, record_review; prompts revisar, estudar
  eval_search.py   # mede a busca (hit@1, hit@5, MRR) por modo: vetor, palavra-chave, híbrida
  eval_questions.jsonl  # perguntas de avaliação com as páginas esperadas
  test_ingest.py   # self-check sem rede: python test_ingest.py
  test_learning.py # self-check sem rede: python test_learning.py
  .env.example     # variáveis necessárias
```

## Rodar localmente

```bash
python3 -m venv .venv && .venv/bin/pip install .
cp .env.example .env              # preencha OPENAI_API_KEY e ORACLE_API_KEY
.venv/bin/python ingest.py --source wiki   # ou raw / all
.venv/bin/python server.py                 # 127.0.0.1:8000 (mude com PORT=...)
```

`ORACLE_API_KEY` é um token que você escolhe: `openssl rand -hex 32`.

## Deploy na VPS (Ubuntu 24.04)

Convenções abaixo: `<IP>` é o IP da VPS, `<DOMINIO>` é o host público (um subdomínio seu com registro A apontando para `<IP>`, ou `<IP>.sslip.io` se não tiver domínio), `voce` é o seu usuário de login (marcador: troque pelo nome que quiser, ex.: `gabriel`).

### 1. Usuário de login e SSH só por chave

```bash
ssh root@<IP>
adduser voce && usermod -aG sudo voce
rsync --archive --chown=voce:voce ~/.ssh /home/voce   # copia a chave autorizada do root
```

Abra **outro terminal** e confirme que `ssh voce@<IP>` + `sudo -v` funcionam antes de seguir. Depois:

```bash
sudo tee /etc/ssh/sshd_config.d/00-hardening.conf <<'EOF'
PasswordAuthentication no
PermitRootLogin no
EOF
sudo sshd -t && sudo systemctl restart ssh
```

O prefixo `00-` importa: o sshd usa o **primeiro** valor que encontra, e imagens de VPS costumam trazer um `50-cloud-init.conf` com `PasswordAuthentication yes`.

### 2. Firewall e atualizações

```bash
sudo ufw allow OpenSSH && sudo ufw allow 80,443/tcp && sudo ufw enable
sudo apt update && sudo apt upgrade -y
systemctl status unattended-upgrades   # já vem ativo no Ubuntu: patches de segurança automáticos
```

A porta 8000 **não** é liberada: só o Caddy fala com o servidor Python.

### 3. Usuário do serviço e código

O app roda com um usuário de sistema sem login e sem sudo — se o processo for comprometido, o estrago fica preso nele.

```bash
sudo apt install -y git python3-venv
sudo adduser --system --group --home /srv/oracle oracle
sudo -u oracle bash          # daqui até o passo 5, tudo roda como "oracle"
cd ~                         # /srv/oracle
mkdir -m 700 .ssh && ssh-keygen -t ed25519 -N "" -f .ssh/id_ed25519
cat .ssh/id_ed25519.pub
```

Cole a chave pública em **GitHub → repo → Settings → Deploy keys** (sem marcar "write access"). Ela só lê este repo.

```bash
git clone git@github.com:<usuario>/dev-brain.git ~/dev-brain   # aceite o fingerprint do GitHub
cd ~/dev-brain/oracle
python3 -m venv .venv && .venv/bin/pip install .
```

### 4. Segredos

Ainda como `oracle`, em `~/dev-brain/oracle`:

```bash
umask 077   # o arquivo nasce legível só pelo dono
cat > .env <<'EOF'
OPENAI_API_KEY=...
ORACLE_API_KEY=...
DB_PATH=/srv/oracle/brain.db
PUBLIC_HOST=<DOMINIO>
EOF
```

`PUBLIC_HOST` é obrigatório atrás do Caddy: o SDK do MCP só aceita `Host` de localhost por padrão (proteção contra DNS rebinding) e responde `Invalid Host header` para qualquer outro.

O `.env` é ignorado pelo git; o banco fica fora do repo para o `git pull` nunca tocar nele.

### 5. Primeira ingestão

```bash
.venv/bin/python ingest.py
exit   # volta para o seu usuário
```

A primeira vez embeda tudo (custa menos de US$ 1); as próximas só o que mudou.

### 6. Serviço (systemd)

```bash
sudo tee /etc/systemd/system/oracle.service <<'EOF'
[Unit]
Description=Oracle MCP server
After=network-online.target
Wants=network-online.target

[Service]
User=oracle
WorkingDirectory=/srv/oracle/dev-brain/oracle
ExecStart=/srv/oracle/dev-brain/oracle/.venv/bin/python server.py
Restart=on-failure
NoNewPrivileges=true
# "today" for spaced repetition: without this the VPS clock (UTC) rolls the day over at 21h in Brasília
Environment=TZ=America/Sao_Paulo

[Install]
WantedBy=multi-user.target
EOF
sudo systemctl daemon-reload && sudo systemctl enable --now oracle
curl -i -X POST http://127.0.0.1:8000/mcp     # esperado: 401
journalctl -u oracle -f                         # logs
```

### 7. HTTPS (Caddy)

```bash
sudo apt install -y caddy
echo '<DOMINIO> {
    reverse_proxy 127.0.0.1:8000
}' | sudo tee /etc/caddy/Caddyfile
sudo systemctl reload caddy
curl -i -X POST https://<DOMINIO>/mcp           # esperado: 401, agora com TLS
```

O Caddy emite e renova o certificado sozinho. Se falhar, quase sempre é DNS ainda não propagado ou porta 80 fechada.

### 8. Ingestão automática (cron)

Antes de agendar, rode o comando na mão; se falhar aqui, falharia calado no cron:

```bash
sudo -u oracle bash -c 'cd /srv/oracle/dev-brain && git pull -q --ff-only && cd oracle && .venv/bin/python ingest.py'
```

Depois grave o crontab do `oracle` (substitui o crontab inteiro dele, que só tem este job):

```bash
sudo crontab -u oracle - <<'EOF'
*/15 * * * * flock -n /srv/oracle/ingest.lock sh -c 'cd /srv/oracle/dev-brain && git pull -q --ff-only && cd oracle && .venv/bin/python ingest.py' >> /srv/oracle/ingest.log 2>&1
EOF
sudo crontab -u oracle -l   # confere
```

- `flock -n`: se a execução anterior ainda estiver rodando (ingest grande), esta é pulada em vez de embedar os mesmos arquivos em paralelo. O kernel solta a trava quando o processo termina, mesmo se cair; o arquivo `ingest.lock` continuar existindo é normal.
- `sh -c '...'`: faz o redirecionamento cobrir o `git pull` também; sem isso, erros do pull iriam para o e-mail do cron (inexistente) e sumiriam.
- `git pull --ff-only`: só avança a `main`; nunca cria merge na VPS.

O servidor lê o banco ao vivo: conteúdo novo aparece na busca sem reiniciar nada. Para acompanhar (o log é do `oracle`, por isso o `sudo`):

```bash
sudo tail -f /srv/oracle/ingest.log
```

### 9. Conectar os clients

```bash
claude mcp add --scope user --transport http oracle https://<DOMINIO>/mcp --header "Authorization: Bearer <ORACLE_API_KEY>"
```

Sem `--scope user` o registro vale só para a pasta onde o comando rodou, e um registro local tem prioridade sobre o de usuário: ao trocar o token, a pasta com o registro antigo continuaria usando o token velho.

Clients que não deixam configurar header fixo (ex.: conectores custom de algumas interfaces web) precisam de OAuth — ver trade-offs acima.

### Atualizar o código

Trocou `EMBEDDING_MODEL` em `config.py`? Não precisa fazer nada além do deploy: o banco guarda qual modelo gerou os vetores, e o ingest seguinte apaga os antigos e reprocessa tudo (vetores de modelos diferentes não são comparáveis).

Mudou o jeito de quebrar chunks? Aumente `CHUNKING_VERSION` em `config.py`: a versão entra no hash dos arquivos, então o próximo ingest reprocessa tudo uma vez (alguns minutos e centavos de embedding; o `flock` do cron evita execuções sobrepostas enquanto isso).

O cron só atualiza conteúdo. Mudou algum `.py`:

```bash
sudo systemctl restart oracle
```

Mudou `pyproject.toml`: rode `sudo -u oracle /srv/oracle/dev-brain/oracle/.venv/bin/pip install /srv/oracle/dev-brain/oracle` antes do restart.

### Backup

O `brain.db` tem duas naturezas:

- `documents` e `sources`: **derivadas** do repo. Perdeu? Rode `ingest.py` e elas voltam.
- `reviews` e `review_log`: **seu histórico de estudo**. Não existem em nenhum outro lugar, então precisam de backup.

Por isso o backup copia só essas duas tabelas (`.dump 'review%'`), um dump SQL de poucos KB. Instale o CLI do SQLite (como `voce`):

```bash
sudo apt install -y sqlite3
```

E regrave o crontab do `oracle` com o job de backup ao lado do de ingest (substitui o crontab inteiro):

```bash
sudo crontab -u oracle - <<'EOF'
*/15 * * * * flock -n /srv/oracle/ingest.lock sh -c 'cd /srv/oracle/dev-brain && git pull -q --ff-only && cd oracle && .venv/bin/python ingest.py' >> /srv/oracle/ingest.log 2>&1
0 3 * * * mkdir -p /srv/oracle/backups && sqlite3 /srv/oracle/brain.db ".dump 'review\%'" | gzip > /srv/oracle/backups/reviews-$(date +\%F).sql.gz && find /srv/oracle/backups -name 'reviews-*.sql.gz' -mtime +30 -delete
EOF
```

Roda todo dia às 3h (UTC) e guarda 30 dias. Os dois `\%` são obrigatórios: no crontab, `%` sem barra vira quebra de linha. Fora do crontab (rodando na mão), use `%` normal.

Para restaurar (como `oracle`, com o serviço parado: `sudo systemctl stop oracle`):

```bash
sqlite3 /srv/oracle/brain.db "drop table reviews; drop table review_log"
zcat /srv/oracle/backups/reviews-AAAA-MM-DD.sql.gz | sqlite3 /srv/oracle/brain.db
```

Esses arquivos ficam na própria VPS: protegem contra erro e corrupção, não contra perder a máquina. Para isso conta o backup do painel da Hostinger; se quiser uma cópia fora dela, puxe `/srv/oracle/backups/` periodicamente para outro lugar.

## Avaliar a busca

`eval_search.py` roda as perguntas de `eval_questions.jsonl` contra o `brain.db` real e compara quatro modos: só vetor, só palavra-chave e híbrida, os três sobre `wiki/` + `raw/`, e **`produção`**: exatamente a chamada que o `search_wiki` faz por padrão (híbrida só em `wiki/`). Os números de `produção` são os que o usuário recebe. Uma pergunta acerta quando uma página esperada aparece entre os k primeiros resultados. Como no `search_wiki`, cada resultado é uma página diferente (o melhor chunk dela). Na VPS (como `voce`):

```bash
sudo -u oracle sh -c 'cd /srv/oracle/dev-brain/oracle && .venv/bin/python eval_search.py'
```

Só lê o banco; o custo é uma chamada de embedding para todas as perguntas (frações de centavo). Saída:

```
modo             tipo        hit@1   hit@5    MRR
vetor            todas         ...
palavra-chave    todas         ...
híbrida c/ raw   todas         ...
produção         todas         ...
falhas de 'produção' (fora do top 5), com as páginas que ficaram no topo: ...
```

- **hit@1 / hit@5:** fração das perguntas com a página certa em 1º / entre os 5 primeiros resultados.
- **MRR:** média de 1/posição do primeiro acerto (1.0 = sempre em 1º; acerto em 2º vale 0.5).
- Se a híbrida não ganhar dos dois modos isolados, a fusão está atrapalhando. Se as falhas forem páginas certas logo abaixo do corte, aumentar `SEARCH_TOP_K` é mais barato que reranking: com 5 resultados a produção acertava 88%, com 8, 100% (cada resultado a mais custa algumas centenas de tokens no client).
- Para cada falha aparecem as 3 páginas do topo. Se uma delas também responde à pergunta, o problema é o gabarito (adicione a página ao `expect`), não a busca.

**Adicionar perguntas:** uma linha por pergunta em `eval_questions.jsonl`:

```json
{"q": "a pergunta como você faria", "expect": ["wiki/concepts/pagina-certa.md"], "kind": "parafrase"}
```

`kind` é `parafrase` (sem as palavras do título da página, o que testa o entendimento semântico) ou `termo` (nome exato de API, sigla, termo técnico). As melhores perguntas são as que você fez de verdade e a busca errou. O script avisa se alguma página esperada deixou de existir.

## Custo estimado

- **Embeddings (OpenAI):** ~$0.02 por 1M tokens. A carga inicial fica abaixo de US$ 1; depois, centavos.
- **VPS (Hostinger KVM 1):** valor fixo do plano. Banco e HTTPS não custam nada à parte.

## Próximos passos

- Se o token único virar um problema (mais de um usuário/client), migrar para um token por client ou OAuth.
