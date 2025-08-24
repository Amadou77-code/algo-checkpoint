# Programme : Analyse d'une phrase
# Objectif : Compter la longueur, le nombre de mots et le nombre de voyelles
# Auteur : [GUEYE Amadou]
# Date : [23/08/2025]

# Initialisation des compteurs
longueur = 0
mots = 1
voyelles = 0

# Demander à l'utilisateur d'entrer une phrase
phrase = input("Entrez une phrase terminée par un point : ")

# Parcourir chaque caractère jusqu'au point final
for caractere in phrase:
    if caractere == ".":
        break  # on arrête à la rencontre du point
    longueur += 1
    
    if caractere == " ":
        mots += 1
    
    if caractere.lower() in "aeiouy":
        voyelles += 1

# Affichage des résultats
print("Longueur de la phrase :", longueur)
print("Nombre de mots :", mots)
print("Nombre de voyelles :", voyelles)
