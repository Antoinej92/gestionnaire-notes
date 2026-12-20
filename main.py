# Gestionnaire de notes
# Auteur : Antoine JUNG

notes = []

while True:
    print("\n===== GESTIONNAIRE DE NOTES =====")
    print("1. Ajouter une note")
    print("2. Afficher les notes")
    print("3. Calculer la moyenne")
    print("4. Afficher les notes min et max")
    print("5. Afficher la mention")
    print("6. Quitter")

    choix = input("Votre choix : ")

    if choix == "1":
        note = float(input("Entrez une note : "))
        notes.append(note)
        print("Note ajoutee !")

    elif choix == "2":
        print("Liste des notes :", notes)

    elif choix == "3":
        if notes:
            moyenne = sum(notes) / len(notes)
            print(f"Moyenne : {moyenne:.2f}/20")
        else:
            print("Aucune note enregistree.")

    elif choix == "4":
        if notes:
            print("Note minimale :", min(notes))
            print("Note maximale :", max(notes))
        else:
            print("Aucune note enregistree.")

    elif choix == "6":
        print("Au revoir !")
        break

    else:
        print("Option non disponible.")