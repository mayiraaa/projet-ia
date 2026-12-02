# La Juste Conso contre l'IA

Un jeu en console : je devine la consommation d'une voiture (L/100 km) contre une IA, et le plus proche de la vraie valeur marque le point.

## Lancer le jeu

```
pip install pandas matplotlib scikit-learn
python game.py
```

`cars.csv` doit être dans le même dossier que `game.py`.

## Ce que j'ai compris d'une IA

1. Ici, une IA est une formule dont les nombres (les paramètres) sont trouvés à partir d'exemples : 392 vraies voitures.
2. Apprendre, c'est trouver les paramètres qui font le moins d'erreurs sur ces exemples.
3. On mesure l'IA sur des données qu'elle n'a jamais vues (le test), sinon on se ment sur sa qualité.
4. On compare à une référence (toujours prédire la moyenne) pour savoir si une erreur est bonne.
5. Elle ne connaît que les voitures de 1970 à 1982 : elle ne sait rien dire des voitures d'aujourd'hui.
