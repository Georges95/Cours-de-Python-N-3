def main() -> None:
    print("---MENU---")
    print("1 - Dire bonjour")
    print("2 - Calculer une addition")
    print("3 - Vérifier si majeur")
    print("4 - Quitter")

    choice = input("Choix : ").strip()

    if choice == "1":
        name = input("Quel est votre prénom ? ").strip()
        if name == "":
            print("Tu n'as pas donné de prénom.")
        else:
            print(f"Bonjour {name}")

    elif choice == "2":
        a_text = input("Premier nombre : ").strip().replace(",", ".")
        b_text = input("Deuxième nombre : ").strip().replace(",", ".")

        try:
            a = float(a_text)
            b = float(b_text)
            print(f"{a} + {b} = {a + b}")
        except ValueError:
            print("Erreur : tu dois entrer des nombres (ex: 12, 12.5, -3).")

    elif choice == "3":
        age_text = input("Quel âge as-tu ? ").strip()

        if age_text.isdigit():
            age = int(age_text)
            if age >= 18:
                print("Tu es majeur")
            else:
                print("Tu es mineur")
        else:
            print("Erreur : tu dois entrer un âge valide (nombre entier).")

    elif choice == "4":
        print("Au revoir")

    else:
        print("Choix invalide.")


if __name__ == "__main__":
    main()
