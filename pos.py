# Basiese POS Program
# Hierdie program laat jou toe om produkte en hul pryse in 'n lys te stoor
# Jy kan produkte byvoeg, die uitset vertoon, die lys leegmaak en die program afsluit

# Funksie om 'n nuwe produk en sy prys by die lys te voeg
def add_item(items):
    # Vra die gebruiker vir die produk naam
    name = input("Voer produk naam in: ")
    try:
        # Vra die gebruiker vir die produk prys en maak seker dit is 'n float
        price = float(input("Voer produk prys in (bv. 50.00): R"))

        # Voeg die produk en sy prys as 'n tuple (naam, prys) by die lys
        items.append((name, price))

        # Gee bevestiging dat die produk suksesvol bygevoeg is
        print(name + " is bygevoeg teen R" + format(price, ".2f"))

    except ValueError:
        # As die gebruiker nie 'n getal invoer nie, wys foutboodskap
        print("Ongeldige invoer. Voer asseblief net 'n getalwaarde vir prys in.")

# Funksie om al die produkte en pryse in die lys te vertoon en die totaal te bereken
def show_items(items):
    # As die lys leeg is, wys boodskap en keer terug
    if not items:
        print("Geen produkte gestoor nie.")
        return
    
    # Stel totaal op nul
    total = 0
    print("\n--- Produkte en Pryse ---")

    # Gaan deur elke item in die lys en druk die naam en prys
    for item in items:
        print(item[0] + "  R" + format(item[1], ".2f"))

        # Tel die prys van elke produk by die totaal
        total += item[1]
        
    # Wys die lyn en die totale bedrag van al die produkte
    print("---------------")
    print("Totaal R" + str("%.2f" % total))

# Funksie om die hele lys van produkte leeg te maak
def clear_items(items):
    # Verwyder al die produkte uit die lys
    items.clear()
    # Wys boodskap dat die lys nou leeg is
    print("Alle produkte is verwyder.")

# Hooffunksie vir die POS-program
def pos():
    # Skep 'n leë lys om produkte en pryse te stoor
    items = []
    # Stel die sentinel veranderlike wat bepaal of die program loop
    running = True

    # Hou aan loop totdat running False word
    while running:
        # Wys die keuse menu aan die gebruiker
        print("\n--- Basiese POS ---")
        print("1. Voeg produk by")
        print("2. Wys produkte en totaal")
        print("3. Verwyder alle produkte")
        print("4. Afsluit")

        # Vra die gebruiker om 'n opsie te kies
        choice = input("Kies 'n opsie (1-4): ")

        # Kies die funksie gebaseer op die gebruiker se invoer
        if choice == "1":
            add_item(items)          # Voeg nuwe produk by
        elif choice == "2":
            show_items(items)        # Wys huidige produkte en totaal
        elif choice == "3":
            clear_items(items)       # Maak die lys leeg
        elif choice == "4":
            running = False          # Stel running False om loop te stop
            print("Program afgesluit.")
        else:
            # As die gebruiker iets verkeerd intik, wys foutboodskap
            print("Ongeldige keuse. Kies asseblief tussen 1 en 4.")

# Hardloop die POS
pos()
