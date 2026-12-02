import math

import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split

VARIABLES = ["weight", "horsepower", "cylinders"]
TARGET = "conso_l100km"


def train_ai(path="cars.csv"):
    # lit le fichier, sépare entraînement/test (80/20), entraîne le modèle
    cars = pd.read_csv(path)
    X = cars[VARIABLES]
    y = cars[TARGET]
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42)
    modele = LinearRegression()
    modele.fit(X_train, y_train)
    test = cars.loc[X_test.index]      # voitures de test, avec leur nom
    return modele, test


def read_propositions(text):
    # accepte la virgule française ; None si ce n'est pas un nombre strictement positif
    try:
        value = float(text.replace(",", "."))
    except ValueError:
        return None
    if math.isfinite(value) and value > 0:
        return value
    return None


def compare(proposition_player, proposition_ai, real_value):
    # le plus proche de la vraie valeur gagne
    gap_player = abs(proposition_player - real_value)
    gap_ai = abs(proposition_ai - real_value)
    if gap_player < gap_ai:
        return "player"
    if gap_ai < gap_player:
        return "ai"
    return "draw"


def play_game(modele, test, nb_rounds=5):
    cars = test.sample(nb_rounds)
    score_player = 0
    score_ai = 0
    errors_player = []
    errors_ai = []
    round_number = 0

    for _, car in cars.iterrows():
        round_number += 1
        print(f"Manche {round_number} : {car['name']} ({int(car['year'])}) - "
              f"{car['weight']:.0f} kg, {car['horsepower']:.0f} ch, "
              f"{car['cylinders']:.0f} cm3")

        # on redemande tant que la saisie est invalide
        proposition = None
        while proposition is None:
            proposition = read_propositions(input("Votre estimation (L/100 km) : "))
            if proposition is None:
                print("  Entrez un nombre positif.")

        prediction = modele.predict(pd.DataFrame([car[VARIABLES]]))[0]
        real = car[TARGET]
        winner = compare(proposition, prediction, real)

        if winner == "player":
            score_player += 1
        elif winner == "ai":
            score_ai += 1
        errors_player.append(abs(proposition - real))
        errors_ai.append(abs(prediction - real))

        names = {"player": "vous", "ai": "ia", "draw": "égalité"}
        print(f"  Vraie conso : {real:.1f} | Vous : {proposition:.1f} | "
              f"IA : {prediction:.1f} -> gagnant : {names[winner]}")
        print(f"  Score : vous {score_player} - {score_ai} IA")

    print("Partie terminée !")
    print(f"Votre erreur moyenne : {sum(errors_player) / len(errors_player):.2f} L/100 km")
    print(f"Erreur moyenne de l'IA : {sum(errors_ai) / len(errors_ai):.2f} L/100 km")


if __name__ == "__main__":
    modele, test = train_ai()
    play_game(modele, test)
