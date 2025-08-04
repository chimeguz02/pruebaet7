codigo = input('ingrese el codigo (en formato ZZPP99): ')
i = 0
auxpais = ""
auxpro = ""
auxlote = 0

while i <= 1 and i < len(codigo):
    if i == 0:
        if codigo[i] == 'A' or codigo[i] == 'E' or codigo[i] == 'I' or codigo[i] == 'J' or codigo[i] == 'a' or codigo[i] == 'e' or codigo[i] == 'i' or codigo[i] == 'j':
            auxpro = codigo[i]
            i = i +1
        else: 
            print(' la 1ra letra es invalida')
            i = 10
    elif i == 1 :
        if codigo[i] == 'L' or codigo[i] == 'N' or codigo[i] == 'U' or codigo[i] == 'L' or codigo[i] == 'N' or codigo[i] == 'U':
            auxpro = auxpro + codigo[i]
            i = i + 1
        else: 
            print('la 2da letra es invalida')
            i = 10
    elif i == 2 :
        if codigo[i] == 'A' or codigo[i] == 'B' or codigo[i] == 'C' or codigo[i] == 'U' or codigo[i] == 'a' or codigo[i] == 'b' or codigo[i] == 'c' or codigo[i] == 'u':
            auxpais = codigo[i]
            i = i + 1
        else:
            print("Primera letra del país inválida")
            i = 10 
    elif i == 3:
        if codigo[i] == 'R' or codigo[i] == 'L' or codigo[i] == 'S' or codigo[i] == 'r' or codigo[i] == 'l' or codigo[i] == 's':
            auxpais = auxpais + codigo[i]
            i = i + 1
        else:
            print("Segunda letra del país inválida")
            i = 10  

if auxpro == "al" or auxpro == "Al" or auxpro == "aL" or auxpro == "AL":
    producto= "Alimento"
elif auxpro == "el" or auxpro == "El" or auxpro == "eL" or auxpro == "EL":
    producto = "Electrodomestico"
elif auxpro == "in" or auxpro == "In" or auxpro == "iN" or auxpro == "IN":
    producto = "Indumentaria"
elif auxpro == "ju" or auxpro == "Ju" or auxpro == "jU" or auxpro == "JU":
    producto = "Juguete"
else:
    producto = "Producto no reconocido"


if auxpais == "ar" or auxpais == "Ar" or auxpais == "aR" or auxpais == "AR":
    pais = "Argentina"
elif auxpais == "br" or auxpais == "Br" or auxpais == "bR" or auxpais == "BR":
    pais = "Brasil"
elif auxpais == "cl" or auxpais == "Cl" or auxpais == "cL" or auxpais == "CL":
    pais = "Paraguay"
elif auxpais == "us" or auxpais == "Us" or auxpais == "uS" or auxpais == "US":
    pais = "EEUU"
else:
    pais = "País no reconocido"

if len(codigo) == 6:
    if codigo[4] >= '2' and codigo[4] <= '3' and codigo[5] >= '0' and codigo[5] <= '5':
        auxlote = int(codigo[4] + codigo[5])
        
        if auxlote >= 20 and auxlote <= 25:
            print("País de origen:", pais)
            print("Número de lote:", auxlote)
        else:
            print("Lote fuera del rango permitido (111–999)")
    else:
        print("Los últimos dos caracteres deben ser números")
else:
    print("El código debe tener exactamente 5 caracteres")
    


    
