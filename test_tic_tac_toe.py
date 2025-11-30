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
    
    def test_get_cell_from_mouse_invalid(self):
        """Test coordinate conversion for invalid clicks"""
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


if __name__ == '__main__':
    unittest.main()
