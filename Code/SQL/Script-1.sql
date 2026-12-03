SELECT * from tipos

SELECT * from bancos

select * from categorias

select * from status

SELECT * from movimentacoes order by data desc

select * from movimentacoes where status = 2 AND STRFTIME('%m', vencimento) = '11'

ALTER TABLE movimentacoes ALTER COLUMN data SET DEFAULT '1900-01-01'