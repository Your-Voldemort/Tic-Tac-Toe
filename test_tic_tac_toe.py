"""
Test suite for Tic-Tac-Toe game
Includes both unit tests and property-based tests using Hypothesis
"""

import unittest
from hypothesis import given, strategies as st, settings
import tic_tac_toe


class TestTicTacToe(unittest.TestCase):
    """Unit tests for specific Tic-Tac-Toe scenarios"""
    
    def setUp(self):
        """Set up test fixtures before each test"""
        pass
    
    def test_initial_game_state(self):
        """Test that the game initializes with correct initial state"""
        # Test board initialization
        board = tic_tac_toe.initialize_board()
        self.assertEqual(len(board), 3)
        self.assertEqual(len(board[0]), 3)
        for row in board:
            for cell in row:
                self.assertIsNone(cell)
        
        # Test initial game state values
        board, current_player, game_over, winner = tic_tac_toe.restart_game()
        self.assertEqual(current_player, 'X', "Game should start with player X")
        self.assertFalse(game_over, "Game should not be over at start")
        self.assertIsNone(winner, "There should be no winner at start")
    
    def test_horizontal_win_example(self):
        """Test a specific horizontal win scenario (X wins in row 1)"""
        board = tic_tac_toe.initialize_board()
        
        # Create a horizontal win for X in the middle row
        board[1][0] = 'X'
        board[1][1] = 'X'
        board[1][2] = 'X'
        
        # Check winner detection
        winner = tic_tac_toe.check_winner(board)
        self.assertEqual(winner, 'X', "X should win with horizontal line in row 1")
        
        # Check game state update
        game_over, winner = tic_tac_toe.update_game_state(board)
        self.assertTrue(game_over, "Game should be over after horizontal win")
        self.assertEqual(winner, 'X', "Winner should be X")
    
    def test_vertical_win_example(self):
        """Test a specific vertical win scenario (O wins in column 2)"""
        board = tic_tac_toe.initialize_board()
        
        # Create a vertical win for O in the right column
        board[0][2] = 'O'
        board[1][2] = 'O'
        board[2][2] = 'O'
        
        # Check winner detection
        winner = tic_tac_toe.check_winner(board)
        self.assertEqual(winner, 'O', "O should win with vertical line in column 2")
        
        # Check game state update
        game_over, winner = tic_tac_toe.update_game_state(board)
        self.assertTrue(game_over, "Game should be over after vertical win")
        self.assertEqual(winner, 'O', "Winner should be O")
    
    def test_diagonal_win_example(self):
        """Test a specific diagonal win scenario (X wins on main diagonal)"""
        board = tic_tac_toe.initialize_board()
        
        # Create a diagonal win for X (top-left to bottom-right)
        board[0][0] = 'X'
        board[1][1] = 'X'
        board[2][2] = 'X'
        
        # Check winner detection
        winner = tic_tac_toe.check_winner(board)
        self.assertEqual(winner, 'X', "X should win with diagonal line")
        
        # Check game state update
        game_over, winner = tic_tac_toe.update_game_state(board)
        self.assertTrue(game_over, "Game should be over after diagonal win")
        self.assertEqual(winner, 'X', "Winner should be X")
    
    def test_draw_scenario(self):
        """Test a specific draw scenario with full board and no winner"""
        board = [
            ['X', 'O', 'X'],
            ['X', 'O', 'O'],
            ['O', 'X', 'X']
        ]
        
        # Check that there's no winner
        winner = tic_tac_toe.check_winner(board)
        self.assertIsNone(winner, "There should be no winner in a draw")
        
        # Check draw detection
        is_draw = tic_tac_toe.check_draw(board)
        self.assertTrue(is_draw, "Board should be detected as a draw")
        
        # Check game state update
        game_over, winner = tic_tac_toe.update_game_state(board)
        self.assertTrue(game_over, "Game should be over in a draw")
        self.assertEqual(winner, 'Draw', "Winner should be 'Draw'")
    
    def test_restart_from_end_state(self):
        """Test restarting the game from a completed game state"""
        # Create a winning board state
        board = tic_tac_toe.initialize_board()
        board[0][0] = 'X'
        board[0][1] = 'X'
        board[0][2] = 'X'
        
        # Verify it's a winning state
        winner = tic_tac_toe.check_winner(board)
        self.assertEqual(winner, 'X')
        
        # Restart the game
        new_board, current_player, game_over, winner = tic_tac_toe.restart_game()
        
        # Verify all state is reset
        for row in new_board:
            for cell in row:
                self.assertIsNone(cell, "All cells should be None after restart")
        
        self.assertEqual(current_player, 'X', "Current player should be X after restart")
        self.assertFalse(game_over, "game_over should be False after restart")
        self.assertIsNone(winner, "winner should be None after restart")
    
    def test_board_initialization(self):
        """Test that board initializes with all None values"""
        board = tic_tac_toe.initialize_board()
        self.assertEqual(len(board), 3)
        self.assertEqual(len(board[0]), 3)
        for row in board:
            for cell in row:
                self.assertIsNone(cell)
    
    def test_get_cell_from_mouse_valid(self):
        """Test coordinate conversion for valid clicks"""
        # Top-left cell (0, 0)
        self.assertEqual(tic_tac_toe.get_cell_from_mouse((50, 50)), (0, 0))
        # Center cell (1, 1)
        self.assertEqual(tic_tac_toe.get_cell_from_mouse((300, 300)), (1, 1))
        # Bottom-right cell (2, 2)
        self.assertEqual(tic_tac_toe.get_cell_from_mouse((550, 550)), (2, 2))
    
    def test_invalid_click_handling(self):
        """Test that invalid clicks (outside grid) are handled properly"""
        # Outside grid boundaries
        self.assertIsNone(tic_tac_toe.get_cell_from_mouse((-10, 50)))
        self.assertIsNone(tic_tac_toe.get_cell_from_mouse((50, -10)))
        self.assertIsNone(tic_tac_toe.get_cell_from_mouse((700, 300)))
        self.assertIsNone(tic_tac_toe.get_cell_from_mouse((300, 700)))


