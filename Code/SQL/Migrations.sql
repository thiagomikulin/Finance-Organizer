CREATE TABLE movimentacoes_nova(
	id INTEGER PRIMARY KEY AUTOINCREMENT,
	data DATE DEFAULT '1900-01-01' CHECK (
		data GLOB '????-??-??'
		AND date(data) IS NOT NULL
	),
	tipo INTEGER NOT NULL,
	categoria INTEGER NOT NULL,
	local TEXT(255) NOT NULL,
	descricao TEXT(255),
	valor REAL NOT NULL,
	status INTEGER NOT NULL,
	vencimento DATE DEFAULT '1900-01-01' CHECK (
		vencimento GLOB '????-??-??'
		AND date(vencimento) IS NOT NULL
	),
	banco INTEGER NOT NULL,
	
	FOREIGN KEY (tipo)
	REFERENCES tipos(id),
	
	FOREIGN KEY (categoria)
	REFERENCES categorias(id),
	
	FOREIGN KEY (status)
	REFERENCES status(id),
	
	FOREIGN KEY (banco)
	REFERENCES bancos(id)
	
)

INSERT INTO movimentacoes_nova (
    id, data, tipo, categoria, local, descricao,
    valor, status, vencimento, banco
)
SELECT
    id, data, tipo, categoria, local, descricao,
    valor, status, vencimento, banco
FROM movimentacoes;

DROP TABLE movimentacoes;

ALTER TABLE movimentacoes_nova
RENAME TO movimentacoes;


PRAGMA table_info(movimentacoes);
