opcion = int

while opcion !=0:
    print('0 salir')
    print('1 sumar')
    print('2 resta')
    print('3 multiplicación')
    print('4 divion')  
    opcion = int (input('ingrese una de las Operaciones'))
    
    if opcion == 1 :
        num1 = int(input('num1'))
        num2 = int(input('num2'))
        print(f' la suma es : {num1 + num2}')
    elif opcion == 2 :
        num1 = int(input('num1'))
        num2 = int(input('num2'))
        print(f'la resta es: {num1 - num2}')
    elif opcion == 3 :
        num1 = int(input('num1'))
        num2 = int(input('num2'))
        print(f' la multiplicacion es: {num1 * num2}')
    elif opcion == 4:
        num1 = int(input('num1'))
        num2 = int(input('num2'))
        if num2 != 0:
          print (f'la division es : {num1 / num2}')
        else:
          print(' no es valida ')
    else:
        print('no valido')

    




