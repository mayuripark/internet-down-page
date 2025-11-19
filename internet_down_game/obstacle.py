"""
Obstacle classes for ground and flying obstacles.
"""
import pygame
import random
from constants import (
    SCREEN_WIDTH, GROUND_LEVEL, COLOR_OBSTACLE,
    ObstacleType, CACTUS_SMALL_WIDTH, CACTUS_SMALL_HEIGHT,
    CACTUS_LARGE_WIDTH, CACTUS_LARGE_HEIGHT,
    BIRD_WIDTH, BIRD_HEIGHT, BIRD_HEIGHT_POSITIONS
)


class Obstacle:
    """Base obstacle class."""

    def __init__(self, x: int, y: int, width: int, height: int, obstacle_type: ObstacleType):
        """
        Initialize obstacle.

        Args:
            x: X position
            y: Y position
            width: Obstacle width
            height: Obstacle height
            obstacle_type: Type of obstacle
        """
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.obstacle_type = obstacle_type
        self.animation_index = 0
        self.animation_counter = 0

    def update(self, game_speed: float):
        """
        Update obstacle position.

        Args:
            game_speed: Current game speed
        """
        self.x -= game_speed

        # Update animation for birds
        if self.obstacle_type == ObstacleType.BIRD:
            self.animation_counter += 1
            if self.animation_counter >= 10:
                self.animation_index = (self.animation_index + 1) % 2
                self.animation_counter = 0

    def draw(self, screen: pygame.Surface):
        """
        Draw obstacle on screen.

        Args:
            screen: Pygame surface to draw on
        """
        if self.obstacle_type == ObstacleType.BIRD:
            # Draw flying bird (simple animation)
            wing_offset = 5 if self.animation_index == 1 else 0
            # Body
            pygame.draw.rect(screen, COLOR_OBSTACLE, (self.x, self.y + 10, self.width - 10, self.height - 20))
            # Wings
            pygame.draw.rect(screen, COLOR_OBSTACLE, (self.x - 5, self.y + wing_offset, self.width, 5))
        elif self.obstacle_type == ObstacleType.CACTUS_SMALL:
            # Draw small cactus
            pygame.draw.rect(screen, COLOR_OBSTACLE, (self.x, self.y, self.width, self.height))
            # Add arms
            pygame.draw.rect(screen, COLOR_OBSTACLE, (self.x - 5, self.y + 10, 5, 8))
            pygame.draw.rect(screen, COLOR_OBSTACLE, (self.x + self.width, self.y + 10, 5, 8))
        elif self.obstacle_type == ObstacleType.CACTUS_LARGE:
            # Draw large cactus
            pygame.draw.rect(screen, COLOR_OBSTACLE, (self.x, self.y, self.width, self.height))
            # Add arms
            pygame.draw.rect(screen, COLOR_OBSTACLE, (self.x - 5, self.y + 15, 5, 12))
            pygame.draw.rect(screen, COLOR_OBSTACLE, (self.x + self.width, self.y + 15, 5, 12))

    def get_rect(self) -> pygame.Rect:
        """
        Get collision rectangle.

        Returns:
            Pygame Rect for collision detection
        """
        return pygame.Rect(self.x, self.y, self.width, self.height)

    def is_off_screen(self) -> bool:
        """
        Check if obstacle is off screen.

        Returns:
            True if obstacle is off screen (left side)
        """
        return self.x + self.width < 0

    @staticmethod
    def create_random_obstacle(score: int) -> 'Obstacle':
        """
        Create a random obstacle based on current score.

        Args:
            score: Current game score

        Returns:
            New Obstacle instance
        """
        x = SCREEN_WIDTH + 10

        # Determine which obstacles can spawn
        from constants import FLYING_OBSTACLE_SCORE_THRESHOLD

        if score < FLYING_OBSTACLE_SCORE_THRESHOLD:
            # Only ground obstacles
            obstacle_types = [ObstacleType.CACTUS_SMALL, ObstacleType.CACTUS_LARGE]
        else:
            # All obstacles
            obstacle_types = [ObstacleType.CACTUS_SMALL, ObstacleType.CACTUS_LARGE, ObstacleType.BIRD]

        obstacle_type = random.choice(obstacle_types)

        if obstacle_type == ObstacleType.CACTUS_SMALL:
            y = GROUND_LEVEL - CACTUS_SMALL_HEIGHT
            return Obstacle(x, y, CACTUS_SMALL_WIDTH, CACTUS_SMALL_HEIGHT, obstacle_type)
        elif obstacle_type == ObstacleType.CACTUS_LARGE:
            y = GROUND_LEVEL - CACTUS_LARGE_HEIGHT
            return Obstacle(x, y, CACTUS_LARGE_WIDTH, CACTUS_LARGE_HEIGHT, obstacle_type)
        else:  # BIRD
            y = random.choice(BIRD_HEIGHT_POSITIONS)
            return Obstacle(x, y, BIRD_WIDTH, BIRD_HEIGHT, obstacle_type)
