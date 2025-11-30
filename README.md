# Tic Tac Toe Game

A classic Tic Tac Toe (Noughts and Crosses) implementation built with Python and Pygame, featuring a fully-tested codebase with both unit tests and property-based tests.

## Table of Contents

- [Overview](#overview)
- [Features](#features)
- [Requirements](#requirements)
- [Installation](#installation)
- [Usage](#usage)
- [Game Rules](#game-rules)
- [Project Structure](#project-structure)
- [API Reference](#api-reference)
- [Testing](#testing)
- [Controls](#controls)

## Overview

This project implements a two-player Tic Tac Toe game with a graphical interface powered by Pygame. The game features proper game state management, win detection, and comprehensive test coverage including unit tests and property-based tests using Hypothesis.

**Player X** uses blue diagonal lines, while **Player O** uses red circles. The game detects horizontal, vertical, and diagonal wins, as well as draw conditions.

## Features

- ✅ **Graphical User Interface** - Built with Pygame for smooth, interactive gameplay
- ✅ **Two-Player Mode** - Take turns placing marks on a 3×3 grid
- ✅ **Automatic Win Detection** - Detects horizontal, vertical, and diagonal wins
- ✅ **Draw Detection** - Recognizes when the board is full with no winner
- ✅ **Game Restart** - Press SPACE to restart after a game ends
- ✅ **Comprehensive Testing** - Unit tests and property-based tests with Hypothesis
- ✅ **Clean Code Architecture** - Well-documented functions with clear separation of concerns

## Requirements

- Python 3.7+
- pygame >= 2.0.0
- pytest >= 7.0.0
- hypothesis >= 6.0.0

## Installation

### 1. Clone or Download the Project

```bash
cd "d:\Stuff\Projecta\Tic Tac Toe"
```

### 2. Create a Virtual Environment (Optional but Recommended)

```powershell
python -m venv tic
```

### 3. Activate the Virtual Environment

**On Windows (PowerShell):**
```powershell
.\tic\Scripts\Activate.ps1
```

**On Windows (Command Prompt):**
```cmd
.\tic\Scripts\activate.bat
```

**On macOS/Linux:**
```bash
source tic/bin/activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

## Usage

### Running the Game

```bash
python tic_tac_toe.py
```

The game window will open with a 3×3 grid ready for play.

### Running Tests

Run all tests:
```bash
pytest test_tic_tac_toe.py -v
```

Run only unit tests:
```bash
pytest test_tic_tac_toe.py::TestTicTacToe -v
```

Run only property-based tests:
```bash
pytest test_tic_tac_toe.py -v -k "test_property"
```

Run with coverage report:
```bash
pytest test_tic_tac_toe.py --cov=tic_tac_toe
```

## Game Rules

1. **Players**: Two players take turns (X and O)
2. **Starting Player**: X always goes first
3. **Placement**: Click on any empty cell to place your mark
4. **Winning Conditions**:
   - Three marks in a row (horizontal)
   - Three marks in a column (vertical)
   - Three marks diagonally (either direction)
5. **Draw**: If all 9 cells are filled with no winner, the game is a draw
6. **Game Over**: Once a winner is determined or the board is full, no more moves can be made
7. **Restart**: Press SPACE to restart the game after it ends

## Project Structure

```
Tic Tac Toe/
├── tic_tac_toe.py          # Main game implementation
├── test_tic_tac_toe.py     # Comprehensive test suite
├── requirements.txt         # Python dependencies
└── README.md               # This file
```

### File Descriptions

**tic_tac_toe.py** - Main game file containing:
- Game initialization and main loop
- Board management functions
- Win/draw detection logic
- Pygame rendering functions
- Event handling (mouse clicks, keyboard input)

**test_tic_tac_toe.py** - Test suite containing:
- Unit tests for specific game scenarios
- Property-based tests using Hypothesis
- Tests for board initialization, win detection, draw detection
- Tests for move validation and game state management

## API Reference

### Core Game Functions

#### `initialize_board()`
Creates and returns an empty 3×3 game board.

**Returns**: `list` - A 3×3 list of lists with all values set to `None`

```python
board = tic_tac_toe.initialize_board()
```

#### `place_mark(board, row, col, player, game_over=False)`
Places a player's mark on the board at the specified position.

**Parameters**:
- `board` (list): The game board
- `row` (int): Row index (0-2)
- `col` (int): Column index (0-2)
- `player` (str): 'X' or 'O'
- `game_over` (bool): If True, prevents placing marks

**Returns**: `bool` - True if mark placed successfully, False otherwise

```python
success = tic_tac_toe.place_mark(board, 0, 0, 'X')
```

#### `check_winner(board)`
Checks if there is a winner on the board.

**Parameters**:
- `board` (list): The game board

**Returns**: `str` - 'X' or 'O' if there's a winner, `None` otherwise

```python
winner = tic_tac_toe.check_winner(board)
```

#### `check_draw(board)`
Checks if the game is a draw (all cells filled with no winner).

**Parameters**:
- `board` (list): The game board

**Returns**: `bool` - True if the game is a draw, False otherwise

```python
is_draw = tic_tac_toe.check_draw(board)
```

#### `update_game_state(board)`
Updates game state by checking for win or draw conditions.

**Parameters**:
- `board` (list): The game board

**Returns**: `tuple` - (game_over, winner) where game_over is bool and winner is 'X', 'O', 'Draw', or None

```python
game_over, winner = tic_tac_toe.update_game_state(board)
```

#### `switch_player(current_player)`
Switches to the other player.

**Parameters**:
- `current_player` (str): Current player ('X' or 'O')

**Returns**: `str` - The other player ('O' if current was 'X', 'X' if current was 'O')

```python
next_player = tic_tac_toe.switch_player('X')  # Returns 'O'
```

#### `get_cell_from_mouse(pos)`
Converts mouse click coordinates to board cell position.

**Parameters**:
- `pos` (tuple): (x, y) pixel coordinates from mouse click

**Returns**: `tuple` - (row, col) board position, or None if click is outside grid

```python
cell = tic_tac_toe.get_cell_from_mouse(pygame.mouse.get_pos())
```

#### `restart_game()`
Resets the game to its initial state.

**Returns**: `tuple` - (board, current_player, game_over, winner) all reset to initial values

```python
board, current_player, game_over, winner = tic_tac_toe.restart_game()
```

### Rendering Functions

#### `draw_grid(screen)`
Draws the 3×3 grid lines on the screen.

#### `draw_marks(screen, board)`
Draws X and O marks on the board based on current game state.

#### `draw_message(screen, text)`
Displays end-game message on the screen.

## Testing

### Test Coverage

The test suite includes **15+ test cases** covering:

- ✅ **Initialization Tests**: Board setup and initial game state
- ✅ **Win Detection Tests**: Horizontal, vertical, and diagonal wins
- ✅ **Draw Detection Tests**: Full board with no winner scenarios
- ✅ **Move Validation Tests**: Valid and invalid move handling
- ✅ **Game State Tests**: Player alternation and game over conditions
- ✅ **Coordinate Conversion Tests**: Mouse click to board position mapping
- ✅ **Restart Tests**: Game reset functionality

### Property-Based Tests

The suite uses Hypothesis to generate randomized test cases for:

- Empty cells contain no marks
- Valid moves place marks correctly
- Occupied cells cannot be overwritten
- Player alternation works correctly
- Win detection for all win types
- Game over state prevents moves
- Restart resets all state

### Running Tests

```bash
# Run all tests with verbose output
pytest test_tic_tac_toe.py -v

# Run specific test class
pytest test_tic_tac_toe.py::TestTicTacToe -v

# Run specific test
pytest test_tic_tac_toe.py::TestTicTacToe::test_horizontal_win_example -v

# Run with coverage
pytest test_tic_tac_toe.py --cov=tic_tac_toe --cov-report=html

# Run only property-based tests (100 examples each)
pytest test_tic_tac_toe.py -k "test_property" -v
```

## Controls

| Control | Action |
|---------|--------|
| **Left Mouse Click** | Place your mark on a cell |
| **SPACE** | Restart the game after it ends |
| **Close Window** | Exit the game |

## Game Display

- **Grid**: 600×600 pixel window divided into a 3×3 grid
- **Player X**: Represented by blue diagonal lines (✕)
- **Player O**: Represented by red circles (●)
- **Messages**: Green text displays the winner or indicates a draw

## Example Game Session

```
1. Game starts with X's turn
2. Player X clicks a cell → Blue X appears
3. Player O clicks a different cell → Red O appears
4. Players alternate turns until:
   - One player gets 3 in a row → "Player X Wins!" or "Player O Wins!"
   - All 9 cells are filled with no winner → "It's a Draw!"
5. Press SPACE to restart with a fresh board
```

## Color Scheme

| Element | Color | RGB |
|---------|-------|-----|
| Background | White | (255, 255, 255) |
| Grid Lines | Black | (0, 0, 0) |
| Player X | Blue | (0, 0, 255) |
| Player O | Red | (255, 0, 0) |
| Messages | Green | (0, 128, 0) |

## Technical Details

- **Language**: Python 3.7+
- **Graphics Library**: Pygame 2.0+
- **Testing Framework**: pytest + Hypothesis
- **Window Resolution**: 600×600 pixels
- **Frame Rate**: 60 FPS
- **Board Size**: 3×3 grid (9 cells)

## Error Handling

The game handles:
- Invalid mouse clicks outside the grid
- Attempts to place marks on occupied cells
- Attempts to place marks after game ends
- Proper cleanup on window close

## Future Enhancements

Possible improvements for future versions:
- AI opponent (single-player mode)
- Game statistics and score tracking
- Network multiplayer support
- Different board sizes
- Undo/Redo functionality
- Move history/replay
- Sound effects

## License

This project is provided as-is for educational purposes.

## Contributing

To contribute improvements:
1. Run tests to ensure nothing is broken
2. Add tests for new features
3. Ensure code follows existing style conventions
4. Document any new functions

## Troubleshooting

### Game window doesn't open
- Ensure Pygame is installed: `pip install pygame`
- Check that your display supports 600×600 resolution

### Tests fail
- Ensure all dependencies are installed: `pip install -r requirements.txt`
- Run tests from the project root directory

### Pygame import error
- Activate the virtual environment: `.\tic\Scripts\Activate.ps1` (Windows)
- Reinstall Pygame: `pip install --upgrade pygame`

---

**Enjoy the game! 🎮**
