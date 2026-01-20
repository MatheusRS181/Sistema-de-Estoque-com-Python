# Sistema de Controle de Estoque em Python
# Loja de Eletrônicos - UniFECAF
# Autor: [Seu Nome]
# Data: 2026

# Estrutura de dados: dicionário para armazenar os produtos
estoque = {}

def adicionar_produto():
    nome = input("Digite o nome do produto: ").strip()
    if nome in estoque:
        print("Produto já existe no estoque!")
    else:
        try:
            preco = float(input("Digite o preço do produto: "))
            quantidade = int(input("Digite a quantidade em estoque: "))
            estoque[nome] = {"preco": preco, "quantidade": quantidade}
            print(f"Produto '{nome}' adicionado com sucesso!")
        except ValueError:
            print("Erro: preço deve ser número decimal e quantidade deve ser número inteiro.")

def atualizar_produto():
    nome = input("Digite o nome do produto a atualizar: ").strip()
    if nome in estoque:
        try:
            preco = float(input("Digite o novo preço do produto: "))
            quantidade = int(input("Digite a nova quantidade em estoque: "))
            estoque[nome]["preco"] = preco
            estoque[nome]["quantidade"] = quantidade
            print(f"Produto '{nome}' atualizado com sucesso!")
        except ValueError:
            print("Erro: preço deve ser número decimal e quantidade deve ser número inteiro.")
    else:
        print("Produto não encontrado no estoque.")

def excluir_produto():
    nome = input("Digite o nome do produto a excluir: ").strip()
    if nome in estoque:
        del estoque[nome]
        print(f"Produto '{nome}' excluído com sucesso!")
    else:
        print("Produto não encontrado no estoque.")

def visualizar_estoque():
    if not estoque:
        print("Estoque vazio.")
    else:
        print("\n--- Estoque Atual ---")
        for nome, dados in estoque.items():
            print(f"Produto: {nome} | Preço: R${dados['preco']:.2f} | Quantidade: {dados['quantidade']}")
        print("----------------------\n")

def menu():
    while True:
        print("\n=== Sistema de Controle de Estoque ===")
        print("1 - Adicionar produto")
        print("2 - Atualizar produto")
        print("3 - Excluir produto")
        print("4 - Visualizar estoque")
        print("5 - Sair")
        
        opcao = input("Escolha uma opção: ")
        
        if opcao == "1":
            adicionar_produto()
        elif opcao == "2":
            atualizar_produto()
        elif opcao == "3":
            excluir_produto()
        elif opcao == "4":
            visualizar_estoque()
        elif opcao == "5":
            print("Saindo do sistema... Até logo!")
            break
        else:
            print("Opção inválida. Tente novamente.")

# Execução do programa
if __name__ == "__main__":
    menu()
