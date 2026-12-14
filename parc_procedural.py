def creer_equipement(identifiant, type_eq, etat="neuf"):
    return {
        "id": identifiant,
        "type": type_eq,
        "etat": etat,
    }


def ajouter_equipement(parc, equipement):
    parc.append(equipement)


def afficher_equipement(equipement):
    print(f'{equipement["id"]} | {equipement["type"]} | {equipement["etat"]}')


def afficher_parc(parc):
    for equipement in parc:
        afficher_equipement(equipement)


def chercher_equipement(parc, identifiant):
    for equipement in parc:
        if equipement["id"] == identifiant:
            return equipement
    return None


def changer_etat(parc, identifiant, nouvel_etat):
    equipement = chercher_equipement(parc, identifiant)

    if equipement is None:
        print(f"Équipement {identifiant} introuvable")
    else:
        equipement["etat"] = nouvel_etat


def compter_par_etat(parc):
    compteurs = {}

    for equipement in parc:
        etat = equipement["etat"]
        compteurs[etat] = compteurs.get(etat, 0) + 1

    return compteurs


def main():
    parc = []

    ajouter_equipement(parc, creer_equipement("E01", "Ordinateur"))
    ajouter_equipement(parc, creer_equipement("E02", "Ordinateur", "en service"))
    ajouter_equipement(parc, creer_equipement("E03", "Imprimante"))
    ajouter_equipement(parc, creer_equipement("E04", "Routeur", "en service"))

    print("Parc initial :")
    afficher_parc(parc)

    print("\nModification des états :")
    changer_etat(parc, "E02", "en panne")
    changer_etat(parc, "E99", "en panne")

    print("\nParc après modification :")
    afficher_parc(parc)

    print("\nStatistiques :")
    print(compter_par_etat(parc))


if __name__ == "__main__":
    main()