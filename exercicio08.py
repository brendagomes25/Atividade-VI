
salario = float(input("Salário: "))

if salario <= 2000:
    aumento = salario * 0.10
else:
    aumento = salario * 0.05

novo = salario + aumento

print("Novo salário:", novo)