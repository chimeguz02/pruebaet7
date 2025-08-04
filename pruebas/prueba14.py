Lista = [7, 13, 14, 19, 20, 24, 25, 28, 29, 35, 36, 44, 45, 47, 50]

Acunum = 0
cont = 0

for i in range(len(Lista)):
    cont += 1
    Acunum += Lista [i]
    prom = Acunum / len(Lista)


print('La sumatoria es ', Acunum)
print('El promedio es ' , prom)

