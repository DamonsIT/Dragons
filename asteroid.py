import pygame
import random
from circleshape import CircleShape
from logger import log_event
from constants import ASTEROID_MIN_RADIUS

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)
        # your existing code...

    def update(self, dt):
        self.position += self.velocity * dt

    def split(self):
        # Always destroy the original asteroid
        self.kill()

        # If this asteroid is already the smallest size, stop here
        if self.radius <= ASTEROID_MIN_RADIUS:
            return

        # Log the split event
        log_event("asteroid_split")

        # Pick a random angle between 20 and 50 degrees
        angle = random.uniform(20, 50)

        # Create two new velocity vectors rotated in opposite directions
        vel1 = self.velocity.rotate(angle)
        vel2 = self.velocity.rotate(-angle)

        # Compute the new radius
        new_radius = self.radius - ASTEROID_MIN_RADIUS

        # Spawn two new asteroids at the same position
        a1 = Asteroid(self.position.x, self.position.y, new_radius)
        a2 = Asteroid(self.position.x, self.position.y, new_radius)

        # Make them move slightly faster
        a1.velocity = vel1 * 1.2
        a2.velocity = vel2 * 1.2

