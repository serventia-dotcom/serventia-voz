-- Migração: adiciona a validade de 30 dias aos créditos.
-- Rode UMA vez, ANTES de publicar o worker novo:
--   wrangler d1 execute serventia-voz-db --remote --file=./migracao-expiracao.sql

-- 1) Cria a coluna de validade (ignore o erro "duplicate column" se já existir)
ALTER TABLE usuarios ADD COLUMN expira_em TEXT;

-- 2) Dá 30 dias a partir de agora para quem já tem saldo, para não zerar de imediato
UPDATE usuarios SET expira_em = datetime('now','+30 days') WHERE expira_em IS NULL;
