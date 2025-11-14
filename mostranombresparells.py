# Programa que ens mostri tots els nombres parells entre 1 i 200

for num in range(1, 201):   # Recorrem els nombres del 1 al 200
    if num % 2 == 0:        # Si el residu de dividir per 2 és 0, per tant és parell
     print (num)