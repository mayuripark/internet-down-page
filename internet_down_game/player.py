"""
Player character with jump and duck mechanics.
"""
import pygame
from constants import (
    PLAYER_X, PLAYER_Y, PLAYER_WIDTH, PLAYER_HEIGHT,
    DUCK_HEIGHT, GRAVITY, JUMP_VELOCITY, GROUND_LEVEL,
    COLOR_PLAYER, HITBOX_REDUCTION
)


class Player:
    """Player character class."""

    def __init__(self):
        """Initialize player."""
        self.x = PLAYER_X
        self.y = PLAYER_Y
        self.width = PLAYER_WIDTH
        self.height = PLAYER_HEIGHT
        self.velocity_y = 0
        self.is_jumping = False
        self.is_ducking = False
        self.run_animation_index = 0
        self.animation_counter = 0

    def jump(self):
        """Make player jump if on ground."""
        if not self.is_jumping:
            self.velocity_y = JUMP_VELOCITY
            self.is_jumping = True

    def duck(self, ducking: bool):
        """
        Set ducking state.

        Args:
            ducking: True to duck, False to stand
        """
        if not self.is_jumping:
            self.is_ducking = ducking
            if ducking:
                self.height = DUCK_HEIGHT
                self.y = GROUND_LEVEL - DUCK_HEIGHT
            else:
                self.height = PLAYER_HEIGHT
                self.y = GROUND_LEVEL - PLAYER_HEIGHT

    def update(self):
        """Update player physics and animation."""
        # Apply gravity
        if self.is_jumping:
            self.velocity_y += GRAVITY
            self.y += self.velocity_y

            # Check if landed
            if self.y >= PLAYER_Y:
                self.y = PLAYER_Y
                self.velocity_y = 0
                self.is_jumping = False

        # Update run animation
        if not self.is_jumping:
            self.animation_counter += 1
            if self.animation_counter >= 5:
                self.run_animation_index = (self.run_animation_index + 1) % 2
                self.animation_counter = 0

    def draw(self, screen: pygame.Surface):
        """
        Draw player on screen.

        Args:
            screen: Pygame surface to draw on
        """
        # Draw player as rectangle (can be replaced with sprites)
        if self.is_jumping:
            # Jump pose
            pygame.draw.rect(screen, COLOR_PLAYER, (self.x, self.y, self.width, self.height))
        elif self.is_ducking:
            # Duck pose
            pygame.draw.rect(screen, COLOR_PLAYER, (self.x, self.y, self.width, self.height))
        else:
            # Running animation (alternate slightly)
            offset = 2 if self.run_animation_index == 1 else 0
            pygame.draw.rect(screen, COLOR_PLAYER, (self.x, self.y + offset, self.width, self.height - offset))

    def get_rect(self) -> pygame.Rect:
        """
        Get collision rectangle with reduced hitbox.

        Returns:
            Pygame Rect for collision detection
        """
        rect = pygame.Rect(self.x, self.y, self.width, self.height)
        return rect.inflate(-HITBOX_REDUCTION, -HITBOX_REDUCTION)

    def reset(self):
        """Reset player to initial state."""
        self.y = PLAYER_Y
        self.velocity_y = 0
        self.is_jumping = False
        self.is_ducking = False
        self.height = PLAYER_HEIGHT
        self.run_animation_index = 0
        self.animation_counter = 0
