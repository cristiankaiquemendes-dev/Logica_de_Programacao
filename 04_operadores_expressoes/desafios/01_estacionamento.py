VALOR_HORA = 8
TAXA_FIXA = 5

horas = float(input("Horas utilizadas: "))

valor = VALOR_HORA + TAXA_FIXA * horas


print(f"Valor das horas: {VALOR_HORA:.2f}")
print(f"Valor da taxa: {TAXA_FIXA:.2f}")
print(f"Total a pagar: R$ {valor:.2f}")