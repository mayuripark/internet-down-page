"""
Main game class with game loop and state management.
"""
import pygame
from player import Player
from obstacle_manager import ObstacleManager
from ground import Ground
from score_manager import ScoreManager
from constants import (
    SCREEN_WIDTH, SCREEN_HEIGHT, FPS,
    COLOR_BACKGROUND, COLOR_TEXT,
    GameState, BASE_SPEED, MAX_SPEED, SPEED_INCREMENT
)


class Game:
    """Main game class."""

    def __init__(self):
        """Initialize game."""
        pygame.init()
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("Internet Down Game")
        self.clock = pygame.time.Clock()
        self.running = True
        self.state = GameState.START

        # Game components
        self.player = Player()
        self.obstacle_manager = ObstacleManager()
        self.ground = Ground()
        self.score_manager = ScoreManager()

        # Game variables
        self.game_speed = BASE_SPEED
        self.font_large = pygame.font.Font(None, 48)
        self.font_medium = pygame.font.Font(None, 32)

    def run(self):
        """Main game loop."""
        while self.running:
            self.handle_events()
            self.update()
            self.draw()
            self.clock.tick(FPS)

        pygame.quit()

    def handle_events(self):
        """Handle user input events."""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    if self.state == GameState.START:
                        self.start_game()
                    elif self.state == GameState.PLAYING:
                        self.player.jump()
                    elif self.state == GameState.GAME_OVER:
                        self.reset()

                if event.key == pygame.K_UP:
                    if self.state == GameState.PLAYING:
                        self.player.jump()

                if event.key == pygame.K_DOWN:
                    if self.state == GameState.PLAYING:
                        self.player.duck(True)

            if event.type == pygame.KEYUP:
                if event.key == pygame.K_DOWN:
                    if self.state == GameState.PLAYING:
                        self.player.duck(False)

    def update(self):
        """Update game state."""
        if self.state == GameState.PLAYING:
            # Update player
            self.player.update()

            # Update ground
            self.ground.update(self.game_speed)

            # Update obstacles
            current_time = pygame.time.get_ticks()
            self.obstacle_manager.update_all(
                self.game_speed,
                self.score_manager.get_score(),
                current_time
            )

            # Update score
            self.score_manager.increment(current_time)

            # Increase game speed
            if self.game_speed < MAX_SPEED:
                self.game_speed += SPEED_INCREMENT

            # Check collision
            if self.obstacle_manager.check_collision(self.player):
                self.game_over()

    def draw(self):
        """Draw all game elements."""
        # Clear screen
        self.screen.fill(COLOR_BACKGROUND)

        # Draw ground
        self.ground.draw(self.screen)

        if self.state == GameState.START:
            self.draw_start_screen()
        elif self.state == GameState.PLAYING:
            self.draw_playing_screen()
        elif self.state == GameState.GAME_OVER:
            self.draw_game_over_screen()

        pygame.display.flip()

    def draw_start_screen(self):
        """Draw start screen."""
        # Draw player (static)
        self.player.draw(self.screen)

        # Draw start message
        text = self.font_large.render("Press SPACE to Start", True, COLOR_TEXT)
        text_rect = text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2))
        self.screen.blit(text, text_rect)

        # Draw high score
        if self.score_manager.get_high_score() > 0:
            high_score_text = self.font_medium.render(
                f"High Score: {self.score_manager.get_high_score()}",
                True,
                COLOR_TEXT
            )
            high_score_rect = high_score_text.get_rect(
                center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 60)
            )
            self.screen.blit(high_score_text, high_score_rect)

    def draw_playing_screen(self):
        """Draw playing screen."""
        # Draw player
        self.player.draw(self.screen)

        # Draw obstacles
        self.obstacle_manager.draw_all(self.screen)

        # Draw score
        self.score_manager.draw(self.screen)

    def draw_game_over_screen(self):
        """Draw game over screen."""
        # Draw player
        self.player.draw(self.screen)

        # Draw obstacles
        self.obstacle_manager.draw_all(self.screen)

        # Draw score
        self.score_manager.draw(self.screen)

        # Draw game over message
        game_over_text = self.font_large.render("Game Over", True, COLOR_TEXT)
        game_over_rect = game_over_text.get_rect(
            center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 40)
        )
        self.screen.blit(game_over_text, game_over_rect)

        # Draw restart message
        restart_text = self.font_medium.render(
            "Press SPACE to Restart",
            True,
            COLOR_TEXT
        )
        restart_rect = restart_text.get_rect(
            center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 20)
        )
        self.screen.blit(restart_text, restart_rect)

        # Draw final score
        score_text = self.font_medium.render(
            f"Score: {self.score_manager.get_score()}",
            True,
            COLOR_TEXT
        )
        score_rect = score_text.get_rect(
            center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 60)
        )
        self.screen.blit(score_text, score_rect)

    def start_game(self):
        """Start the game."""
        self.state = GameState.PLAYING
        self.game_speed = BASE_SPEED

    def game_over(self):
        """Handle game over."""
        self.state = GameState.GAME_OVER
        self.score_manager.reset()

    def reset(self):
        """Reset game to start state."""
        self.state = GameState.START
        self.game_speed = BASE_SPEED
        self.player.reset()
        self.obstacle_manager.reset()
        self.ground.reset()
