
n1= float(input ("Digite a primeira nota: \n"))
n2= float(input("Digite a segunda nota: \n"))
n3= float(input("Digite a terceira nota: \n")) 

media = (n1 + n2 + n3) / 3   

print(media)

if(media >= 7):
    print('Aprovado')
elif (media >= 5):
    print('Recuperação')
else:
    print('Reprovado')



