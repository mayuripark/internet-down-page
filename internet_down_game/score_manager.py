"""
Score management and persistence.
"""
import json
import os
import pygame
from constants import HIGH_SCORE_FILE, SCORE_INCREMENT_TIME, COLOR_TEXT


class ScoreManager:
    """Manages score tracking and high score persistence."""

    def __init__(self):
        """Initialize score manager."""
        self.score = 0
        self.high_score = self.load_high_score()
        self.last_increment_time = 0
        self.font = None

    def initialize_font(self):
        """Initialize font after pygame is initialized."""
        self.font = pygame.font.Font(None, 36)

    def increment(self, current_time: int):
        """
        Increment score based on time elapsed.

        Args:
            current_time: Current game time in milliseconds
        """
        if current_time - self.last_increment_time >= SCORE_INCREMENT_TIME:
            self.score += 1
            self.last_increment_time = current_time

    def reset(self):
        """Reset current score to zero."""
        if self.score > self.high_score:
            self.high_score = self.score
            self.save_high_score()
        self.score = 0
        self.last_increment_time = 0

    def load_high_score(self) -> int:
        """
        Load high score from file.

        Returns:
            High score value, or 0 if file doesn't exist
        """
        try:
            if os.path.exists(HIGH_SCORE_FILE):
                with open(HIGH_SCORE_FILE, 'r') as f:
                    data = json.load(f)
                    return data.get('high_score', 0)
        except (FileNotFoundError, json.JSONDecodeError, PermissionError) as e:
            print(f"Error loading high score: {e}")
        return 0

    def save_high_score(self):
        """Save high score to file."""
        try:
            # Ensure directory exists
            os.makedirs(os.path.dirname(HIGH_SCORE_FILE), exist_ok=True)
            with open(HIGH_SCORE_FILE, 'w') as f:
                json.dump({'high_score': self.high_score}, f)
        except (PermissionError, OSError) as e:
            print(f"Error saving high score: {e}")

    def draw(self, screen: pygame.Surface):
        """
        Draw score and high score on screen.

        Args:
            screen: Pygame surface to draw on
        """
        if self.font is None:
            self.initialize_font()

        # Format: HI: xxxxx  xxxxx
        score_text = f"HI: {self.high_score:05d}  {self.score:05d}"
        text_surface = self.font.render(score_text, True, COLOR_TEXT)
        text_rect = text_surface.get_rect()
        text_rect.topright = (screen.get_width() - 20, 20)
        screen.blit(text_surface, text_rect)

    def get_score(self) -> int:
        """
        Get current score.

        Returns:
            Current score value
        """
        return self.score

    def get_high_score(self) -> int:
        """
        Get high score.

        Returns:
            High score value
        """
        return self.high_score
