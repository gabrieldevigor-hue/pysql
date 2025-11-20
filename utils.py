import MySQLdb

def conectar():
    """
    Função para conectar ao servidor
    """
    try:
        conn = MySQLdb.connect(
            db = 'pmysql',
            host ='localhost',
            user = 'geek',
            passwd = '1234'
        )
        return conn
    except MySQLdb.Error as e:
        print(f'Ocorreu um erro na conexão MySQL serve {e}')


def desconectar(conn):
    """ 
    Função para desconectar do servidor.
    """
    if conn:
        conn.close()
    else:
        print('o serve ja esta desligado')


def listar():
    """
    Função para listar os produtos
    """
    conn = conectar()
    cusor = conn.cursor()
    cusor.execute('select * from produtos')
    produtos = cusor.fetchall()

    if len(produtos) > 0:
        print('Listando produtos....')
        print('-=-=-=-=-=-=-=-=-=-=-=-=')
        for produtos in produtos:
            print('------------------------')
            print(f'ID {produtos[0]}')
            print(f'NOME: {produtos[1]}')
            print(f'PREÇO: {produtos[2]}')
            print(f'ESTOQUE: {produtos[3]}')
            print('------------------------')
        print('-=-=-=-=-=-=-=-=-=-=-=-=')
    else:
        print('NÃO EXISTE PRODUTOS CADASTRADOS!')
    desconectar(conn)
def inserir():
    """
    Função para inserir um produto
    """  
    conn = conectar()
    cursor = conn.cursor()
    nome = input('Nome do Produto: ')
    preco = float(input('Preço do Produto:'))
    estoque = int(input('Quantidade em Estoque: '))
    cursor.execute(f"insert into produtos (nome, preco, estoque values) (%s, %s, %s)", (nome, preco, estoque))
    conn.commit()

    if cursor.rowcount == 1:
        print(f'O {nome} foi inserido com sucesso')
    else:
        print('O dado não foi inserido')
    desconectar(conn)


def atualizar():
    """
    Função para atualizar um produto
    """
    conn = conectar()
    cursor = conn.cursor()
    produto_id = int(input('ID DO PRODUTO QUE DESEJA ALTERAR: '))
    nome = input('Nome do Produto: ')
    preco = float(input('Preço do Produto:'))
    estoque = int(input('Quantidade em Estoque: '))    
    cursor.execute("update produtos set nome = %s, preco = %s, estoque = %s where id = %s", (nome, preco, estoque, produto_id))
    conn.commit()

    if cursor.rowcount == 1:
        print(f'O {nome} foi atualizado com sucesso')
    else:
        print('O dado não foi atualizado')
    desconectar(conn)   
def deletar():
    """
    Função para deletar um produto
    """  
    conn = conectar()
    cursor = conn.cursor()
    produto_id = int(input('Digite o ID do produto que você deseja deletar'))
    cursor.execute('delete from produtos where id = %s', (produto_id,))
    conn.commit()

    if cursor.rowcount == 1:
        print(f'O ID {produto_id} foi deletado com sucesso')
    else:
        print('O dado não foi deletado')   
    desconectar(conn)


def menu():
    """
    Função para gerar o menu inicial
    """
    while True:
        print('=========Gerenciamento de Produtos==============')
        print('Selecione uma opção: ')
        print('1 - Listar produtos.')
        print('2 - Inserir produtos.')
        print('3 - Atualizar produto.')
        print('4 - Deletar produto.')
        print('5 - Sair')
        try:
            opcao = int(input())

            if opcao == 1:
                listar()
            elif opcao == 2:
                inserir()
            elif opcao == 3:
                atualizar()
            elif opcao == 4:
                deletar()
            elif opcao == 5:
                print('Saindo do sistema. Até logo!')
                break
            else:
                print('Opção inválida. Tente novamente.')
        except ValueError:
            print('Digite um numero')
            print('Opção inválida')
