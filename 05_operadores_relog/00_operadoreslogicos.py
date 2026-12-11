v1 = float(input("Valor venda mês atual: "))
v2 = float(input("Valor venda mês anterior: "))
meta = 15000
res1 = (v1>=meta) and (v2>=meta) # and duas verdadeiras
res2 = (v1>=meta) or (v2>=meta) # pelo menos uma true
res3 = not (v1>=meta) # negativa
res4 = not (v2>=meta) # negativa
res5 = not ((v1>=meta) or (v2>=meta)) # negativa

print(f"{v1} e {v2} são >= a {meta} ?: {res1}")
print(f"{v1} ou {v2} são >= a {meta} ?: {res2}")
print(f"{v1} não foi >= {meta} ?: {res3}")
print(f"{v2} não foi >= {meta} ?: {res4}")
print(f"{v2} ou {v2} não atingira a meta de >= {meta} ?: {res5}")