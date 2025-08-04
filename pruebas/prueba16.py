numeros = []

num = int(input('Ingrese un número - Ingrese 0 para finalizar: '))
while num != 0:
    numeros.append(num)
    num = int(input('ingrese un número (para finalizar poner 0): '))

print('Los números ingresados son:', numeros)
