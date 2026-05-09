# Vamos solicitar como entrada dois números e depois vamos realizar uma operação matemática com eles, a operação será escolhida pelo usuário.
# Vamos criar um menu para o usuário escolher a operação matemática que deseja realizar.
# Vamos criar uma função para cada operação matemática, e depois vamos chamar a função correspondente de acordo com a escolha do usuário.
def soma(a, b):
    return a + b


def subtracao(a, b):
    return a - b


def multiplicacao(a, b):
    return a * b


def divisao(a, b):
    if b == 0:
        return "Não é possível dividir por zero"
    else:
        return a / b


def menu():
    print("Escolha a operação matemática que deseja realizar:")
    print("1 - Soma")
    print("2 - Subtração")
    print("3 - Multiplicação")
    print("4 - Divisão")
    escolha = int(input("Digite o número da operação: "))
    return escolha


def main():
    num1 = int(input("Digite o primeiro número: "))
    num2 = int(input("Digite o segundo número: "))
    escolha = menu()
    if escolha == 1:
        print("Resultado: ", soma(num1, num2))
    elif escolha == 2:
        print("Resultado: ", subtracao(num1, num2))
    elif escolha == 3:
        print("Resultado: ", multiplicacao(num1, num2))
    elif escolha == 4:
        print("Resultado: ", divisao(num1, num2))
    else:
        print("Opção inválida")


main()
