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


def initialize_board():
    """
    Initialize and return a 3x3 game board with all cells empty.
    
    Returns:
        list: A 3x3 list of lists with all values set to None
    """
    return [[None for _ in range(BOARD_COLS)] for _ in range(BOARD_ROWS)]


def get_cell_from_mouse(pos):
    """
    Convert mouse click coordinates to board cell position.
    
    Args:
        pos: Tuple of (x, y) pixel coordinates from mouse click
        
    Returns:
        tuple: (row, col) board position, or None if click is outside grid
    """
    x, y = pos
    
    # Check if click is within the board boundaries
    if x < 0 or x >= WIDTH or y < 0 or y >= HEIGHT:
        return None
    
    # Calculate row and column from pixel coordinates
    col = x // SQUARE_SIZE
    row = y // SQUARE_SIZE
    
    # Ensure row and col are within valid range (0-2)
    if row < 0 or row >= BOARD_ROWS or col < 0 or col >= BOARD_COLS:
        return None
    
    return (row, col)
