nomes = [
   "Maria",
   "Paulo",
   "José"
]
idade = [35,
         52,
         15]
nm = input("Digite novo nome: ")
id = int(input("Digite a idade: "))
nomes.append(nm)
idade.append(id)
linhas = "-"*30
for i in range(len(nomes)):
    ordem = i+1
    print(f"{ordem}. Nome: {nomes[i]}\nIdade: {idade[i]}\n{linhas}\n")
    


