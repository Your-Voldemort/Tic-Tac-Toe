"""
Script to run all property-based tests
"""
import test_tic_tac_toe

print("Running Property-Based Tests...")
print("=" * 60)

# List of all property test functions
property_tests = [
    ("Property 1: Empty cells have no marks", test_tic_tac_toe.test_property_empty_cells_have_no_marks),
    ("Property 2: Valid moves place marks", test_tic_tac_toe.test_property_valid_moves_place_marks),
    ("Property 3: Occupied cells are immutable", test_tic_tac_toe.test_property_occupied_cells_are_immutable),
    ("Property 4: Player alternation", test_tic_tac_toe.test_property_player_alternation),
    ("Property 5: Horizontal win detection", test_tic_tac_toe.test_property_horizontal_win_detection),
    ("Property 6: Vertical win detection", test_tic_tac_toe.test_property_vertical_win_detection),
    ("Property 7: Diagonal win detection", test_tic_tac_toe.test_property_diagonal_win_detection),
    ("Property 8: Winner state is set", test_tic_tac_toe.test_property_winner_state_is_set),
    ("Property 9: Game over prevents moves", test_tic_tac_toe.test_property_game_over_prevents_moves),
    ("Property 10: Draw detection", test_tic_tac_toe.test_property_draw_detection),
    ("Property 11: Draw state is set", test_tic_tac_toe.test_property_draw_state_is_set),
]

passed = 0
failed = 0
errors = []

for name, test_func in property_tests:
    try:
        print(f"\nRunning: {name}")
        test_func()
        print(f"✓ PASSED")
        passed += 1
    except Exception as e:
        print(f"✗ FAILED: {str(e)}")
        failed += 1
        errors.append((name, str(e)))

print("\n" + "=" * 60)
print(f"Results: {passed} passed, {failed} failed out of {len(property_tests)} tests")

if errors:
    print("\nFailed tests:")
    for name, error in errors:
        print(f"  - {name}")
        print(f"    Error: {error}")
