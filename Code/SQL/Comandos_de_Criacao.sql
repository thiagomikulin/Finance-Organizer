PRAGMA foreign_keys=ON;

CREATE TABLE IF NOT EXISTS tipos(
	id INTEGER PRIMARY KEY AUTOINCREMENT,
	nome varchar (20) NOT NULL UNIQUE
);

CREATE TABLE IF NOT EXISTS categorias(
	id INTEGER PRIMARY KEY AUTOINCREMENT,
	nome varchar (50) NOT NULL UNIQUE
);

CREATE TABLE IF NOT EXISTS status(
	id INTEGER PRIMARY KEY AUTOINCREMENT,
	nome varchar (50) NOT NULL UNIQUE
);

CREATE TABLE IF NOT EXISTS bancos(
	id INTEGER PRIMARY KEY AUTOINCREMENT,
	nome varchar (50) NOT NULL UNIQUE
);

INSERT OR IGNORE INTO tipos (nome) VALUES
	("Entrada"),
	("Saída");

INSERT OR IGNORE INTO categorias (nome) VALUES
	("Banco"),
	("Transferência"),
	("Bar"),
	("Restaurante"),
	("Mercado"),
	("Conta"),
	("Pix"),
	("Compras"),
	("Salário"),
	("Consulta"),
	("Conta Extra"),
	("Café"),
	("Devolução"),
	("Água"),
	("Extra"),
	("Farmácia"),
	("Teatro"),
	("Comida"),
	("Transporte");

INSERT OR IGNORE INTO status (nome) VALUES
	("Pago"),
	("Pendente"),
	("Atrasado");

INSERT OR IGNORE INTO bancos (nome) VALUES
	("Caixa"),
	("Santander"),
	("Bradesco"),
	("Itaú"),
	("Nubank"),
	("Não Definido");

CREATE TABLE IF NOT EXISTS movimentacoes(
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
	
);

--Criar tabela de recorrentes (contas recorrentes)
