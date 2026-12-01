-- Migração: relatório de descontos por associação (código promocional).
-- Rode UMA vez, ANTES de publicar o worker novo:
--   wrangler d1 execute serventia-voz-db --remote --file=./migracao-cupons.sql
-- (ignore erros "duplicate column" se rodar duas vezes)

ALTER TABLE compras ADD COLUMN cns TEXT;
ALTER TABLE compras ADD COLUMN cupom TEXT;
ALTER TABLE compras ADD COLUMN associacao TEXT;
