estoque = [
    input("Digite o primeiro produto "), 
    input("Digite o segundo produto "), 
    input("Digite o terceiro produto "), 
    input("Digite o quarto produto "), 
]

quantidade = [
    float(input ("Digite a quantidade do primeiro produto ")),
    float(input ("Digite a quantidade do segundo produto ")),
    float(input ("Digite a quantidade do terceiro produto ")),
    float(input ("Digite a quantidade do quarto produto ")),
]

print("lista do estoque: ", estoque)

print("Primeiro produto:" , estoque[0], "quantidade:" , quantidade[0])
print("Segundo produto:" , estoque[1], "quantidade:" , quantidade[1])
print("Terceiro produto:" , estoque[2], "quantidade:" , quantidade[2])
print("Quarto produto:" , estoque[3], "quantidade:" , quantidade[3])

print("Primeiro produto:", estoque[0], "quantidade:", quantidade[0])
print("Ultimo produto:" , estoque[3], "quantidade:", quantidade[3])

total = quantidade[0] + quantidade[1] + quantidade[2] + quantidade[3]
print("Existem:" , total)
