# 1. Faça um programa que peça dois números ao usuário e mostre qual o menor número.

numero1=int(input("Digite um numero: "))
numero2=int(input("Digite outro numero: "))

if (numero1<numero2):
    print(f"o numero {numero1} e menor")
elif (numero1>numero2):
    print(f"o numero {numero2} e menor")
else:
    print("os dois numeros são iguais")
                       
