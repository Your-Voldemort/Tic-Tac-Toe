"""
Tic-Tac-Toe Game using Pygame
A two-player game where players take turns placing X and O marks on a 3x3 grid.
"""

import pygame
import sys

# Constants
WIDTH = 600
HEIGHT = 600
LINE_WIDTH = 15
BOARD_ROWS = 3
BOARD_COLS = 3
SQUARE_SIZE = WIDTH // BOARD_ROWS
CIRCLE_RADIUS = SQUARE_SIZE // 3
CIRCLE_WIDTH = 15
CROSS_WIDTH = 25
SPACE = SQUARE_SIZE // 4

# Colors (RGB)
BG_COLOR = (255, 255, 255)  # White
LINE_COLOR = (0, 0, 0)  # Black
CIRCLE_COLOR = (255, 0, 0)  # Red
CROSS_COLOR = (0, 0, 255)  # Blue
MESSAGE_COLOR = (0, 128, 0)  # Green

# Game state
board = None
current_player = None
game_over = None
winner = None
