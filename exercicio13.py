
n1 = float(input())
operador = input("Operação: ")
n2 = float(input())

if operador == "+":
    print(n1 + n2)

elif operador == "-":
    print(n1 - n2)

elif operador == "*":
    print(n1 * n2)

elif operador == "/":
    print(n1 / n2)

else:
    print("Operação inválida")