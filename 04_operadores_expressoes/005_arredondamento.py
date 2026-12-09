vl = float(input("Digite um valor: "))
qtd = int(input("Digite a quantidade:"))
divisao = vl / qtd
print(f"A divisão entre {vl} e {qtd:.2f} é: ")
print(f"Resultado com 2f:  {divisao}")
print(f"Resultado com round:  {round(divisao,2)}")
