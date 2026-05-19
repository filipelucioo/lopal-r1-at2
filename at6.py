fibo = int(input("Digite quantos valores você quer de fibonacci: "))
serie = []
a, b = 0, 1
for c in range(fibo):
  serie.append(a)
  a, b = b, a + b
print(*serie)