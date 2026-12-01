-- MODELO: credita minutos (validade de 30 dias) para um usuario.
-- Copie, troque o e-mail e rode com:
--   wrangler d1 execute serventia-voz-db --remote --file=./creditar-xxx.sql
-- (arquivos creditar-*.sql ficam fora do GitHub por conterem e-mails de clientes)

INSERT INTO usuarios (email, minutos, criado_em, expira_em)
VALUES ('email@exemplo.com.br', 30, datetime('now'), datetime('now','+30 days'))
ON CONFLICT(email) DO UPDATE SET
  minutos = CASE
    WHEN usuarios.expira_em IS NOT NULL AND usuarios.expira_em < datetime('now')
    THEN excluded.minutos
    ELSE usuarios.minutos + excluded.minutos END,
  expira_em = datetime('now','+30 days');
