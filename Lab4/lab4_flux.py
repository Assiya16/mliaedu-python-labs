# Étape 1 - Script de validation de note
seuil = 10

try:
    note = float(input("Entrez la note de l'étudiant : "))
except ValueError:
    print("Saisie invalide.")
    exit(1)

if note >= seuil:
    print("Admis")
else:
    print("Refusé")

# Étape 2 - Répéter une action avec while
mot_cle = "stop"
message = ""

while message.lower() != mot_cle:
    message = input("Tapez un message (ou 'stop' pour quitter) : ")
    if message.lower() != mot_cle:
        print(f"Vous avez saisi : {message}")

print("Boucle terminée, mot-clé détecté.")

# Étape 3 - Parcourir une séquence avec for et range()
for i in range(1, 6):
    print(f"Nombre {i}")

# Étape 4 - Utiliser enumerate() pour index + valeur
fruits = ["pomme", "banane", "cerise"]
for index, fruit in enumerate(fruits):
    print(f"{index} -> {fruit}")