# Property-Based Tests

@settings(max_examples=100)
@given(st.integers(min_value=0, max_value=2), st.integers(min_value=0, max_value=2))
def test_property_empty_cells_have_no_marks(row, col):
    """
    Feature: tic-tac-toe-game, Property 1: Empty cells have no marks
    Validates: Requirements 1.3
    
    For any board state, all cells that contain None should not have any visual marks.
    This test verifies that a newly initialized board has all cells set to None.
    """
    board = tic_tac_toe.initialize_board()
    
    # All cells in a newly initialized board should be None (no marks)
    assert board[row][col] is None, f"Cell at ({row}, {col}) should be None but was {board[row][col]}"


@settings(max_examples=100)
@given(
    st.integers(min_value=0, max_value=2),
    st.integers(min_value=0, max_value=2),
    st.sampled_from(['X', 'O'])
)
def test_property_valid_moves_place_marks(row, col, player):
    """
    Feature: tic-tac-toe-game, Property 2: Valid moves place marks
    Validates: Requirements 2.1
    
    For any board state with at least one empty cell and any valid empty cell position,
    placing a mark in that cell should result in the board containing the current player's mark at that position.
    """
    board = tic_tac_toe.initialize_board()
    
    # Place mark on empty cell
    result = tic_tac_toe.place_mark(board, row, col, player)
    
    # Verify the mark was placed successfully
    assert result is True, f"Failed to place mark at ({row}, {col})"
    assert board[row][col] == player, f"Cell at ({row}, {col}) should contain '{player}' but was {board[row][col]}"


@settings(max_examples=100)
@given(
    st.integers(min_value=0, max_value=2),
    st.integers(min_value=0, max_value=2),
    st.sampled_from(['X', 'O']),
    st.sampled_from(['X', 'O'])
)
def test_property_occupied_cells_are_immutable(row, col, first_player, second_player):
    """
    Feature: tic-tac-toe-game, Property 3: Occupied cells are immutable
    Validates: Requirements 2.2
    
    For any board state and any occupied cell position, attempting to place a mark
    in that cell should leave the board unchanged.
    """
    board = tic_tac_toe.initialize_board()
    
    # Place first mark
    tic_tac_toe.place_mark(board, row, col, first_player)
    original_mark = board[row][col]
    
    # Attempt to place second mark in same cell
    result = tic_tac_toe.place_mark(board, row, col, second_player)
    
    # Verify the cell remains unchanged
    assert result is False, f"Should not be able to place mark on occupied cell at ({row}, {col})"
    assert board[row][col] == original_mark, f"Cell at ({row}, {col}) should still contain '{original_mark}' but was {board[row][col]}"


@settings(max_examples=100)
@given(st.sampled_from(['X', 'O']))
def test_property_player_alternation(starting_player):
    """
    Feature: tic-tac-toe-game, Property 4: Player alternation
    Validates: Requirements 2.4, 3.2
    
    For any valid move on a board, the current player should toggle from X to O
    or from O to X after the move is completed.
    """
    current_player = starting_player
    
    # Test alternation
    next_player = tic_tac_toe.switch_player(current_player)
    
    # Verify player switched
    if current_player == 'X':
        assert next_player == 'O', f"After X's turn, player should be O but was {next_player}"
    else:
        assert next_player == 'X', f"After O's turn, player should be X but was {next_player}"
    
    # Verify switching back returns to original
    back_to_original = tic_tac_toe.switch_player(next_player)
    assert back_to_original == current_player, f"Switching twice should return to original player {current_player} but got {back_to_original}"


