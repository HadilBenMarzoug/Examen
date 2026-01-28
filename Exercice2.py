# Exercice2.py

notes = []
for i in range(10):
    note = float(input(f"Entrez la note de l'étudiant {i+1} (entre 0 et 20) : "))
    notes.append(note)
note_max = max(notes)
note_min = min(notes)

print("Note la plus élevée :", note_max)
print("Note la plus basse :", note_min)
nb_admis = 0
for note in notes:
    if note >= 10:
        nb_admis += 1

print("Nombre d'étudiants admis :", nb_admis)

def rattrapage(tab):
    for i in range(len(tab)):
        if 8 <= tab[i] < 10:
            tab[i] += 1

rattrapage(notes)

print("Notes après rattrapage :")
print(notes)


# Exercice2.py

# Algorithme Gestion_Notes et Rattrapage

# Variables :
#     notes : tableau[1..10] de réel
#     i : entier
#     max : réel
#     min : réel
#     nb_admis : entier

# Début

#     // 1. Initialisation
#     Pour i de 1 à 10 faire
#         Ecrire "Donner la note de l'étudiant ", i
#         Lire notes[i]
#     FinPour

#     // 2. Recherche du max et du min
#     max ← notes[1]
#     min ← notes[1]

#     Pour i de 2 à 10 faire
#         Si notes[i] > max Alors
#             max ← notes[i]
#         FinSi
#         Si notes[i] < min Alors
#             min ← notes[i]
#         FinSi
#     FinPour

#     Ecrire "La note la plus élevée est : ", max
#     Ecrire "La note la plus basse est : ", min

#     // 3. Nombre d'admis (note ≥ 10)
#     nb_admis ← 0
#     Pour i de 1 à 10 faire
#         Si notes[i] ≥ 10 Alors
#             nb_admis ← nb_admis + 1
#         FinSi
#     FinPour

#     Ecrire "Nombre d'étudiants admis : ", nb_admis

#     // 4. Fonction de rattrapage
#     Appeler Rattrapage(notes)

#     Ecrire "Nouveau tableau après rattrapage :"
#     Pour i de 1 à 10 faire
#         Ecrire notes[i]
#     Fi
