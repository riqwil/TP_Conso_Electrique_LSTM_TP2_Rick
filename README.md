# TP_Conso_Electrique_LSTM_TP2_Rick

Afin d'explorer les capacités d'apprentissage des LSTM pour la prédiction de séries temporelles, l'objectif de ce TP est d'utiliser le dataset attaché plus bas pour la prédiction de la consommation électrique.



Le but est de développer un notebook Jupyter permettant de :



1. Préparation et exploration 

Charger le fichier load.csv (horodatage en index).
Afficher :
les 10 premières lignes (head()),
le nombre de valeurs manquantes par colonne.
Tracer la série horaire brute (1 an par figure ou fenêtrage interactif).
Commentez les tendances saisonnières, les pics inhabituels, les éventuels “trous” de données.


2. Pré‑traitement et split

Nettoyer les valeurs manquantes (justifiez la méthode).
Standardiser les variables numériques (z‑score ou Min‑Max).
Séparer le jeu en train et test.


4. Construction des séquences pour LSTM

Choisir une longueur de fenêtre SEQ_LEN = 24 ou 168 (une journée ou une semaine).
Transformer les données en tenseur (samples, time_steps, features) et la cible correspondante (samples, 1) (prédiction one‑step‑ahead).
Créer DataLoader ou tf.data.Dataset avec batch_size = 64.


5. Modélisation LSTM 

Architecture minimale (proposée, à adapter) :
LSTM(units=64, return_sequences=True)
LSTM(units=32)
Dense(1)
Fonction perte : MSE.
Optimiseur : Adam, lr=0.001.
Early‑stopping sur la perte de validation (split 10 % du train).
Entraînement : ≤ 50 époques ou jusqu’à convergence.
Sauvegarder le modèle et les poids.


6. Évaluation & visualisation

Calculer MAE, RMSE, MAPE sur le test.
Tracer :
courbe true vs pred sur 2 semaines consécutives,
erreurs absolues au cours de l’année.
Discuter : pics d’erreur pendant les vacances ? les week‑ends ?


Dataset :  https://www.kaggle.com/datasets/uciml/electric-power-consumption-data-set?resource=download

https://drive.google.com/file/d/1Lt1ET9h-XERkXiCJqCbWiPQGZ1QPrt_9/view?usp=sharing
