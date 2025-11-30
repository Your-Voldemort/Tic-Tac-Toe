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


def place_mark(board, row, col, player, game_over=False):
    """
    Place a player's mark on the board at the specified position.
    
    Args:
        board: The game board (3x3 list)
        row: Row index (0-2)
        col: Column index (0-2)
        player: Current player ('X' or 'O')
        game_over: Boolean indicating if the game is over (default: False)
        
    Returns:
        bool: True if mark was placed successfully, False if cell was occupied or game is over
    """
    # Prevent moves if game is over
    if game_over:
        return False
    
    # Validate that the cell is empty
    if board[row][col] is not None:
        return False
    
    # Place the mark
    board[row][col] = player
    return True


def switch_player(current_player):
    """
    Switch to the other player.
    
    Args:
        current_player: Current player ('X' or 'O')
        
    Returns:
        str: The other player ('O' if current was 'X', 'X' if current was 'O')
    """
    return 'O' if current_player == 'X' else 'X'


def check_winner(board):
    """
    Check if there is a winner on the board.
    
    Args:
        board: The game board (3x3 list)
        
    Returns:
        str: 'X' or 'O' if there is a winner, None otherwise
    """
    # Check all rows for matching marks
    for row in range(BOARD_ROWS):
        if board[row][0] is not None and board[row][0] == board[row][1] == board[row][2]:
            return board[row][0]
    
    # Check all columns for matching marks
    for col in range(BOARD_COLS):
        if board[0][col] is not None and board[0][col] == board[1][col] == board[2][col]:
            return board[0][col]
    
    # Check diagonal (top-left to bottom-right)
    if board[0][0] is not None and board[0][0] == board[1][1] == board[2][2]:
        return board[0][0]
    
    # Check diagonal (top-right to bottom-left)
    if board[0][2] is not None and board[0][2] == board[1][1] == board[2][0]:
        return board[0][2]
    
    # No winner found
    return None


def check_draw(board):
    """
    Check if the game is a draw (all cells filled with no winner).
    
    Args:
        board: The game board (3x3 list)
        
    Returns:
        bool: True if the game is a draw, False otherwise
    """
    # First check if there's a winner - if so, it's not a draw
    if check_winner(board) is not None:
        return False
    
    # Check if all cells are filled
    for row in range(BOARD_ROWS):
        for col in range(BOARD_COLS):
            if board[row][col] is None:
                return False
    
    # All cells filled and no winner = draw
    return True


def update_game_state(board):
    """
    Update game state by checking for win or draw conditions.
    
    Args:
        board: The game board (3x3 list)
        
    Returns:
        tuple: (game_over, winner) where game_over is bool and winner is 'X', 'O', 'Draw', or None
    """
    # Check for a winner
    winner = check_winner(board)
    if winner is not None:
        return (True, winner)
    
    # Check for a draw
    if check_draw(board):
        return (True, 'Draw')
    
    # Game is still ongoing
    return (False, None)
