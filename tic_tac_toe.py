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


def draw_grid(screen):
    """
    Draw the 3x3 grid lines on the screen.
    
    Args:
        screen: Pygame screen surface to draw on
    """
    # Draw two vertical lines
    pygame.draw.line(screen, LINE_COLOR, (SQUARE_SIZE, 0), (SQUARE_SIZE, HEIGHT), LINE_WIDTH)
    pygame.draw.line(screen, LINE_COLOR, (2 * SQUARE_SIZE, 0), (2 * SQUARE_SIZE, HEIGHT), LINE_WIDTH)
    
    # Draw two horizontal lines
    pygame.draw.line(screen, LINE_COLOR, (0, SQUARE_SIZE), (WIDTH, SQUARE_SIZE), LINE_WIDTH)
    pygame.draw.line(screen, LINE_COLOR, (0, 2 * SQUARE_SIZE), (WIDTH, 2 * SQUARE_SIZE), LINE_WIDTH)


def draw_marks(screen, board):
    """
    Draw X and O marks on the board based on current game state.
    
    Args:
        screen: Pygame screen surface to draw on
        board: The game board (3x3 list)
    """
    for row in range(BOARD_ROWS):
        for col in range(BOARD_COLS):
            if board[row][col] == 'X':
                # Draw X as two diagonal lines
                # Calculate center of the cell
                center_x = col * SQUARE_SIZE + SQUARE_SIZE // 2
                center_y = row * SQUARE_SIZE + SQUARE_SIZE // 2
                
                # Draw diagonal from top-left to bottom-right
                pygame.draw.line(
                    screen, 
                    CROSS_COLOR,
                    (center_x - SPACE, center_y - SPACE),
                    (center_x + SPACE, center_y + SPACE),
                    CROSS_WIDTH
                )
                
                # Draw diagonal from top-right to bottom-left
                pygame.draw.line(
                    screen,
                    CROSS_COLOR,
                    (center_x + SPACE, center_y - SPACE),
                    (center_x - SPACE, center_y + SPACE),
                    CROSS_WIDTH
                )
                
            elif board[row][col] == 'O':
                # Draw O as a circle
                # Calculate center of the cell
                center_x = col * SQUARE_SIZE + SQUARE_SIZE // 2
                center_y = row * SQUARE_SIZE + SQUARE_SIZE // 2
                
                # Draw circle centered in the cell
                pygame.draw.circle(
                    screen,
                    CIRCLE_COLOR,
                    (center_x, center_y),
                    CIRCLE_RADIUS,
                    CIRCLE_WIDTH
                )


def draw_message(screen, text):
    """
    Display end-game message on the screen.
    
    Args:
        screen: Pygame screen surface to draw on
        text: Message text to display (winner or draw message)
    """
    # Initialize font
    pygame.font.init()
    font = pygame.font.Font(None, 60)
    
    # Render the main message
    text_surface = font.render(text, True, MESSAGE_COLOR)
    text_rect = text_surface.get_rect(center=(WIDTH // 2, HEIGHT // 2 - 50))
    screen.blit(text_surface, text_rect)
    
    # Render restart instruction
    restart_font = pygame.font.Font(None, 40)
    restart_text = restart_font.render("Press SPACE to restart", True, MESSAGE_COLOR)
    restart_rect = restart_text.get_rect(center=(WIDTH // 2, HEIGHT // 2 + 50))
    screen.blit(restart_text, restart_rect)


def restart_game():
    """
    Reset the game to its initial state.
    
    This function resets the board to empty, sets the current player to 'X',
    clears the game_over flag, and clears the winner.
    
    Returns:
        tuple: (board, current_player, game_over, winner) - all reset to initial values
    """
    board = initialize_board()
    current_player = 'X'
    game_over = False
    winner = None
    
    return board, current_player, game_over, winner


def main():
    """
    Main game function that initializes Pygame and runs the game loop.
    
    This function:
    - Initializes Pygame
    - Creates the game window
    - Sets the window title
    - Runs the main game loop handling events, updating state, and rendering
    """
    global board, current_player, game_over, winner
    
    # Initialize Pygame
    pygame.init()
    
    # Create game window with specified dimensions
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    
    # Set window title
    pygame.display.set_caption('Tic-Tac-Toe')
    
    # Initialize game state
    board = initialize_board()
    current_player = 'X'
    game_over = False
    winner = None
    
    # Create clock for controlling frame rate
    clock = pygame.time.Clock()
    
    # Main game loop
    running = True
    while running:
        # Process events
        for event in pygame.event.get():
            # Handle QUIT event for window close
            if event.type == pygame.QUIT:
                running = False
            
            # Handle MOUSEBUTTONDOWN for cell clicks
            elif event.type == pygame.MOUSEBUTTONDOWN and not game_over:
                # Get mouse position
                mouse_pos = pygame.mouse.get_pos()
                
                # Convert to board cell
                cell = get_cell_from_mouse(mouse_pos)
                
                if cell is not None:
                    row, col = cell
                    
                    # Attempt to place mark
                    if place_mark(board, row, col, current_player, game_over):
                        # Check win/draw conditions
                        game_over, winner = update_game_state(board)
                        
                        # Switch player if game is not over
                        if not game_over:
                            current_player = switch_player(current_player)
            
            # Handle KEYDOWN for restart
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE and game_over:
                    # Restart the game
                    board, current_player, game_over, winner = restart_game()
        
        # Render
        # Fill background
        screen.fill(BG_COLOR)
        
        # Draw grid
        draw_grid(screen)
        
        # Draw marks
        draw_marks(screen, board)
        
        # Draw end-game message if game is over
        if game_over:
            if winner == 'Draw':
                draw_message(screen, "It's a Draw!")
            else:
                draw_message(screen, f"Player {winner} Wins!")
        
        # Update display
        pygame.display.flip()
        
        # Control frame rate (60 FPS)
        clock.tick(60)
    
    # Clean up and quit
    pygame.quit()
    sys.exit()


if __name__ == '__main__':
    main()
