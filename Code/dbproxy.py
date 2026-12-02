import sqlite3

class DBProxy():
    def __init__(self, dbfile):
        self.dbfile = dbfile

        self.conn = sqlite3.connect(self.dbfile)

        self.conn.execute('''
            CREATE TABLE IF NOT EXISTS movimentacoes (
            
            )
        ''')

        #pragma keys
        self.conn.execute("PRAGMA foreign_keys = ON")

    def insert(self, dicionario_valores):

        #Adicionar Try Except para validação do erro
        self.conn.execute("""
        INSERT INTO movimentacoes (data, tipo, categoria, local, descricao, valor, status, vencimento, banco)
        VALUES (:data, :tipo, :categoria, :local, :descricao, :valor, :status, :vencimento, :banco)
        """, dicionario_valores)

        self.conn.commit()

    def return_all(self, limit=0, offset = 0):
        filter = """
            SELECT movimentacoes.id, data, tipos.nome tipo, categorias.nome categoria, local, descricao, valor, s.nome status, vencimento, bancos.nome banco FROM movimentacoes
            INNER JOIN tipos
                ON movimentacoes.tipo = tipos.id 
            INNER JOIN categorias
                ON movimentacoes.categoria = categorias.id 
            INNER JOIN status s 
                ON movimentacoes.status = s.id
            INNER JOIN bancos
                ON movimentacoes.banco = bancos.id
        """
        if limit > 0:
            filter += f" LIMIT {str(limit)}"
        if offset > 0:
            filter += f" OFFSET {str(offset)}"
        cursor = self.conn.cursor()
        cursor.execute(filter)

        return cursor.fetchall()

    def return_complementary(self, nome_tabela):
        cursor = self.conn.cursor()
        cursor.execute(f"""
        SELECT * from {nome_tabela}
        """)

        return dict(cursor.fetchall())

    def return_pendente(self, limit=0):
        filter = "SELECT * FROM movimentacoes where status = 2 order by data"
        if limit > 0:
            filter += f" LIMIT {str(limit)}"
        cursor = self.conn.cursor()
        cursor.execute(filter)

        return cursor.fetchall()

    def alter_value(self, table, id, column, value):
        cursor = self.conn.cursor()
        cursor.execute(f"""
            UPDATE {table}
            SET {column} = "{str(value)}"
            WHERE id = {id}
        """)

    def get_count(self, tabela) -> int:
        cursor = self.conn.cursor()
        cursor.execute(f"SELECT count() from {tabela}")
        resultado = cursor.fetchall()[0][0] #Pega o resultado pela linha e coluna
        return resultado