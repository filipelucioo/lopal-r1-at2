numero = int(input("Digite um número: "))

if numero <= 1:
    print(f"\033[1;31m{numero} não é um número primo.")
else:
    quantidadediv = 0
    
    for c in range(1, numero + 1):
        if numero % c == 0:
            quantidadediv += 1
            
    if quantidadediv == 2:
        print(f"{numero} é um número primo!")
    else:
        print(f"{numero} não é um número primo.")