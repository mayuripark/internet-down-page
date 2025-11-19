# Internet Down Game - Chrome Dino Style

A Python-based endless runner game inspired by Chrome's famous "No Internet" dinosaur game. Jump and duck to avoid obstacles in this progressively challenging offline game!

## Features

- **Endless Runner Gameplay**: Run automatically and survive as long as possible
- **Multiple Obstacles**: Ground cacti and flying birds with varying sizes
- **Progressive Difficulty**: Speed increases over time, obstacles spawn more frequently
- **Score System**: Track your current score and compete against your high score
- **Persistent High Score**: Your best score is saved locally
- **Smooth Animations**: 60 FPS gameplay with fluid character and obstacle animations
- **Simple Controls**: Easy to learn, hard to master

## Requirements

- Python 3.8 or higher
- Pygame 2.5.0 or higher

## Installation

1. Clone or download this repository

2. Navigate to the game directory:
```bash
cd internet_down_game
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

## How to Play

1. Run the game:
```bash
python main.py
```

2. **Controls**:
   - `SPACE` or `UP ARROW`: Jump over ground obstacles
   - `DOWN ARROW`: Duck under flying obstacles (hold to stay ducked)
   - `SPACE`: Start game / Restart after game over

3. **Objective**:
   - Avoid all obstacles by jumping or ducking
   - Survive as long as possible to increase your score
   - Beat your high score!

## Gameplay Mechanics

### Scoring
- Your score increases continuously as you survive
- Score increments every 100 milliseconds
- High score is automatically saved

### Difficulty Progression
- **Speed**: Starts at 6 pixels/frame, increases to max 13 pixels/frame
- **Obstacles**:
  - Initially only ground cacti appear
  - Flying birds introduced after 200 points
  - Spawn rate increases with score
- **Challenge**: The longer you survive, the faster and harder it gets!

### Obstacles
- **Small Cactus**: Short ground obstacle
- **Large Cactus**: Tall ground obstacle
- **Flying Bird**: Air obstacle at varying heights (appears after 200 points)

## Game Architecture

### File Structure
```
internet_down_game/
├── main.py                 # Entry point
├── game.py                 # Main game loop and state management
├── player.py               # Player character with jump/duck mechanics
├── obstacle.py             # Obstacle classes
├── obstacle_manager.py     # Obstacle spawning and collision detection
├── ground.py               # Scrolling ground/background
├── score_manager.py        # Score tracking and persistence
├── constants.py            # Game configuration and constants
├── requirements.txt        # Python dependencies
├── assets/                 # Graphics directory (sprites can be added here)
│   └── sprites/
└── data/                   # Persistent data
    └── highscore.json      # High score storage
```

### Class Overview

- **Game**: Main game loop, state management, and rendering
- **Player**: Character movement, jumping, ducking, and collision hitbox
- **Obstacle**: Individual obstacle with type, position, and collision
- **ObstacleManager**: Handles spawning logic and collision detection
- **Ground**: Scrolling ground with parallax effect
- **ScoreManager**: Score tracking and high score persistence

## Configuration

Game settings can be modified in `constants.py`:

- **Screen Settings**: Resolution (default: 800x400), FPS (default: 60)
- **Physics**: Gravity, jump velocity, ground level
- **Speed**: Base speed, max speed, acceleration rate
- **Obstacles**: Spawn intervals, dimensions, flying threshold
- **Colors**: Background, obstacles, text

## Performance

- Target: 60 FPS
- CPU Usage: < 25% on modern hardware
- Memory: < 100 MB
- Optimized collision detection with reduced hitboxes for fair gameplay

## Troubleshooting

### Game won't start
- Ensure Python 3.8+ is installed: `python --version`
- Install pygame: `pip install pygame`
- Check for error messages in the console

### High score not saving
- Ensure the `data/` directory is writable
- Check file permissions for `data/highscore.json`

### Performance issues
- Close other applications to free up resources
- Update graphics drivers
- Reduce screen resolution in `constants.py`

## Development

### Adding Custom Sprites
1. Add sprite images to `assets/sprites/`
2. Modify drawing methods in respective classes to load and display sprites
3. Use `pygame.image.load()` and `pygame.Surface.blit()`

### Modifying Difficulty
Edit values in `constants.py`:
- `BASE_SPEED`: Starting game speed
- `MAX_SPEED`: Maximum game speed
- `SPEED_INCREMENT`: How fast speed increases
- `OBSTACLE_BASE_INTERVAL`: Minimum time between obstacles

### Adding New Obstacles
1. Add new `ObstacleType` to `constants.py`
2. Create obstacle creation logic in `Obstacle.create_random_obstacle()`
3. Add drawing logic in `Obstacle.draw()`

## Credits

Inspired by the Chrome "No Internet" dinosaur game by the Chromium team.

## License

This project is open source and available for educational purposes.

## Future Enhancements

Potential features to add:
- Sound effects (jump, collision, milestones)
- Power-ups (shield, score multiplier, slow-motion)
- Day/night cycle
- Achievement system
- Character customization
- Difficulty settings (Easy/Normal/Hard)
- Leaderboard system

Enjoy the game and see how high you can score!
