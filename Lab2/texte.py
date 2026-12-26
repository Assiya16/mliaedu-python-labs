# Analyse de texte utilisateur

original = input("Entrez un mot ou une phrase : ")

longueur = len(original)
majuscules = original.upper()
minuscules = original.lower()
inverse = original[::-1]

nettoye = "".join(ch.lower() for ch in original if ch.isalnum())
est_palindrome = nettoye == nettoye[::-1] and len(nettoye) > 0

print(f"Original : {original}")
print(f"Longueur : {longueur}")
print(f"Majuscules : {majuscules}")
print(f"Minuscules : {minuscules}")
print(f"Inversion : {inverse}")
print(f"Palindrome : {est_palindrome}")

# Différence modification / recréation vs conservation de l'originale
texte_modifie = original.strip()
print("Original conservé :", repr(original), "| Nouvelle chaîne :", repr(texte_modifie))
