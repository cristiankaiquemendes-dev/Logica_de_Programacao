produto = ["Camiseta","Cueca"]
preco = [69,20]
estoque = [80,50]

prod = input("Digite o nome do produto: ")
prec = float(input("Digite o preço do produto: "))
estq = int(input("Digite o estoque do produto: "))

produto.append(prod)
preco.append(prec)
estoque.append(estq)
linha = "-"*40
q = "\n"
for i in range(len(produto)):
    n = i+1
    print(linha)
    print(f"{n}.{produto[i]} - Preço: {preco[i]:.2f} Estoque:{estoque[i]}".replace(".",","))
    print(q)
    total = preco[i]*estoque[i]
    print(linha)
    print(f"Total estoque: R$ {total:.2f}".replace(".",","))
    print(linha)

