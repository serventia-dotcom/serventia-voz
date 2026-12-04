-- Banco de dados (Cloudflare D1) do Serventia Áudio e Vídeo
-- Rode com: wrangler d1 execute serventia-voz-db --file=./schema.sql

CREATE TABLE IF NOT EXISTS usuarios (
  email         TEXT PRIMARY KEY,
  minutos       INTEGER NOT NULL DEFAULT 0,
  criado_em     TEXT,
  expira_em     TEXT,     -- validade dos créditos: 30 dias a partir da última compra / ciclo
  plano         TEXT,     -- pacote do plano ANUAL ativo (NULL = sem plano anual)
  plano_minutos INTEGER,  -- cota mensal do plano anual (reposta a cada 30 dias)
  plano_fim     TEXT      -- data de término do plano anual (12 meses)
);

CREATE TABLE IF NOT EXISTS compras (
  payment_id TEXT PRIMARY KEY,
  email      TEXT NOT NULL,
  pacote     TEXT NOT NULL,
  minutos    INTEGER NOT NULL,
  valor      REAL NOT NULL,
  status     TEXT NOT NULL DEFAULT 'pendente',
  periodo    TEXT DEFAULT 'mensal',   -- 'mensal' ou 'anual'
  cns        TEXT,                    -- CNS informado (identificação do cartório)
  cupom      TEXT,                    -- código de desconto usado (ex.: CNBMINAS20)
  associacao TEXT,                    -- associação que concedeu o desconto (relatório)
  comprado_por TEXT,                  -- quem da equipe comprou (o saldo vai para o responsável)
  criado_em  TEXT
);

CREATE INDEX IF NOT EXISTS idx_compras_email ON compras(email);

-- Registro das transcrições para exclusão automática após 24 horas
CREATE TABLE IF NOT EXISTS transcricoes (
  order_id   TEXT PRIMARY KEY,
  email      TEXT,
  criado_em  TEXT
);

CREATE INDEX IF NOT EXISTS idx_transcricoes_criado ON transcricoes(criado_em);

-- Lista de CNS de cartórios associados ao CNB (para o desconto de 30%).
-- Se ficar vazia, o desconto é concedido por autodeclaração (qualquer CNS válido).
-- Para exigir a lista, cadastre os CNS: INSERT INTO cnb_associados (cns) VALUES ('123456');
CREATE TABLE IF NOT EXISTS cnb_associados (
  cns TEXT PRIMARY KEY
);
CREATE TABLE IF NOT EXISTS codigos_login (
  email       TEXT PRIMARY KEY,
  codigo_hash TEXT NOT NULL,   -- só o resumo (hash) do código, nunca o código em si
  tentativas  INTEGER NOT NULL DEFAULT 0,
  criado_em   TEXT,
  expira_em   TEXT
);

CREATE TABLE IF NOT EXISTS sessoes (
  token_hash TEXT PRIMARY KEY,  -- só o resumo (hash) da chave de sessão
  email      TEXT NOT NULL,
  criado_em  TEXT,
  expira_em  TEXT
);

CREATE INDEX IF NOT EXISTS idx_sessoes_email ON sessoes(email);

-- ---------------- Painel do cartório (equipe + histórico)
-- Uma equipe por responsável (o e-mail que tem o saldo).
CREATE TABLE IF NOT EXISTS equipes (
  titular   TEXT PRIMARY KEY,   -- e-mail do responsável (dono do saldo)
  nome      TEXT,               -- nome da serventia, para aparecer no painel
  criado_em TEXT
);

-- Pessoas da equipe: cada uma entra com o próprio e-mail e usa o saldo do responsável.
CREATE TABLE IF NOT EXISTS membros (
  email         TEXT PRIMARY KEY,  -- e-mail da pessoa (sempre minúsculo)
  titular       TEXT NOT NULL,     -- e-mail do responsável
  nome          TEXT,
  adicionado_em TEXT
);
CREATE INDEX IF NOT EXISTS idx_membros_titular ON membros(titular);

-- Histórico permanente de uso: só dados de controle (nunca o áudio nem o texto).
CREATE TABLE IF NOT EXISTS historico (
  id        INTEGER PRIMARY KEY AUTOINCREMENT,
  conta     TEXT NOT NULL,     -- de qual saldo saiu (e-mail do responsável)
  email     TEXT NOT NULL,     -- quem fez
  arquivo   TEXT,              -- nome do arquivo ou link
  minutos   INTEGER NOT NULL,  -- minutos descontados
  melhorado INTEGER NOT NULL DEFAULT 0,
  criado_em TEXT
);
CREATE INDEX IF NOT EXISTS idx_historico_conta ON historico(conta, criado_em);
CREATE INDEX IF NOT EXISTS idx_historico_email ON historico(email, criado_em);

