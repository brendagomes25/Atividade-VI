
ano = int(input("Ano nascimento: "))

idade = 2026 - ano

print("Idade:", idade)

if idade >= 16:
    print("Pode votar")
else:
    print("Não pode votar")