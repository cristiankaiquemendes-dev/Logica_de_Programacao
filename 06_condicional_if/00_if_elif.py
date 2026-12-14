print("-"*60)
print("MENU DE OPÇÕES")
print("1.Para Somar.\n2.Para Subtrair.\n3.Multiplicar\nDividir.")
print("0.Para sair")
print("-"*60)
v1 = float(input("Valor1:  "))
v2 = float(input("Valor2: "))
opcao = int(input("Digite uma opção: "))

if opcao == 1:
    print(f"A soma de {v1} + {v2}={v1+v2}".replace(".",","))
elif opcao == 2:
    print(f"A subtrtação de {v1} - {v2}={v1-v2}".replace(".",","))
elif opcao == 3:
    print(f"A multiplicação de {v1} x {v2}={v1*v2}".replace(".",","))
elif opcao == 4:
    print(f"A divisão de {v1} / {v2}={v1/v2}".replace(".",",")) 
else:
    print("OPERAÇÃO ENCERRADA")   