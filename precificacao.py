import sqlite3

def inicializar_banco():
    """cria o arquivo de banco de dados e a tabela se não existirem,"""
    conexao = sqlite3.connect("sweetmetrics.db")
    cursor = conexao.cursor()

    #criação de tabela para salvar os preços e pesos dos pacotes de ingredientes
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS insumos (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nome TEXT NOT NULL UNIQUE,
        preco_embalagem REAL NOT NULL,
        peso_embalagem REAL NOT NULL
    );
    """)
    conexao.commit()
    conexao.close()
    print("Banco de dados 'sweetmetrics.db' inicializado com sucesso!")

def cadastrar_insumo_no_banco(nome, preco, peso):
    
    """salva o ingrediente e o preço do pacote direto no banco de dados."""
    conexao = sqlite3.connect("sweetmetrics.db")
    cursor = conexao.cursor()
    try:
        cursor.execute("""
             INSERT INTO insumos (nome, preco_embalagem, peso_embalagem)
             VALUES (?, ?, ?);
        """, (nome.lower(), preco, peso, ))
        conexao.commit()
        print(F"insumo '{nome}' salvo no banco para sempre!")
    except sqlite3.IntegrityError:
        print(f" Nota: O ingrediente '{nome}' já estava cadastrado no banco.")
    finally:
        conexao.close()

def listar_insumo_do_banco():
   
   """Busca e retorna todos os ingredientes cadastrados no bamco de dados"""
   conexao = sqlite3.connect("sweetmetrics.db")
   cursor = conexao.cursor()

   cursor.execute("SELECT nome, preco_embalagem, peso_embalagem FROM insumos;")
   todos_itens = cursor.fetchall()

   conexao.close()
   return todos_itens

"""PROGRAMA PRINCIPAL (MENU INTERATIVO COMPLETO)"""
if __name__ == "__main__":
   inicializar_banco()


   while True:
       print("\n====== MENU PRINCIPAL - SWEETMETRICS======")
       print("1 - calcular e cadastrar ingrediente ")
       print("2 - ver todos os ingredientes salvos")
       print("3 -sair do sistema")
       print("====================================")

       opcao = input("Escolha uma opção (1, 2 ou 3): ")

       if opcao == "1":
           print("\n--- NOVO CÁLCULO ---")
           nome_insumo = input("digite o nome do ingrediente:")
           preco_pago = float(input(f"quanto custa o pacote de {nome_insumo}? R$"))
           peso_total = float(input(f"qual o peso total da embalagem (em gramas/ml)? "))
           quantidade_receita = float(input(f"quantas gramas/ml você vai usar na receita? "))

           custo_final = (preco_pago / peso_total) * quantidade_receita

           print("\n----------------------------------------------------")
           cadastrar_insumo_no_banco(nome_insumo, preco_pago, peso_total)
           print(f"o custo do(a) {nome_insumo} nesta receita é de: R$ {custo_final: .2f}")
           print("--------------------------------------------------------------------")

       elif opcao == "2":
            print("\n INGREDIENTES NO BANCO DE DADOS:")
            ingredientes = listar_insumo_do_banco()

            if ingredientes:
               for item in ingredientes:
                    print(f". {item[0].capitalize()}: pacote de {item[2]}g custa R$ {item}[1]: .f2")
            else:
                print("Nenhum ingrediente cadastrado ainda.")
            print("--------------------------------------")

       elif opcao == "3":
           print("\n obrigado por usar o sweetmetrics! Até a próxima.")
           break

       else:
           print("\n opção inválida! por favor , digite 1, 2 ou 3. ")

       