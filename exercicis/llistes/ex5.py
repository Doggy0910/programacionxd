compra = []

producte = input("Introdueix un producte (o fi per acabar): ")

while producte != "fi":
    if producte in compra:
        print("Aquest producte ja esta a la llista")
    else:
        compra.append(producte)

    producte = input("Introdueix un producte (o fi per acabar): ")

compra.sort()

print("Llista de la compra:", compra)