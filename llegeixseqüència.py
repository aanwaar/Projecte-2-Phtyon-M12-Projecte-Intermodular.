# Programa que llegeix una seqüència de notes (0 a 10)
# i acaba quan s’introdueix -1.
# Al final indica si hi ha alguna nota amb un 10.

te_nota_10 = False  # Variable per saber si hi ha alguna nota amb 10

while True:
    nota = float(input("Introdueix una nota (0-10) o -1 per acabar: "))

    if nota == -1:
        break  # Sortim del bucle quan l’usuari escriu -1

    if nota == 10:
        te_nota_10 = True  # Hem trobat un 10

# Un cop acaba el bucle, mostrem el resultat
if te_nota_10:
    print("Hi ha hagut alguna nota que té un 10")
else:
    print("No hi ha cap 10")
