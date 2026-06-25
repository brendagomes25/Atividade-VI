
senha_correta = "1234"
tentativas = 0

while tentativas < 3:

    senha = input("Senha: ")

    if senha == senha_correta:
        print("Acesso permitido")
        break

    else:
        tentativas += 1
        print("Senha incorreta")

if tentativas == 3:
    print("Sistema bloqueado")