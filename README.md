# 🍰 SweetMetrics

Sistema simples em linha de comando (CLI) desenvolvido em Python para calcular o custo proporcional de ingredientes em receitas, armazenar os insumos em banco de dados local (**SQLite**) e exportar os dados para planilhas (**CSV**).

## ✨ Funcionalidades

- **Cálculo de custo por receita:** calcula automaticamente quanto custa a quantidade exata de um ingrediente usada na receita a partir do preço e peso/volume da embalagem.
- **Cadastro persistente:** salva os ingredientes em um banco de dados SQLite (`sweetmetrics.db`), evitando duplicidade pelo nome do insumo.
- **Listagem de insumos:** exibe todos os ingredientes cadastrados com o respectivo custo unitário (`R$/(g/ml)`).
- **Exportação para CSV:** gera o arquivo `ingredientes.csv` pronto para abrir no Excel ou Google Sheets.

## 🛠️ Tecnologias Utilizadas

- **Python 3** (apenas biblioteca padrão: `sqlite3`, `csv`, `contextlib`, `math`)

## 🚀 Como Executar

1. Clone o repositório:
   ```bash
   git clone https://github.com/sousamarcio828-crypto/sweetMetrics.git
   cd sweetMetrics
   ```

2. Execute o programa:
   ```bash
   python main.py
   ```

## 💻 Exemplo de Uso

```text
====== MENU PRINCIPAL - SWEETMETRICS ======
1 - Calcular e cadastrar ingrediente
2 - Ver todos os ingredientes salvos
3 - Exportar ingredientes para CSV
4 - Sair do sistema
===========================================
Escolha uma opção (1, 2, 3 ou 4): 1

--- NOVO CÁLCULO ---
Digite o nome do ingrediente: Chocolate
Quanto custa o pacote de Chocolate? R$ 25,50
Qual o peso/volume total da embalagem (em gramas/ml)? 500
Quantas gramas/ml você vai usar na receita? 125

----------------------------------------------------
O custo do(a) Chocolate nesta receita é de: R$ 6.38
----------------------------------------------------
Insumo 'Chocolate' salvo no banco!
```

## 📁 Estrutura do Projeto

```text
sweetMetrics/
├── main.py
├── .gitignore
└── README.md
```
