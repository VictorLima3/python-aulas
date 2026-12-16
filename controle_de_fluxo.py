#operadores de comparação
# ==, =>, =<, !=, <, >

# print("DEZ" == "dez") #tabela ASCII

if 10 >= 10 :
    print("Entrou no if")
    
elif 10 == 10 :
    print("Entrou no elif!")

else:
    print("O valor não é verdadeiro")

idade = int(input("Qual a sua idade? "))
acompanhante = bool(int(input("Está com acompanhante? Digite 1 para sim ou 0 para não: ")))

if idade >= 18 :
    print("Liberado, pode entrar")

elif idade <= 17 :
    if acompanhante == True:
        print("Pode entrar.")
    else :
        print("Somente com acompanhante.")

else:
    print("Não pode entrar!")