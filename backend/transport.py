
#Projet : Vie à la Parisienne
#Auteurs : Ilan, Keanu, Lucas, Halima

# Reseau de metro simplifie pour les tests

reseau = {
    "Chatelet": ["Hotel de Ville", "Louvre-Rivoli"],
    "Hotel de Ville": ["Chatelet", "Bastille"],
    "Louvre-Rivoli": ["Chatelet", "Palais Royal"],
    "Bastille": ["Hotel de Ville", "Republique"],
    "Palais Royal": ["Louvre-Rivoli", "Opera"],
    "Republique": ["Bastille", "Opera"],
    "Opera": ["Palais Royal", "Republique"]
}


def trouver_itineraire(depart, arrivee):

    if depart not in reseau or arrivee not in reseau:
        return None

    chemins = [[depart]]
    visites = [depart]

    while len(chemins) > 0:

        chemin = chemins.pop(0)
        station = chemin[-1]

        if station == arrivee:
            return chemin

        for voisin in reseau[station]:

            if voisin not in visites:
                visites.append(voisin)

                nouveau_chemin = chemin + [voisin]
                chemins.append(nouveau_chemin)

    return None



# Test de l'algorithme

if __name__ == "__main__":
    depart = "Chatelet"
    arrivee = "Opera"

    itineraire = trouver_itineraire(depart, arrivee)

    if itineraire is not None:
        print("Itineraire trouve :")
        print(" -> ".join(itineraire))
        print("Nombre de stations :", len(itineraire))
    else:
        print("Aucun itineraire trouve.")

