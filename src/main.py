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
        try:
            note = float(input("Entrez une note sur 20 : ").replace(",", "."))

            if 0 <= note <= 20:
                notes.append(note)
                print("Note ajoutee !")
            else:
                print("Erreur : la note doit etre comprise entre 0 et 20.")

        except ValueError:
            print("Erreur : veuillez entrer un nombre valide.")

    elif choix == "2":
        if notes:
            print("Liste des notes :", notes)
        else:
            print("Aucune note enregistree.")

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

    elif choix == "5":
        if notes:
            moyenne = sum(notes) / len(notes)

            if moyenne >= 16:
                print("Mention : Tres bien")
            elif moyenne >= 14:
                print("Mention : Bien")
            elif moyenne >= 12:
                print("Mention : Assez bien")
            elif moyenne >= 10:
                print("Mention : Passable")
            else:
                print("Mention : Insuffisant")
        else:
            print("Aucune note enregistree.")

    elif choix == "6":
        print("Au revoir !")
        break

    else:
        print("Erreur : veuillez choisir une option entre 1 et 6.")