import pygame

# Initialize Pygame properties (needed for color usage before init in some cases, though usually just defining tuples)

# Screen Dimensions
INITIAL_SCREEN_WIDTH = 1280
INITIAL_SCREEN_HEIGHT = 720
FPS = 60

# Grid Settings
GRID_SIZE = 25
GRID_WIDTH = INITIAL_SCREEN_WIDTH // GRID_SIZE
GRID_HEIGHT = INITIAL_SCREEN_HEIGHT // GRID_SIZE

# Colors
COLOR_BG_DARK = (20, 20, 30)
COLOR_BG_LIGHT = (40, 40, 55)
COLOR_GRID = (50, 50, 70)

COLOR_SNAKE_HEAD = (100, 255, 100)
COLOR_SNAKE_BODY = (50, 200, 50)
COLOR_FOOD = (255, 100, 100)
COLOR_OBSTACLE = (150, 150, 150)
COLOR_WALL = (100, 100, 100)

COLOR_TEXT_WHITE = (240, 240, 240)
COLOR_TEXT_HIGHLIGHT = (255, 215, 0)
COLOR_BUTTON_HOVER = (70, 70, 90)

# Difficulty & Levels
LEVEL_CONFIG = {
    1: {
        'speed': 10,
        'food_score': 10,
        'obstacles': False,
        'moving_obstacles': False,
        'target_score': 100
    },
    2: {
        'speed': 15,
        'food_score': 15,
        'obstacles': True,
        'moving_obstacles': False,
        'target_score': 250
    },
    3: {
        'speed': 20,
        'food_score': 20,
        'obstacles': True,
        'moving_obstacles': True,
        'target_score': 999999 # Endless or high
    }
}

# UI
FONT_MAIN = "Arial Rounded MT Bold" # Fallback handled in code
FONT_SIZE_TITLE = 72
FONT_SIZE_MENU = 48
FONT_SIZE_HUD = 24
