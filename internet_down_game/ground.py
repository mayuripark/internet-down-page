"""
Ground and background scrolling system.
"""
import pygame
from constants import SCREEN_WIDTH, GROUND_LEVEL, COLOR_GROUND


class Ground:
    """Handles scrolling ground with parallax effect."""

    def __init__(self):
        """Initialize ground."""
        self.x1 = 0
        self.x2 = SCREEN_WIDTH
        self.y = GROUND_LEVEL
        self.width = SCREEN_WIDTH
        self.height = 2
        self.speed = 0

    def update(self, game_speed: float):
        """
        Update ground position.

        Args:
            game_speed: Current game speed
        """
        self.speed = game_speed
        self.x1 -= self.speed
        self.x2 -= self.speed

        # Reset positions for infinite scrolling
        if self.x1 <= -SCREEN_WIDTH:
            self.x1 = SCREEN_WIDTH

        if self.x2 <= -SCREEN_WIDTH:
            self.x2 = SCREEN_WIDTH

    def draw(self, screen: pygame.Surface):
        """
        Draw ground on screen.

        Args:
            screen: Pygame surface to draw on
        """
        # Draw ground line
        pygame.draw.line(
            screen,
            COLOR_GROUND,
            (0, self.y),
            (SCREEN_WIDTH, self.y),
            self.height
        )

    def reset(self):
        """Reset ground position."""
        self.x1 = 0
        self.x2 = SCREEN_WIDTH
        self.speed = 0
