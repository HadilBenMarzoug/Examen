# Exercice1.py

n = int(input("Entrez le nombre d'employés : "))

ventes = []
total_prime = 0

for i in range(n):
    montant = float(input(f"Entrez le chiffre d'affaires de l'employé {i+1} (TND) : "))
    ventes.append(montant)

print("\n--- Primes ---")

for i in range(n):
    if ventes[i] > 5000:
        prime = ventes[i] * 0.05
    else:
        prime = ventes[i] * 0.02

    total_prime += prime
    print(f"Employé {i+1} : Vente = {ventes[i]} TND -> Prime = {prime} TND")

print("\nTotal des primes à verser :", total_prime, "TND")


# Exercice1.py

# Algorithme Calcul_Prime

# Var :
#     N :entier
#     i :entier
#     ventes :tableau de réel
#     prime :réel
#     total_prime :réel



# Début
#     Ecrire "Donner le nombre d'employés"
#     Lire N

#     total_prime ← 0

#     Pour i de 1 à N faire
#         Ecrire "Donner la vente de l'employé ", i
#         Lire ventes[i]
#     FinPour

#     Pour i de 1 à N faire
#         Si ventes[i] > 5000 Alors
#             prime ← ventes[i] * 0.05
#         Sinon
#             prime ← ventes[i] * 0.02
#         FinSi

#         Ecrire "Employé ", i, " : Vente = ", ventes[i], " TND -> Prime = ", prime, " TND"
#         total_prime ← total_prime + prime
#     FinPour

#     Ecrire "Total des primes = ", total_prime, " TND"

# Fin
