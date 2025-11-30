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


if __name__ == '__main__':
    unittest.main()
