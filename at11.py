numero = int(input("Digite um número para visualizar sua tabuada: "))

print("-"*20,f"TABUADA DO {numero}","-"*20)
for c in range(11):
  print(f"{numero} {c} = {numero * c}")
print("-"*55)