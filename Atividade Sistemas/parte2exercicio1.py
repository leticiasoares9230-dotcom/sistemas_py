# Pedindo os dados ao usuário

numero_conta = input("Digite o número da conta: ")
nome_cliente = input("Digite o nome do cliente: ")
saldo = float(input("Digite o saldo: "))

# Armazenando as informações em uma tupla chamada conta
conta = (numero_conta, nome_cliente, saldo)

# Exibindo os resultados
print("\nTupla completa:", conta)
print("Nome do cliente:", conta[1])
print("Saldo:", conta[2])