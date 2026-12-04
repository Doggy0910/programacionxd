

notes = []

for i in range(4):
    nota = float(input("Introdueix una nota: "))
    notes.append(nota) # lol

suma = 0

for nota in notes:
    suma += nota

mitjana = suma / 4

print("Les notes són:", notes)
print("La suma és:", suma)
print("La mitjana és:", mitjana)