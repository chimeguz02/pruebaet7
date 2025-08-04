Lista = []

num = int(input("ingrese un numero mayor a cero (0 para finalizar): "))
while num != 0:
    rep = 0

    for i in range(len(Lista)):
        if Lista[i] == num:
            rep = 1
            

    if rep == 1:
        print('esta ingresando numero no valido.')
    elif num > 0:
        Lista.append(num)
    else:
        print("numero incorrecto, tiene que ser mayor a cero.")

    num = int(input("ingrese un numero mayor a cero (0 para finalizar): "))

print("numero ingresados:")
for numero in Lista:
    print(numero)


   