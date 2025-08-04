num1 = int(input('ingrese un numero'))
num2 = int(input('ingrese un numero'))
poi = input('ingrese i o p')
for i in range (num1, num2+1):
    if poi == 'p':
        if (i % 2 == 0):
            print(i)
    else:
        if (i % 2 != 0):
            print (i)


