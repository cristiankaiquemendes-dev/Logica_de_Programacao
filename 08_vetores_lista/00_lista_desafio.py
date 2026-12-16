#produtos
#preços
#estoque
produtos = ["Shampoo","Perfume","Hidratante","Sérum facial"]
precos = [25,50,15,35]
estoque = [30,40,50,35]
t = len(produtos)
linha = "-"*40
while True:
    posicao = int(input("Digite um número: "))
    print(linha)
    print(f"Quantidade de produtos: {t} produtos")
    if posicao < t and posicao > -t:
        print(f"Produto: {produtos[posicao]}")
        print(f"Preço:R$ {precos[posicao]:.2f}".replace(".",","))
        print(f"Estoque: {estoque[posicao]}")
        valorestoque = precos[posicao]*estoque[posicao]
        print(f"Valor do estoque:R$ {valorestoque:.2f}".replace(".",","))
        print(f"{linha}\n")

    else: 
        print(f"Posição {posicao} é inválida")


