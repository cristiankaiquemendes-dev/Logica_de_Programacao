largura = float(input("Largura (m): "))
comprimento = float(input("Comprimento (m): "))

area = largura * comprimento

perimetro = 2 * (largura + comprimento)

diagonal = (largura ** 2 + comprimento ** 2) ** 0.5

print(f"Área: {area:.2f} m²")
print(f"Perímetro: {perimetro:.2f} m²")
print(f"Diagonal: {diagonal:.2f} m²")
