tasques = []

while True:
    print("\n--- GESTOR DE TASQUES ---")
    print("1. Afegir tasca")
    print("2. Veure tasques")
    print("3. Marcar tasca")
    print("4. Sortir")

    opcio = input("Escull una opció: ")

    if opcio == "1":
        tasca = input("Introdueix la tasca: ")
        tasques.append(tasca)
        print("Tasca afegida correctament.")

    elif opcio == "2":
        if len(tasques) == 0:
            print("No hi ha tasques pendents.")
        else:
            for i in range(len(tasques)):
                print(i + 1, "-", tasques[i])

    elif opcio == "3":
        if len(tasques) == 0:
            print("No hi ha tasques per marcar.")
        else:
            for i in range(len(tasques)):
                print(i + 1, "-", tasques[i])

            numero = int(input("Quina tasca vols marcar? "))

            if numero >= 1 and numero <= len(tasques):
                tasques[numero - 1] = tasques[numero - 1] + " (FETA)"
                print("Tasca marcada com a feta.")
            else:
                print("Número incorrecte.")

    elif opcio == "4":
        print("Sortint del programa...")
        break

    else:
        print("Opció incorrecta.")