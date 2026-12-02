from Code.dbproxy import DBProxy
from datetime import datetime
import re

db = DBProxy('dbcontas.sqlite')

tipos = db.return_complementary('tipos')
categorias = db.return_complementary('categorias')
statuses = db.return_complementary('status')
bancos = db.return_complementary('bancos')

rodando = True
inserir = False
pagar = False
while rodando:
    print("""Qual operação deseja realizar?
1 - Pagar conta
2 - Registrar conta
3 - Sair""")
    decisao = int(input('>>>'))
    if decisao == 1:
        pagar = True
    if decisao == 2:
        inserir = True
    if decisao == 3:
        rodando = False

    #Inserção de novas contas
    while inserir:
        print('')
        print(
        """Data
    formato: DD/MM/YYYY
    OBS: caso não coloque o ano, será considerado o ano atual
    """
        )

        data = input(">>>") or '01/01/1900'
        
        #Não colocou ano
        if data != '':
            if data.count('/') < 2:
                data += '/' + str(datetime.today().year)
        data = datetime.strptime(data, "%d/%m/%Y")
        data = datetime.strftime(data, "%Y-%m-%d")

        print('')
        print(f"""Tipo de transação:
    {'\n'.join(f'{i} - {v}' for i,v in tipos.items())}
    """
        )
        tipo = int(input('>>>'))

        print('')
        print(f"""Categoria de transação:
    {'\n'.join(f'{i} - {v}' for i,v in categorias.items())}
    """
        )
        categoria = int(input('>>>'))

        print('')
        print('Local e/ou pessoa')
        local = input('>>>')

        print('')
        print('Descrição')
        descricao = input('>>>') or None

        print('')
        print("""Valor
    Caso ainda não saiba, pode colocar 0""")
        valor_text = input('>>>')
        if ',' in valor_text:
            valor_text = valor_text.replace(',', '.')
        #Transforma a operação em número
        valor_text = eval(valor_text)
        valor = float(valor_text)

        print('')
        print(f"""Status:
    {'\n'.join(f'{i} - {v}' for i,v in statuses.items())}
    """)
        status = int(input('>>>'))

        print('')
        print("""Vencimento
    formato: DD/MM/YYYY
    """
        )

        vencimento = input(">>>") or "01/01/1900"
        vencimento = datetime.strptime(vencimento, "%d/%m/%Y")
        vencimento = datetime.strftime(vencimento, "%Y-%m-%d")

        print('')
        print(f"""Banco:
    {'\n'.join(f'{i} - {v}' for i,v in bancos.items())}
    """
        )
        banco = int(input('>>>'))

        dicionario_valores = {
                "data": data,
                "tipo": tipo,
                "categoria": categoria,
                "local": local,
                "descricao":descricao,
                "valor": valor,
                "status": status,
                "vencimento":vencimento,
                "banco": banco
            }

        db.insert(dicionario_valores)

        continuar = int(input("""Deseja digitar mais movimentações?
    1 - Sim
    2 - Não
    """
        ))

        if continuar == 2:
            inserir = False

    #Loop de pagamento de contas
    while pagar:
        lista_a_pagar = db.return_pendente()
        if len(lista_a_pagar) == 0:
            print('Você não tem mais pendências')
            print('voltando à tela inicial...')
            print('')
            pagar = False
            continue
        else:

            quant_char = [3,10, 5, 9, 30, 30, 6, 6, 10, 5]
            formato_data = re.compile('.*-.*-')
            print('-' * (3+10+5+9+30+30+6+1+10+6+10+5))
            print(' ID | Data      | tipo | categoria | local                        | descrição                     | valor | status| vencimento| banco|')
            print('-' * (3+10+5+9+30+30+6+1+10+6+10+5))
            for item in lista_a_pagar:
                linha = ' '
                for coluna in range(0, len(item)):
                    if formato_data.match(str(item[coluna])):
                        info = datetime.strptime(item[coluna], '%Y-%m-%d').date()
                        info = datetime.strftime(info, "%d/%m/%Y")
                    else:
                        info = str(item[coluna])
                    linha += info + (((quant_char[coluna] - len(str(item[coluna]))) * ' ') + '|' + ' ')
                print(linha)

            print('Qual destas contas deseja pagar?')
            #TODO conferir se este id está na lista acima (se não estiver, bloquear)
            pagamento = int(input('>>>'))

            print(f"""Qual banco foi utilizado?:
    {'\n'.join(f'{i} - {v}' for i,v in bancos.items())}
                """
            )
            banco_pag = int(input('>>>'))

            try:
                db.alter_value('movimentacoes', pagamento, 'status', 1)
                db.alter_value('movimentacoes', pagamento, 'data', datetime.today().strftime("%Y-%m-%d"))
                db.alter_value('movimentacoes', pagamento, 'banco', banco_pag)
                db.conn.commit()
            except Exception as e:
                print('O pagamento falhou')
                print('Motivo:', e)
            else:
                print('pagamento realizado com sucesso!!!')
            finally:

                print("""Deseja pagar mais contas?
    1 - Sim
    2 - Não
                """)
                continuar = int(input('>>>'))
                if continuar == 2:
                    pagar = False