@settings(max_examples=100)
@given(
    st.integers(min_value=0, max_value=2),  # row index
    st.sampled_from(['X', 'O'])  # player
)
def test_property_horizontal_win_detection(row, player):
    """
    Feature: tic-tac-toe-game, Property 5: Horizontal win detection
    Validates: Requirements 4.1
    
    For any board state where three identical marks (X or O) are aligned in any horizontal row,
    the win detection function should identify that player as the winner.
    """
    board = tic_tac_toe.initialize_board()
    
    # Fill the specified row with the player's marks
    board[row][0] = player
    board[row][1] = player
    board[row][2] = player
    
    # Check that the winner is detected
    winner = tic_tac_toe.check_winner(board)
    assert winner == player, f"Expected winner to be '{player}' for horizontal win in row {row}, but got {winner}"


@settings(max_examples=100)
@given(
    st.integers(min_value=0, max_value=2),  # column index
    st.sampled_from(['X', 'O'])  # player
)
def test_property_vertical_win_detection(col, player):
    """
    Feature: tic-tac-toe-game, Property 6: Vertical win detection
    Validates: Requirements 4.2
    
    For any board state where three identical marks (X or O) are aligned in any vertical column,
    the win detection function should identify that player as the winner.
    """
    board = tic_tac_toe.initialize_board()
    
    # Fill the specified column with the player's marks
    board[0][col] = player
    board[1][col] = player
    board[2][col] = player
    
    # Check that the winner is detected
    winner = tic_tac_toe.check_winner(board)
    assert winner == player, f"Expected winner to be '{player}' for vertical win in column {col}, but got {winner}"


@settings(max_examples=100)
@given(
    st.integers(min_value=0, max_value=1),  # diagonal index (0 or 1)
    st.sampled_from(['X', 'O'])  # player
)
def test_property_diagonal_win_detection(diagonal, player):
    """
    Feature: tic-tac-toe-game, Property 7: Diagonal win detection
    Validates: Requirements 4.3
    
    For any board state where three identical marks (X or O) are aligned in either diagonal,
    the win detection function should identify that player as the winner.
    """
    board = tic_tac_toe.initialize_board()
    
    if diagonal == 0:
        # Top-left to bottom-right diagonal
        board[0][0] = player
        board[1][1] = player
        board[2][2] = player
    else:
        # Top-right to bottom-left diagonal
        board[0][2] = player
        board[1][1] = player
        board[2][0] = player
    
    # Check that the winner is detected
    winner = tic_tac_toe.check_winner(board)
    assert winner == player, f"Expected winner to be '{player}' for diagonal {diagonal} win, but got {winner}"


# Helper strategy to generate a full board with no winner (draw state)
@st.composite
def draw_board(draw):
    """Generate a board that is full but has no winner"""
    # Create a draw scenario: X and O distributed so no one wins
    # Example pattern that guarantees a draw:
    # X O X
    # X O O
    # O X X
    board = [
        ['X', 'O', 'X'],
        ['X', 'O', 'O'],
        ['O', 'X', 'X']
    ]
    return board


@settings(max_examples=100)
@given(draw_board())
def test_property_draw_detection(board):
    """
    Feature: tic-tac-toe-game, Property 10: Draw detection
    Validates: Requirements 5.1
    
    For any board state where all nine cells are filled with marks and no win condition is met,
    the draw detection function should return True.
    """
    # Verify the board is full
    for row in board:
        for cell in row:
            assert cell is not None, "Draw board should have all cells filled"
    
    # Verify there's no winner
    winner = tic_tac_toe.check_winner(board)
    assert winner is None, f"Draw board should have no winner, but got {winner}"
    
    # Check that draw is detected
    is_draw = tic_tac_toe.check_draw(board)
    assert is_draw is True, f"Expected draw to be detected for full board with no winner"


