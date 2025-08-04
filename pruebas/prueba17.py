numeros = []

num = int(input("ingrese un número mayor a cero (0 para finalizar el programa): "))
while num != 0:
    if num > 0:
        numeros.append(num)
    else:
        print("numero incorrecto, tiene ser mayor a cero.")
    num = int(input("ingrese un número mayor a cero (0 para finalizar el programa): "))


suma = 0
pares = 0
impares = 0


for n in numeros:
    suma += n
    if n % 2 == 0:
        pares += 1
    else:
        impares += 1


if len(numeros) > 0:
    promedio = suma / len(numeros)
else:
    promedio = 0


print(f'numeros ingresados: {numeros}')
print(f'sumatoria: {suma}')
print(f'promedio: {promedio}')
print(f'numeros pares: {pares}')
print(f'numeros impares: {impares}')
