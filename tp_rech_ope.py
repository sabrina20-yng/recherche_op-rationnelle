import numpy as np
import matplotlib.pyplot as plt
import random
import math

# --------------------------
# 1. Génération des villes
# --------------------------
def generer_villes(n, x_min=0, x_max=100, y_min=0, y_max=100):
    """Génère n villes avec des coordonnées aléatoires."""
    return np.random.uniform(low=(x_min, y_min), high=(x_max, y_max), size=(n, 2))

# --------------------------
# 2. Calcul de distance
# --------------------------
def distance(ville1, ville2):
    """Distance euclidienne entre deux villes."""
    return np.linalg.norm(ville1 - ville2)

def longueur_circuit(circuit, villes):
    """Calcule la longueur totale d'un circuit (retour à la ville de départ inclus)."""
    dist = 0
    for i in range(len(circuit)):
        dist += distance(villes[circuit[i]], villes[circuit[(i+1) % len(circuit)]])
    return dist

# --------------------------
# 3. Génération d'un voisin
# --------------------------
def voisin_swap(circuit):
    """Génère un circuit voisin en échangeant deux villes aléatoirement."""
    i, j = random.sample(range(len(circuit)), 2)
    nouveau = circuit.copy()
    nouveau[i], nouveau[j] = nouveau[j], nouveau[i]
    return nouveau

# --------------------------
# 4. Recuit simulé
# --------------------------
def recuit_simule(villes, temp_initial=10000, alpha=0.995, nb_iter=1000):
    """
    Résout le TSP par recuit simulé.
    - villes : liste des coordonnées
    - temp_initial : température de départ
    - alpha : facteur de refroidissement
    - nb_iter : nombre d'itérations par palier de température (ici itérations totales)
    """
    n = len(villes)
    # Solution initiale : ordre aléatoire
    circuit_actuel = list(range(n))
    random.shuffle(circuit_actuel)
    longueur_actuelle = longueur_circuit(circuit_actuel, villes)

    meilleur_circuit = circuit_actuel[:]
    meilleure_longueur = longueur_actuelle

    temperature = temp_initial

    historique_longueurs = [meilleure_longueur]

    for iteration in range(nb_iter):
        # Génération d'un voisin
        nouveau_circuit = voisin_swap(circuit_actuel)
        nouvelle_longueur = longueur_circuit(nouveau_circuit, villes)

        # Différence d'énergie
        delta = nouvelle_longueur - longueur_actuelle

        # Critère de Metropolis
        if delta < 0 or random.random() < math.exp(-delta / temperature):
            circuit_actuel = nouveau_circuit
            longueur_actuelle = nouvelle_longueur

            # Mise à jour du meilleur circuit trouvé
            if longueur_actuelle < meilleure_longueur:
                meilleur_circuit = circuit_actuel[:]
                meilleure_longueur = longueur_actuelle

        # Refroidissement
        temperature *= alpha

        # Sauvegarde pour tracé
        historique_longueurs.append(meilleure_longueur)

        # Affichage périodique
        if iteration % 100 == 0:
            print(f"Iter {iteration:4d} | Temp = {temperature:.2f} | Meilleure longueur = {meilleure_longueur:.2f}")

    return meilleur_circuit, meilleure_longueur, historique_longueurs

# --------------------------
# 5. Visualisation
# --------------------------
def tracer_circuit(villes, circuit, titre="Circuit obtenu"):
    """Trace le circuit."""
    plt.figure(figsize=(8, 6))
    x = [villes[i][0] for i in circuit] + [villes[circuit[0]][0]]
    y = [villes[i][1] for i in circuit] + [villes[circuit[0]][1]]
    plt.plot(x, y, 'o-', linewidth=2, markersize=8)
    plt.title(titre)
    plt.xlabel("x")
    plt.ylabel("y")
    plt.grid(True)
    plt.show()

def tracer_evolution(historique):
    """Trace l'évolution de la meilleure longueur au cours des itérations."""
    plt.figure(figsize=(8, 4))
    plt.plot(historique)
    plt.title("Évolution de la meilleure longueur")
    plt.xlabel("Itération")
    plt.ylabel("Longueur")
    plt.grid(True)
    plt.show()

# --------------------------
# 6. Exécution principale
# --------------------------
if __name__ == "__main__":
    # Paramètres
    NB_VILLES = 20
    TEMP_INIT = 10000
    ALPHA = 0.995
    NB_ITER = 5000

    # Génération des villes
    villes = generer_villes(NB_VILLES)

    # Résolution par recuit simulé
    meilleur_circuit, meilleure_longueur, historique = recuit_simule(
        villes, temp_initial=TEMP_INIT, alpha=ALPHA, nb_iter=NB_ITER
    )

    # Affichage des résultats
    print(f"\nMeilleure longueur trouvée : {meilleure_longueur:.2f}")
    print(f"Circuit : {meilleur_circuit}")

    # Tracés
    tracer_circuit(villes, meilleur_circuit, "Meilleur circuit trouvé")
    tracer_evolution(historique)