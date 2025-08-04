Lista = []

opcion = -1
while opcion != 0:
    print('---MENÚ---')
    print('1. Ingresar número')
    print('2. Eliminar número')
    print('3. Mayor impar')
    print('4. Menor par')
    print('0. Salir')
    opcion = int(input('Elija una opción: '))

    if opcion == 1:
        num = -1
        while num != 0:
            num = int(input('ingrese un numero mayor a 0 (0 para finalizar): '))
            if num > 0:
                Lista.append(num)
            elif num < 0:
                print('el numero tiene que ser mayor a cero')

    elif opcion == 2:
        num = int(input('ingrese el numero que quiera eliminar: '))
        i = 0
        while i < len(Lista):
            if Lista[i] == num:
                Lista.pop(i)
            else:
                i += 1
        print('lista actual:', Lista)

    elif opcion == 3:
        maim = -9999
        cont = 0
        i = 0
        while i < len(Lista):
            if Lista[i] % 2 != 0 and Lista[i] > maim:
                maim = Lista[i]
                cont = cont + 1
            i = i + 1
        if cont > 0:
            print('mayor numero impar:', maim)
        else:
            print('no hay numeros impares en la lista')

    elif opcion == 4:
        menpar = 99999
        cont = 0
        i = 0
        while i < len(Lista):
            if Lista[i] % 2 == 0 and Lista[i] < menpar:
                menpar = Lista[i]
                cont = cont + 1
            i = i + 1
        if cont > 0:
            print('menor numero par:', menpar)
        else:
            print('no hay numeros pares en la lista')

    elif opcion == 0:
        print('programa finalizado')

    else:
        print('no valido')



        


    

