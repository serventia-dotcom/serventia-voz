-- Migração: nova precificação + plano anual.
-- Rode UMA vez, ANTES de publicar o worker novo:
--   wrangler d1 execute serventia-voz-db --remote --file=./migracao-planos.sql
-- (ignore erros "duplicate column" se rodar duas vezes — significa que já existe)

ALTER TABLE usuarios ADD COLUMN plano TEXT;
ALTER TABLE usuarios ADD COLUMN plano_minutos INTEGER;
ALTER TABLE usuarios ADD COLUMN plano_fim TEXT;
ALTER TABLE compras  ADD COLUMN periodo TEXT DEFAULT 'mensal';
