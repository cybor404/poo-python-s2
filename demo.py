from datetime import date

from equipement import Equipement


def chercher_equipement(parc, identifiant):
    for equipement in parc:
        if equipement.identifiant == identifiant:
            return equipement
    return None


def compter_par_etat(parc):
    compteurs = {}
    for equipement in parc:
        etat = equipement.etat
        compteurs[etat] = compteurs.get(etat, 0) + 1
    return compteurs


def main():
    parc = [
        Equipement("E01", "Ordinateur", date(2023, 3, 15)),
        Equipement("E02", "Serveur", date(2021, 9, 1), "en service"),
        Equipement("E03", "Imprimante", date(2025, 6, 20)),
        Equipement("E04", "Ordinateur", date(2024, 11, 5), "en service"),
    ]
    ref = date(2026, 12, 1)

    print("--- Parc ---")
    for equipement in parc:
        print(equipement)

    imprimante = chercher_equipement(parc, "E03")
    if imprimante is not None:
        imprimante.changer_etat("en panne")
        print(f"{imprimante} -> en panne ? {imprimante.est_en_panne()}")

    print(f"--- Garantie expirée au {ref.isoformat()} ---")
    for equipement in parc:
        if equipement.garantie_expiree(ref):
            print(f"{equipement.identifiant} {equipement.anciennete(ref)} jours")

    print("--- Compteurs ---")
    print(compter_par_etat(parc))


if __name__ == "__main__":
    main()
