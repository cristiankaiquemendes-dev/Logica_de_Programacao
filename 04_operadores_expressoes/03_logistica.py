print("="*30)
print("CONTROLE DE LOGÍSTICA")
print("="*30)
capacidade = 24
quantidade = int(input("Quantidade de produto:"))

caixas = quantidade // capacidade
sobras = quantidade % capacidade

print("="*30)
print("RESULTADOS")
print("="*30)
print(f"Caixas completas: {caixas}")
print(f"Produtos restantes: {sobras}")

