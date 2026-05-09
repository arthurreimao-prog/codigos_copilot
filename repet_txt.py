# Vamos solicitar uma string e um número inteiro como entrada. Depois, vamos repetir a string o número de vezes especificado pelo usuário.

texto = input("Digite uma string: ")
vezes = int(input("Digite um número inteiro: "))

for _ in range(vezes):
    print(texto)
