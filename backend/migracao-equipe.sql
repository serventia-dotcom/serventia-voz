-- Painel do cartório (equipe com saldo único + histórico de quem transcreveu).
-- Rode UMA vez, depois da migracao-login.sql:
--   wrangler d1 execute serventia-voz-db --remote --file=./migracao-equipe.sql
-- Só cria tabelas/colunas novas; não mexe no saldo de ninguém.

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

-- Quem da equipe fez a compra (o saldo vai para o responsável)
ALTER TABLE compras ADD COLUMN comprado_por TEXT;
