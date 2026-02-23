empresa = input("Digite o nome da empresa: ")
cnpj = input("Digite o CNPJ: ")
cidade= input("Digite o nome da cidade: ")

# Criando a tupla
dados = (empresa, cnpj, cidade)

#Exiba

print("Todas as informações:", dados)
print("Nome da empresa:", dados[0])
print("Cidade:", dados[2])
