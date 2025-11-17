"""
Obstacle spawning and management system.
"""
import random
import pygame
from typing import List
from obstacle import Obstacle
from player import Player
from constants import (
    OBSTACLE_BASE_INTERVAL, OBSTACLE_MAX_INTERVAL,
    OBSTACLE_MIN_DISTANCE
)


class ObstacleManager:
    """Manages obstacle spawning and collision detection."""

    def __init__(self):
        """Initialize obstacle manager."""
        self.obstacles: List[Obstacle] = []
        self.last_spawn_time = 0
        self.spawn_interval = OBSTACLE_MAX_INTERVAL * 1000  # Convert to milliseconds

    def should_spawn_obstacle(self, score: int, current_time: int) -> bool:
        """
        Determine if a new obstacle should spawn.

        Args:
            score: Current game score
            current_time: Current game time in milliseconds

        Returns:
            True if obstacle should spawn
        """
        # Calculate dynamic interval based on score
        interval = max(
            OBSTACLE_BASE_INTERVAL,
            OBSTACLE_MAX_INTERVAL - (score / 1000)
        ) * 1000  # Convert to milliseconds

        # Check time elapsed and minimum distance
        time_elapsed = current_time - self.last_spawn_time
        has_safe_distance = True

        if self.obstacles:
            last_obstacle = self.obstacles[-1]
            # Ensure minimum distance from last obstacle
            if last_obstacle.x > pygame.display.get_surface().get_width() - OBSTACLE_MIN_DISTANCE:
                has_safe_distance = False

        return time_elapsed >= interval and has_safe_distance

    def spawn_obstacle(self, score: int, current_time: int):
        """
        Spawn a new random obstacle.

        Args:
            score: Current game score
            current_time: Current game time in milliseconds
        """
        obstacle = Obstacle.create_random_obstacle(score)
        self.obstacles.append(obstacle)
        self.last_spawn_time = current_time

    def update_all(self, game_speed: float, score: int, current_time: int):
        """
        Update all obstacles.

        Args:
            game_speed: Current game speed
            score: Current game score
            current_time: Current game time in milliseconds
        """
        # Update existing obstacles
        for obstacle in self.obstacles:
            obstacle.update(game_speed)

        # Remove off-screen obstacles
        self.obstacles = [obs for obs in self.obstacles if not obs.is_off_screen()]

        # Spawn new obstacles
        if self.should_spawn_obstacle(score, current_time):
            self.spawn_obstacle(score, current_time)

    def draw_all(self, screen: pygame.Surface):
        """
        Draw all obstacles.

        Args:
            screen: Pygame surface to draw on
        """
        for obstacle in self.obstacles:
            obstacle.draw(screen)

    def check_collision(self, player: Player) -> bool:
        """
        Check collision between player and any obstacle.

        Args:
            player: Player instance

        Returns:
            True if collision detected
        """
        player_rect = player.get_rect()
        for obstacle in self.obstacles:
            obstacle_rect = obstacle.get_rect()
            if player_rect.colliderect(obstacle_rect):
                return True
        return False

    def clear_all(self):
        """Clear all obstacles."""
        self.obstacles.clear()
        self.last_spawn_time = 0

    def reset(self):
        """Reset obstacle manager."""
        self.clear_all()
