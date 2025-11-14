# Programa que llegeix 10 números i indica si n'hi ha algun de negatiu

te_negatiu = False  # Variable per saber si hi ha algun nombre negatiu

for i in range(10):  # Repetim 10 vegades
    nombre = float(input(f"Introdueix el número {i + 1}: "))
    if nombre < 0:
        te_negatiu = True  # Hem trobat un número negatiu
# Un cop llegits tots els nombres mostrem el resultat
if te_negatiu:
    print("Hi ha almenys un número negatiu")
else:
    print("No hi ha cap número negatiu")
