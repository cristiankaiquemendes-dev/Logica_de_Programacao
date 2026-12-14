print("-"*30)
print("NOTAS")
print("-"*30)

media = float(input("Média: "))
frequencia = float(input("Frequência (%): "))

if not (0 <= media <= 10 and 0 <= frequencia <= 100):
    print("Dados inválidos")

elif frequencia < 75:
    print("Reprovado por frequência")

elif media >= 7:
    print("Aprovado")

elif media >= 5:
    print("Recuperação")

else:
    print("Reprovado por nota")
