# Conversion de températures

print("1. Celsius -> Fahrenheit et Kelvin")
print("2. Fahrenheit -> Celsius et Kelvin")
choix = input("Choisissez le sens (1 ou 2, défaut 1) : ").strip()

try:
    if choix == "2":
        f = float(input("Température en °F : "))
        c = (f - 32) * 5 / 9
        k = c + 273.15
        print(f"{c:.2f}°C = {f:.2f}°F = {k:.2f}K")
    else:
        c = float(input("Température en °C : "))
        f = c * 9 / 5 + 32
        k = c + 273.15
        print(f"{c:.2f}°C = {f:.2f}°F = {k:.2f}K")
except ValueError:
    print("Erreur : veuillez entrer une valeur numérique.")
