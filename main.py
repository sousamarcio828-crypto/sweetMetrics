from contextlib import closing
import csv
import math
import sqlite3

DB_NAME = "sweetmetrics.db"


# ========================= BANCO DE DADOS =========================
def conectar_banco(db_path=DB_NAME):
    """Abre e retorna uma conexão com o banco SQLite."""
    return sqlite3.connect(db_path)


def inicializar_banco(db_path=DB_NAME):
    """Cria o arquivo de banco de dados e a tabela se não existirem."""
    with closing(conectar_banco(db_path)) as conexao:
        with conexao:
            conexao.execute("""
                CREATE TABLE IF NOT EXISTS insumos (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    nome TEXT NOT NULL UNIQUE,
                    preco_embalagem REAL NOT NULL CHECK (preco_embalagem >= 0),
                    peso_embalagem REAL NOT NULL CHECK (peso_embalagem > 0)
                );
            """)
    print(f"Banco de dados '{db_path}' inicializado com sucesso!")


def cadastrar_insumo_no_banco(nome, preco, peso, db_path=DB_NAME):
    """Salva o ingrediente e o preço do pacote direto no banco de dados."""
    nome_limpo = nome.strip().lower()
    if not nome_limpo or preco < 0 or peso <= 0:
        print("⚠️ Dados inválidos para cadastro no banco.")
        return False

    try:
        with closing(conectar_banco(db_path)) as conexao:
            with conexao:
                conexao.execute(
                    """
                    INSERT INTO insumos (nome, preco_embalagem, peso_embalagem)
                    VALUES (?, ?, ?);
                    """,
                    (nome_limpo, preco, peso),
                )
        print(f"Insumo '{nome_limpo.capitalize()}' salvo no banco!")
        return True
    except sqlite3.IntegrityError:
        print(f"⚠️ Nota: O ingrediente '{nome_limpo.capitalize()}' já estava cadastrado no banco.")
        return False


def listar_insumos_do_banco(db_path=DB_NAME):
    """Busca e retorna todos os ingredientes cadastrados no banco de dados."""
    with closing(conectar_banco(db_path)) as conexao:
        cursor = conexao.execute(
            "SELECT nome, preco_embalagem, peso_embalagem FROM insumos ORDER BY nome;"
        )
        return cursor.fetchall()


# ========================= EXPORTAÇÃO =========================
def exportar_para_csv(nome_arquivo="ingredientes.csv", db_path=DB_NAME):
    """Exporta os ingredientes cadastrados para um arquivo CSV."""
    ingredientes = listar_insumos_do_banco(db_path)
    if not ingredientes:
        print("⚠️ Nenhum ingrediente cadastrado para exportar.")
        return

    with open(nome_arquivo, mode="w", newline="", encoding="utf-8") as arquivo_csv:
        escritor = csv.writer(arquivo_csv)
        escritor.writerow([
            "Ingrediente",
            "Preço da Embalagem (R$)",
            "Peso da Embalagem (g/ml)",
            "Custo Unitário (R$/g/ml)",
        ])
        for nome, preco, peso in ingredientes:
            custo_unitario = preco / peso
            escritor.writerow([
                nome.capitalize(),
                f"{preco:.2f}",
                f"{peso:g}",
                f"{custo_unitario:.4f}",
            ])

    print(f"✅ Ingredientes exportados com sucesso para '{nome_arquivo}'!")


# ========================= ENTRADA E MENU =========================
def ler_valor_numerico(mensagem, permitir_zero=False):
    """Lê um número do terminal aceitando ponto ou vírgula como separador decimal."""
    entrada = input(mensagem).strip().replace(",", ".")
    try:
        valor = float(entrada)
    except ValueError:
        print("⚠️ Entrada inválida! Digite apenas números.")
        return None

    if not math.isfinite(valor):
        print("⚠️ Valor inválido! Digite um número válido.")
        return None

    if permitir_zero and valor < 0:
        print("⚠️ O valor não pode ser negativo.")
        return None

    if not permitir_zero and valor <= 0:
        print("⚠️ O valor deve ser maior que zero.")
        return None

    return valor


def menu():
    print("\n====== MENU PRINCIPAL - SWEETMETRICS ======")
    print("1 - Calcular e cadastrar ingrediente")
    print("2 - Ver todos os ingredientes salvos")
    print("3 - Exportar ingredientes para CSV")
    print("4 - Sair do sistema")
    print("===========================================")


def calcular_ingrediente(db_path=DB_NAME):
    print("\n--- NOVO CÁLCULO ---")
    nome_insumo = input("Digite o nome do ingrediente: ").strip()
    if not nome_insumo:
        print("⚠️ O nome do ingrediente não pode ficar vazio.")
        return

    preco_pago = ler_valor_numerico(
        f"Quanto custa o pacote de {nome_insumo}? R$ ",
        permitir_zero=True,
    )
    if preco_pago is None:
        return

    peso_total = ler_valor_numerico(
        "Qual o peso/volume total da embalagem (em gramas/ml)? "
    )
    if peso_total is None:
        return

    quantidade_receita = ler_valor_numerico(
        "Quantas gramas/ml você vai usar na receita? "
    )
    if quantidade_receita is None:
        return

    custo_final = (preco_pago / peso_total) * quantidade_receita

    print("\n----------------------------------------------------")
    print(f"O custo do(a) {nome_insumo} nesta receita é de: R$ {custo_final:.2f}")
    print("----------------------------------------------------")

    cadastrar_insumo_no_banco(nome_insumo, preco_pago, peso_total, db_path)


def mostrar_ingredientes(db_path=DB_NAME):
    print("\n📋 INGREDIENTES NO BANCO DE DADOS:")
    ingredientes = listar_insumos_do_banco(db_path)

    if not ingredientes:
        print("Nenhum ingrediente cadastrado ainda.")
    else:
        for nome, preco, peso in ingredientes:
            custo_unitario = preco / peso
            print(
                f"- {nome.capitalize():<15} | Embalagem: {peso:g} g/ml | "
                f"Preço: R$ {preco:.2f} | Custo unitário: R$ {custo_unitario:.4f}/(g/ml)"
            )
    print("--------------------------------------")


# ========================= PROGRAMA PRINCIPAL =========================
def main():
    inicializar_banco()

    while True:
        menu()
        opcao = input("Escolha uma opção (1, 2, 3 ou 4): ").strip()

        if opcao == "1":
            calcular_ingrediente()
        elif opcao == "2":
            mostrar_ingredientes()
        elif opcao == "3":
            exportar_para_csv()
        elif opcao == "4":
            print("\nObrigado por usar o SweetMetrics! Até a próxima.")
            break
        else:
            print("\n⚠️ Opção inválida! Por favor, digite 1, 2, 3 ou 4.")


if __name__ == "__main__":
    main()
