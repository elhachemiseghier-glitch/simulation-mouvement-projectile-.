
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


# Creation de l'objet
balle = Projectile(20, 45, 9.81)

# Simulation numerique
dt = 0.001

portee = balle.simuler(dt)

# Calcul theorique
portee_theorique = (20**2 * math.sin(math.radians(90))) / 9.81

# Affichage des resultats
print("Portee numerique :", round(portee, 4), "m")

print("Portee theorique :", round(portee_theorique, 4), "m")

print("Erreur :", round(abs(portee - portee_theorique), 6), "m")