@settings(max_examples=100)
@given(
    st.integers(min_value=0, max_value=2),  # win type: 0=row, 1=col, 2=diagonal
    st.integers(min_value=0, max_value=2),  # position (row/col/diagonal index)
    st.sampled_from(['X', 'O'])  # player
)
def test_property_winner_state_is_set(win_type, position, player):
    """
    Feature: tic-tac-toe-game, Property 8: Winner state is set
    Validates: Requirements 4.4
    
    For any board state that meets a win condition, the game state should reflect
    the correct winner and set the game_over flag to True.
    """
    board = tic_tac_toe.initialize_board()
    
    # Create a winning board based on win_type
    if win_type == 0:
        # Horizontal win
        board[position][0] = player
        board[position][1] = player
        board[position][2] = player
    elif win_type == 1:
        # Vertical win
        board[0][position] = player
        board[1][position] = player
        board[2][position] = player
    else:
        # Diagonal win
        if position == 0:
            # Top-left to bottom-right
            board[0][0] = player
            board[1][1] = player
            board[2][2] = player
        elif position == 1:
            # Top-right to bottom-left
            board[0][2] = player
            board[1][1] = player
            board[2][0] = player
        else:
            # Use first diagonal for position 2
            board[0][0] = player
            board[1][1] = player
            board[2][2] = player
    
    # Update game state
    game_over, winner = tic_tac_toe.update_game_state(board)
    
    # Verify game_over is True and winner is correct
    assert game_over is True, f"Expected game_over to be True for winning board"
    assert winner == player, f"Expected winner to be '{player}' but got {winner}"


@settings(max_examples=100)
@given(draw_board())
def test_property_draw_state_is_set(board):
    """
    Feature: tic-tac-toe-game, Property 11: Draw state is set
    Validates: Requirements 5.2
    
    For any board state that is a draw, the game state should set winner to 'Draw'
    and game_over to True.
    """
    # Update game state
    game_over, winner = tic_tac_toe.update_game_state(board)
    
    # Verify game_over is True and winner is 'Draw'
    assert game_over is True, f"Expected game_over to be True for draw board"
    assert winner == 'Draw', f"Expected winner to be 'Draw' but got {winner}"


@settings(max_examples=100)
@given(
    st.integers(min_value=0, max_value=1),  # end state type: 0=win, 1=draw
    st.integers(min_value=0, max_value=2),  # row to attempt move
    st.integers(min_value=0, max_value=2),  # col to attempt move
    st.sampled_from(['X', 'O'])  # player
)
def test_property_game_over_prevents_moves(end_state_type, row, col, player):
    """
    Feature: tic-tac-toe-game, Property 9: Game over prevents moves
    Validates: Requirements 4.5, 5.3
    
    For any board state where game_over is True (win or draw), attempting to place
    a mark should not modify the board.
    """
    board = tic_tac_toe.initialize_board()
    
    # Create an end-game state
    if end_state_type == 0:
        # Create a winning state (horizontal win in row 0)
        board[0][0] = player
        board[0][1] = player
        board[0][2] = player
    else:
        # Create a draw state
        board = [
            ['X', 'O', 'X'],
            ['X', 'O', 'O'],
            ['O', 'X', 'X']
        ]
    
    # Store original board state
    original_board = [row[:] for row in board]
    
    # Attempt to place a mark with game_over=True
    result = tic_tac_toe.place_mark(board, row, col, player, game_over=True)
    
    # Verify the move was rejected
    assert result is False, f"Should not be able to place mark when game is over"
    
    # Verify the board remains unchanged
    assert board == original_board, f"Board should remain unchanged when game is over"


@settings(max_examples=100)
@given(
    st.integers(min_value=0, max_value=1),  # end state type: 0=win, 1=draw
    st.sampled_from(['X', 'O'])  # winning player
)
def test_property_restart_resets_all_state(end_state_type, player):
    """
    Feature: tic-tac-toe-game, Property 12: Restart resets all state
    Validates: Requirements 6.2, 6.3, 6.4
    
    For any game state (win or draw), triggering a restart should reset the board
    to all None values, set current_player to 'X', set game_over to False, and set winner to None.
    """
    # Create an end-game state
    if end_state_type == 0:
        # Create a winning state (horizontal win in row 0)
        board = tic_tac_toe.initialize_board()
        board[0][0] = player
        board[0][1] = player
        board[0][2] = player
        game_over = True
        winner = player
        current_player = 'O' if player == 'X' else 'X'
    else:
        # Create a draw state
        board = [
            ['X', 'O', 'X'],
            ['X', 'O', 'O'],
            ['O', 'X', 'X']
        ]
        game_over = True
        winner = 'Draw'
        current_player = 'O'
    
    # Restart the game
    new_board, new_current_player, new_game_over, new_winner = tic_tac_toe.restart_game()
    
    # Verify board is reset to all None values
    for row in range(3):
        for col in range(3):
            assert new_board[row][col] is None, f"Cell at ({row}, {col}) should be None after restart but was {new_board[row][col]}"
    
    # Verify current_player is reset to 'X'
    assert new_current_player == 'X', f"Current player should be 'X' after restart but was {new_current_player}"
    
    # Verify game_over is reset to False
    assert new_game_over is False, f"game_over should be False after restart but was {new_game_over}"
    
    # Verify winner is reset to None
    assert new_winner is None, f"winner should be None after restart but was {new_winner}"


if __name__ == '__main__':
    unittest.main()
