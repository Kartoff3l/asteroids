from circleshape import CircleShape
import pygame
from constants import LINE_WIDTH, SHOT_RADIUS

class Shot(CircleShape):
    def __init__(self, x: float, y: float) -> None:
        super().__init__(x, y, SHOT_RADIUS)

    def draw(self, screen) -> None:
        pygame.draw.circle(screen, "red", self.position, self.radius, LINE_WIDTH)
    def update(self, dt) -> None:
        self.position += self.velocity * dt
