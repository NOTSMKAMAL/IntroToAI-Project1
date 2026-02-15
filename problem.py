# problem.py
# this file handles user input and builds the problem setup for General_Search

from puzzle import GOAL_STATE, parse_state_input, is_solvable, goal_test, Expand
from heuristics import choose_heuristic
from search import build_queueing_function


def format_board(state):
    # show 0 as blank so the board looks cleaner
    cells = [" " if value == 0 else str(value) for value in state]

    row1 = f" {cells[0]} | {cells[1]} | {cells[2]} "
    row2 = f" {cells[3]} | {cells[4]} | {cells[5]} "
    row3 = f" {cells[6]} | {cells[7]} | {cells[8]} "

    return "\n---+---+---\n".join([row1, row2, row3])


def get_initial_state_from_user():
    # preset puzzles (all solvable)
    preset_puzzles = {
        "1": ("Depth 2", (1, 2, 3, 4, 5, 6, 0, 7, 8)),
        "2": ("Depth 12", (1, 3, 6, 5, 0, 7, 4, 8, 2)),
        "3": ("depth 24", (0, 7, 2, 4, 6, 1, 3, 5, 8)),
      
    }

    print("8-Puzzle Solver")
    print("\nChoose a starting puzzle:")

    # print each preset with a board preview
    for key, (name, state) in preset_puzzles.items():
        print(f"\n{key}) {name}")
        print(format_board(state))

    print("\n5) Enter custom puzzle")
    choice = input("Choice: ").strip()

    # choose one of the preset puzzles
    if choice in preset_puzzles:
        return preset_puzzles[choice][1]

    # custom puzzle typed by user
    if choice == "5":
        raw = input(
            "Enter 9 numbers (0-8), separated by spaces.\n"
            "Example: 1 2 3 4 0 6 7 5 8\n> "
        )
        return parse_state_input(raw)

    # invalid menu option
    raise ValueError("Invalid choice for initial state.")


def get_algorithm_choice_from_user():
    # ask user which search/heuristic to use
    print("\nChoose algorithm:")
    print("1) Uniform Cost Search")
    print("2) A* with Misplaced Tile heuristic")
    print("3) A* with Manhattan Distance heuristic")
    choice = input("Choice: ").strip()

    # only allow 1, 2, or 3
    if choice not in {"1", "2", "3"}:
        raise ValueError("Invalid algorithm choice.")

    return choice


def initialize_problem():
    # read initial state and check solvability first
    initial_state = get_initial_state_from_user()
    solvable = is_solvable(initial_state)

    # get algorithm + heuristic from user choice
    algo_choice = get_algorithm_choice_from_user()
    algorithm_name, heuristic_function = choose_heuristic(algo_choice)

    # build queue ordering rule for UCS/A*
    queueing_function = build_queueing_function(heuristic_function, GOAL_STATE)

    # package everything General_Search needs
    problem = {
        "INITIAL_STATE": initial_state,
        "GOAL_STATE": GOAL_STATE,
        "GOAL_TEST": goal_test,
        "OPERATORS": Expand,
        "HEURISTIC_FUNCTION": heuristic_function,
    }

    # return full setup dictionary used by main.py
    return {
        "problem": problem,
        "queueing_function": queueing_function,
        "algorithm_name": algorithm_name,
        "solvable": solvable,
    }
