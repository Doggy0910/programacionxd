alumnes = []
notes = []

# funcio per afegir alumnes i notes
def afegir_alumne():
    nom = input("Introdueix el nom de l'alumne: ")
    nota = float(input("Introdueix la nota: "))

    alumnes.append(nom)
    notes.append(nota)

    print("Alumne afegit correctament.")

# funcio per mostrar tots els alumnes
def llistar_alumnes():
    if len(alumnes) == 0:
        print("No hi ha alumnes registrats.")
    else:
        for i in range(len(alumnes)):
            if notes[i] >= 5:
                estat = "Aprovat"
            else:
                estat = "Suspès"

            print(alumnes[i], "-", notes[i], "-", estat)

# funcio per modificar la nota
def modificar_nota():
    nom = input("Introdueix el nom de l'alumne: ")

    if nom in alumnes:
        posicio = alumnes.index(nom)
        nota = float(input("Introdueix la nova nota: "))
        notes[posicio] = nota
        print("Nota modificada correctament.")
    else:
        print("Aquest alumne no existeix.")

# funcio per mostrar nomes els aprovats
def mostrar_aprovats():
    trobat = False

    for i in range(len(alumnes)):
        if notes[i] >= 5:
            print(alumnes[i], "-", notes[i])
            trobat = True

    if trobat == False:
        print("No hi ha alumnes aprovats.")

# menu principal
while True:
    print("\n--- CONTROL D'ALUMNES ---")
    print("1. Afegir alumne i nota")
    print("2. Llistar alumnes")
    print("3. Modificar nota")
    print("4. Mostrar aprovats")
    print("5. Sortir")

    opcio = input("Escull una opcio: ")

    if opcio == "1":
        afegir_alumne()

    elif opcio == "2":
        llistar_alumnes()

    elif opcio == "3":
        modificar_nota()

    elif opcio == "4":
        mostrar_aprovats()

    elif opcio == "5":
        print("Sortint del programa...")
        break

    else:
        print("Opcio incorrecta.")