cliente = {}

# Pedindo os dados ao usuário
cliente["nome"] = input("Digite o nome: ")
cliente["idade"] = int(input("Digite a idade: "))
cliente["cidade"] = input("Digite a cidade: ")
cliente["telefone"] = input("Digite o telefone: ")

# Exibindo todas as informações
print("Dados do cliente:")
print(cliente)