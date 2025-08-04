Palabra = []
Listamayusculas = []
Listaminusculas = []
Palabra = input('Ingresar una palabra que tenga mayuscula: ')

if Palabra =="":
    print('esta en blanco')
else:
    for i in range(len(Palabra)):
        if Palabra[i] >="A" and Palabra [i] <="Z" or Palabra [i] >= "a" and Palabra [i] <="z":
            pass
        else:
            print('ingreso un caracter incorrecto')

    for e in range(len(Palabra)):
        print(Palabra[e])
        if Palabra[e] >= "A" and Palabra[e] <= "Z":
            Listamayusculas.append(Palabra[e])

        
    for w in range(len(Palabra)):
        print(Palabra[w])
        if Palabra[w] >= "a" and Palabra[w] <= "z":
            
            Listaminusculas.append(Palabra[w])
            
print(Listamayusculas)
print(Listaminusculas)
         



    










