
--Todas as entradas
SELECT * FROM movimentacoes WHERE tipo = (SELECT id FROM tipos WHERE nome = "Entrada")

--Soma de todas as entradas
SELECT SUM(valor) FROM movimentacoes WHERE tipo = (SELECT id FROM tipos WHERE nome = "Entrada")

--Soma de todas as saídas
SELECT SUM(valor) FROM movimentacoes WHERE tipo = (SELECT id FROM tipos WHERE nome = "Saída")

--Soma de entradas por mês
SELECT SUM(valor) FROM movimentacoes WHERE tipo = (SELECT id FROM tipos WHERE nome = "Saída") AND strftime('%m', data) = '01'


--Filtro de data por mês
SELECT data, tipos.nome, categorias.nome, local, descricao, valor, s.nome, vencimento, bancos.nome FROM movimentacoes
INNER JOIN tipos
	ON movimentacoes.tipo = tipos.id 
INNER JOIN categorias
	ON movimentacoes.categoria = categorias.id 
INNER JOIN status s 
	ON movimentacoes.status = s.id
INNER JOIN bancos
	ON movimentacoes.banco = bancos.id
where STRFTIME('%m', data) = '10'


--Contas pendentes
SELECT movimentacoes.id, data, tipos.nome tipo, categorias.nome categoria, local, descricao, valor, s.nome status, vencimento, bancos.nome banco FROM movimentacoes
INNER JOIN tipos
	ON movimentacoes.tipo = tipos.id 
INNER JOIN categorias
	ON movimentacoes.categoria = categorias.id 
INNER JOIN status s 
	ON movimentacoes.status = s.id
INNER JOIN bancos
	ON movimentacoes.banco = bancos.id
WHERE status == 2
AND STRFTIME('%m', vencimento) = '11'

--Contas do mês pagas
SELECT movimentacoes.id, data, tipos.nome tipo, categorias.nome categoria, local, descricao, valor, s.nome status, vencimento, bancos.nome banco FROM movimentacoes
INNER JOIN tipos
	ON movimentacoes.tipo = tipos.id 
INNER JOIN categorias
	ON movimentacoes.categoria = categorias.id 
INNER JOIN status s 
	ON movimentacoes.status = s.id
INNER JOIN bancos
	ON movimentacoes.banco = bancos.id
WHERE status == 1
AND STRFTIME('%m', vencimento) = '11'

select * from movimentacoes where id = 1


select * from movimentacoes limit 100 offset 600

select * from movimentacoes where descricao = 'Luz'

SELECT count() from movimentacoes


