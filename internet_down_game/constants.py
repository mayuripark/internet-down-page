"""
Game constants and configuration values.
"""
from enum import Enum

# Screen settings
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 400
FPS = 60

# Colors
COLOR_BACKGROUND = (247, 247, 247)
COLOR_GROUND = (83, 83, 83)
COLOR_PLAYER = (83, 83, 83)
COLOR_OBSTACLE = (83, 83, 83)
COLOR_TEXT = (83, 83, 83)

# Physics
GRAVITY = 1.2
JUMP_VELOCITY = -20
GROUND_LEVEL = int(SCREEN_HEIGHT * 0.8)  # 80% of screen height

# Player settings
PLAYER_WIDTH = 44
PLAYER_HEIGHT = 47
PLAYER_X = 80
PLAYER_Y = GROUND_LEVEL - PLAYER_HEIGHT
DUCK_HEIGHT = 26

# Speed settings
BASE_SPEED = 6
MAX_SPEED = 13
SPEED_INCREMENT = 0.001

# Obstacle settings
OBSTACLE_MIN_DISTANCE = 300
OBSTACLE_BASE_INTERVAL = 1.5  # seconds
OBSTACLE_MAX_INTERVAL = 3.0  # seconds
FLYING_OBSTACLE_SCORE_THRESHOLD = 200

# Obstacle types and dimensions
CACTUS_SMALL_WIDTH = 17
CACTUS_SMALL_HEIGHT = 35
CACTUS_LARGE_WIDTH = 25
CACTUS_LARGE_HEIGHT = 50
BIRD_WIDTH = 46
BIRD_HEIGHT = 40
BIRD_HEIGHT_POSITIONS = [GROUND_LEVEL - 80, GROUND_LEVEL - 120]

# Score settings
SCORE_INCREMENT_TIME = 100  # milliseconds
MILESTONE_BONUS_INTERVAL = 100
DIFFICULTY_INCREASE_INTERVAL = 500

# File paths
HIGH_SCORE_FILE = "internet_down_game/data/highscore.json"

# Collision hitbox reduction (for fairness)
HITBOX_REDUCTION = 10


class GameState(Enum):
    """Game state enumeration."""
    START = 1
    PLAYING = 2
    GAME_OVER = 3


class ObstacleType(Enum):
    """Obstacle type enumeration."""
    CACTUS_SMALL = 1
    CACTUS_LARGE = 2
    BIRD = 3
