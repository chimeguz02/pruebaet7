auxpalabra= ""
palabra = "cabeza"

for i in range (len(palabra)):
    if palabra [i] >= "a" and palabra [i] <= "z":
        auxcodigoasciil = ord (palabra[i]) 
        auxpalabra = auxpalabra +chr(auxcodigoasciil - 32)
        print(auxpalabra)
        