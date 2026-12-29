# simulation-mouvement-projectile-.
Énoncé du problème : Étude numérique du mouvement parabolique d'un projectile
On considère un projectile lancé depuis le sol avec une vitesse initiale \(v_0 = 20\ m/s\), sous un angle de tir \(\theta = 45^\circ\) par rapport à l'horizontale.

On suppose que le mouvement s'effectue dans un champ de pesanteur uniforme, avec une accélération \(g = 9,81\ m/s^2\), et que les frottements de l'air sont négligés.

L'objectif de ce travail est d'étudier le mouvement du projectile à l'aide de la programmation orientée objet (POO) en Python, en réalisant une simulation numérique basée sur la méthode d'Euler-Cromer.

Pour cela, on demande de :
1. Déterminer les composantes horizontale et verticale de la vitesse initiale.
2. Établir les équations horaires du mouvement suivant les deux axes.
3. Calculer analytiquement le temps de vol et la portée horizontale du projectile.
4. Développer une classe Python Projectile contenant les attributs nécessaires à la description du mouvement.
5. Implémenter une méthode avancer(dt) permettant de calculer l'évolution de la position et de la vitesse à chaque pas de temps.
6. Réaliser une simulation numérique jusqu'au retour du projectile au sol.
7. Comparer la portée obtenue numériquement avec la valeur théorique et étudier l'influence du pas de temps \(dt\) sur la précision des résultats.
Données :
- Vitesse initiale : \(v_0 = 20\ m/s\)
- Angle de lancement : \(\theta = 45^\circ\)
- Accélération de pesanteur : \(g = 9,81\ m/s^2\)
- Position initiale : \(x_0 = 0,\ y_0 = 0\)
- Pas de temps : \(dt = 0,001\ s\)
