# Étape 1 - Variables de types différents
entier = 42
flottant = 3.14
texte = "Python"
vrai_ou_faux = True

# Étape 2 - Vérifier les types avec type()
print(entier, "->", type(entier))
print(flottant, "->", type(flottant))
print(texte, "->", type(texte))
print(vrai_ou_faux, "->", type(vrai_ou_faux))

# Étape 3 - Convertir des chaînes en nombres
age_str = input("Quel âge as-tu ? ")
print("Tu as saisi :", age_str, "->", type(age_str))

try:
    age = int(age_str)
    print("Après conversion :", age, "->", type(age))
    print(f"Dans 5 ans tu auras {age + 5} ans.")
except ValueError:
    print("Saisie invalide, merci d'entrer un entier.")

# Étape 4 - Réaffectation vs recréation
nombre = 10
print("nombre =", nombre, "id =", id(nombre))
nombre = nombre + 5
print("nombre après réaffectation =", nombre, "id =", id(nombre))

liste = [1, 2, 3]
print("liste =", liste, "id =", id(liste))
liste.append(4)
print("liste après append =", liste, "id =", id(liste))
