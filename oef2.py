def menu():
    """Keuzemenu"""
    print("=== Boodschappenlijst ===")
    print("1. Item Toevoegen")
    print("2. Item verwijderen")
    print("3. Lijst tonen")
    print("4. Lijst wissen")
    print("5. Afsluiten")

def beheer_keuzes():
    boodschappenlijst = []
    while True:
        keuze = int(input())
        match keuze:
            case 1:
                toevoegen = input("Item: ")
                boodschappenlijst.append(toevoegen)
                print(f"'{toevoegen}' toegevoegd.")
            case 2:
                verwijderen = input("Item om te verwijderen: ")
                if verwijderen in boodschappenlijst:
                    boodschappenlijst.remove(verwijderen)
                    print(f"'{verwijderen}' verwijderd.")
            case 3:
                print("booschappenlijst: ")
                for item, boodschap in enumerate(boodschappenlijst, start=1):
                    print(f"{item} {boodschap}")
            case 4:
                boodschappenlijst.clear()
                print(f"Boodschappenlijst leeggemaakt")
            case 5:
                print("Programma afgesloten")
                break
            case _:
                print("Ongeldige keuze")
def main():
    menu()
    beheer_keuzes()

if __name__ == "__main__":
    main()