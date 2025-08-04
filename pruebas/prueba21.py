codigo = input('Ingrese el código (formato PP999): ')
i = 0
auxpais = ""
auxlote = 0

while i <= 1 and i < len(codigo):
    if i == 0:
        if codigo[i] == 'A' or codigo[i] == 'B' or codigo[i] == 'C' or codigo[i] == 'U' or codigo[i] == 'a' or codigo[i] == 'b' or codigo[i] == 'c' or codigo[i] == 'u':
            auxpais = codigo[i]
            i = i + 1
        else:
            print("Primera letra del país inválida")
            i = 10  
    elif i == 1:
        if codigo[i] == 'R' or codigo[i] == 'L' or codigo[i] == 'S' or codigo[i] == 'r' or codigo[i] == 'l' or codigo[i] == 's':
            auxpais = auxpais + codigo[i]
            i = i + 1
        else:
            print("Segunda letra del país inválida")
            i = 10  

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

if len(codigo) == 5:
    if codigo[2] >= '0' and codigo[2] <= '9' and codigo[3] >= '0' and codigo[3] <= '9' and codigo[4] >= '0' and codigo[4] <= '9':
        auxlote = int(codigo[2] + codigo[3] + codigo[4])
        
        if auxlote >= 111 and auxlote <= 999:
            print("País de origen:", pais)
            print("Número de lote:", auxlote)
        else:
            print("Lote fuera del rango permitido (111–999)")
    else:
        print("Los últimos tres caracteres deben ser números")
else:
    print("El código debe tener exactamente 5 caracteres")
    