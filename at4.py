num =  int(input("informe quantos termos você quer: "))

sequencia = []

a = 0
b = 1

for c in range(num):
  sequencia.append(a+b)
  b+=(b+b)

print(sequencia)