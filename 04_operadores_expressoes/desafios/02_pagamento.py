print("="*30)
print("LOJA JUUIU")
print("="*30)
descontoav = 10
txpclm = 6

valorcompra = float(input("Valor da compra: "))
parcelas = int(input("Parcelas: "))
valordesc = valorcompra * descontoav / 100
valortaxa = valorcompra * txpclm / 100

valorav = valorcompra - valordesc
valortx = valorcompra + valortaxa
valorparcel = valortx / parcelas
print("="*30)
print("SIMULAÇÃO")
print("="*30)
print(f"Valor da compra: R$ {valorcompra:.2f}".replace(".",","))
print(f"Valor á vista: R$ {valorav:.2f}".replace(".",","))
print(f"Total parcelado: R$ {valortx:.2f}".replace(".",","))
print(f"Quantidade de parcelas:  {parcelas}")
print(f"Valor da parcela: R$ {valorparcel:.2f}".replace(".",","))
print("="*30)


