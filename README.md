# Simulation du mouvement parabolique d'un projectile

## 1. Présentation du projet

Ce projet consiste à étudier le mouvement parabolique d'un projectile en utilisant la programmation orientée objet (POO) en Python.

La simulation numérique est réalisée à l'aide de la méthode d'Euler-Cromer, en négligeant les frottements de l'air.

## 2. Données du problème

- Vitesse initiale : v0 = 20 m/s
- Angle de lancement : θ = 45°
- Accélération de pesanteur : g = 9,81 m/s²
- Position initiale : x0 = 0 m, y0 = 0 m
- Pas de temps initial : dt = 0,001 s

## 3. Résolution analytique

### A. Composantes de la vitesse initiale

Les composantes horizontale et verticale sont :

- Vx0 = v0 × cos(θ)
- Vy0 = v0 × sin(θ)

Pour θ = 45° :

- Vx0 = 14,14 m/s
- Vy0 = 14,14 m/s

### B. Équations horaires du mouvement

Suivant l'axe horizontal :

- x(t) = Vx0 × t
- Vx(t) = Vx0

Suivant l'axe vertical :

- y(t) = Vy0 × t - (1/2) × g × t²
- Vy(t) = Vy0 - g × t

### C. Temps de vol théorique

Le temps de vol est donné par :

T = (2 × v0 × sin(θ)) / g

Résultat :

T = 2,8832 s

### D. Portée horizontale théorique

La portée est donnée par :

R = (v0² × sin(2θ)) / g

Résultat :

R = 40,7747 m

## 4. Méthode numérique : Euler-Cromer

La méthode d'Euler-Cromer permet de calculer la nouvelle vitesse avant de calculer la nouvelle position.

Les relations numériques sont :

- Vy(n+1) = Vy(n) - g × dt
- X(n+1) = X(n) + Vx × dt
- Y(n+1) = Y(n) + Vy(n+1) × dt

Cette méthode est utilisée dans la méthode `avancer(dt)` de la classe `Projectile`.

## 5. Programmation orientée objet

Une classe Python appelée `Projectile` est créée.

Elle contient :

- Les positions x et y.
- Les vitesses vx et vy.
- L'accélération de pesanteur g.

Elle comporte deux méthodes principales :

- `avancer(dt)` : met à jour la vitesse et la position du projectile.
- `simuler(dt)` : réalise la simulation jusqu'au retour au sol et calcule la portée numérique.

Une interpolation linéaire est utilisée pour estimer le point d'atterrissage entre les deux derniers pas de calcul.

## 6. Résultats de la simulation

Pour un pas de temps dt = 0,001 s, on obtient :

- Portée théorique : 40,7747 m
- Portée numérique : 40,7606 m
- Erreur : 0,0141 m

## 7. Influence du pas de temps

Plusieurs simulations ont été réalisées avec différentes valeurs de dt.

| Pas de temps dt (s) | Portée numérique (m) | Erreur (m) |
|---|---:|---:|
| 0,1 | 39,35323 | 1,421487 |
| 0,01 | 40,63319 | 0,141528 |
| 0,001 | 40,76058 | 0,014143 |
| 0,0001 | 40,77331 | 0,001414 |

### Interprétation

On remarque que lorsque le pas de temps diminue, la portée numérique se rapproche de la portée théorique.

L'erreur devient donc de plus en plus faible, ce qui montre que la précision de la simulation s'améliore lorsque le pas de temps diminue.

## 8. Conclusion

Ce projet nous a permis d'étudier le mouvement parabolique d'un projectile à travers une simulation numérique en Python.

La programmation orientée objet a permis de représenter le projectile sous forme d'une classe contenant ses caractéristiques et ses méthodes de mouvement.

La méthode d'Euler-Cromer a permis de calculer l'évolution de la position et de la vitesse au cours du temps.

Enfin, la comparaison entre les résultats théoriques et numériques a montré que la diminution du pas de temps améliore la précision de la simulation.

Ainsi, les résultats numériques sont en bon accord avec les résultats analytiques.
