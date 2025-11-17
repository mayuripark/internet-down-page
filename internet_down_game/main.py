"""
Internet Down Game - Chrome Dino Style
Entry point for the game.
"""
import sys
import os

# Add the internet_down_game directory to Python path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from game import Game


def main():
    """Main entry point for the game."""
    try:
        game = Game()
        game.run()
    except Exception as e:
        print(f"Error running game: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    main()
