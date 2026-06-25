
tipo = input("Tipo (R/I/C): ")
consumo = float(input())

if tipo == "R":
    valor = consumo * 0.60

elif tipo == "I":
    valor = consumo * 0.80

else:
    valor = consumo * 1.20

print("Valor:", valor)