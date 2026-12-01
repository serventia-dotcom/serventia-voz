-- Login por código no e-mail (proteção do saldo).
-- Rode UMA vez: wrangler d1 execute serventia-voz-db --remote --file=./migracao-login.sql
-- Só cria tabelas novas; não mexe nos dados existentes.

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
