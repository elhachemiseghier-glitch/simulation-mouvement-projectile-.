
import math


class Projectile:

    # Constructeur
    def __init__(self, v0, theta, g):

        self.x = 0.0
        self.y = 0.0

        self.vx = v0 * math.cos(math.radians(theta))
        self.vy = v0 * math.sin(math.radians(theta))

        self.g = g

    # Methode pour avancer dans le temps
    def avancer(self, dt):

        self.vy = self.vy - self.g * dt

        self.x = self.x + self.vx * dt
        self.y = self.y + self.vy * dt

    # Methode de simulation
    def simuler(self, dt):

        while self.y >= 0:

            ancienne_x = self.x
            ancienne_y = self.y

            self.avancer(dt)

        # Calcul du point exact d'atterrissage
        fraction = ancienne_y / (ancienne_y - self.y)

        portee = ancienne_x + fraction * (self.x - ancienne_x)

        return portee


# Parametres du probleme
v0 = 20
theta = 45
g = 9.81

# Calcul theorique
portee_theorique = (v0**2 * math.sin(math.radians(2 * theta))) / g

temps_vol = (2 * v0 * math.sin(math.radians(theta))) / g

print("Temps de vol theorique :", round(temps_vol, 4), "s")
print("Portee theorique :", round(portee_theorique, 4), "m")


# Etude de l'influence du pas de temps
pas_de_temps = [0.1, 0.01, 0.001, 0.0001]

print("\nInfluence du pas de temps :")
print("---------------------------------------------")
print("dt (s)       Portee (m)       Erreur (m)")
print("---------------------------------------------")

for dt in pas_de_temps:

    balle = Projectile(v0, theta, g)

    portee = balle.simuler(dt)

    erreur = abs(portee - portee_theorique)

    print(dt, "       ", round(portee, 5),
          "       ", round(erreur, 6))

print("---------------------------------------------")
