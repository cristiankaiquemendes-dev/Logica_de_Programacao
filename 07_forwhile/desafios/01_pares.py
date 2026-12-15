contador = 0
for n in range(2,22,2):
    if n % 2 == 0:
        contador += 1
    print(f"{contador} . NP {n}")
print(f"Quantidade de números pares:", contador)