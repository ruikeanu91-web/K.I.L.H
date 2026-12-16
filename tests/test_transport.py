
# Projet : Vie à la Parisienne
# Auteurs : Ilan, Keanu, Lucas, Halima

from backend.transport import trouver_itineraire, reseau

# TEST 1 : trajet normal
itineraire = trouver_itineraire("Chatelet", "Opera")

assert itineraire is not None
assert itineraire[0] == "Chatelet"
assert itineraire[-1] == "Opera"

print("Test 1 reussi : trajet normal")


# TEST 2 : depart et arrivee identiques
itineraire = trouver_itineraire("Chatelet", "Chatelet")

assert itineraire == ["Chatelet"]

print("Test 2 reussi : meme station")


# TEST 3 : station inexistante
itineraire = trouver_itineraire("Paris", "Opera")

assert itineraire is None

print("Test 3 reussi : station inexistante")


# TEST 4 : aucune connexion possible
reseau["StationIsolee"] = []

itineraire = trouver_itineraire("Chatelet", "StationIsolee")

assert itineraire is None

del reseau["StationIsolee"]

print("Test 4 reussi : aucune connexion")


print("Tous les tests sont reussis !")
