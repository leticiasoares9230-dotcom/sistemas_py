produtos = []

nome = input("Insira o nome do produto: ")
preco = float(input("Insira o preço: "))

produto = (nome, preco)

quantidade = {
    "Estoque": int(input("Insira quantidade de estoque: "))
}

produtos.append((produto, quantidade))

print("\n--- Dados Cadastrados ---")
for item in produtos:
    print("Produto:", item[0][0])
    print("Preço:", item[0][1])
    print("Estoque:", item[1]["Estoque"])