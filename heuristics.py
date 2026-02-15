# heuristics.py
# I put all Uniform Cost Search and A* heuristics in this file.

BOARD_SIZE = 3
GOAL_STATE = (1, 2, 3, 4, 5, 6, 7, 8, 0)


def uniform_cost_heuristic(current_state, goal_state=GOAL_STATE):
    # Uniform Cost Search is basically A* with h(n)=0, so heuristic is always 0
    return 0


def misplaced_tile_heuristic(current_state, goal_state=GOAL_STATE):
    # count how many tiles are not in the right position
    # ignore 0 because it is the blank tile
    misplaced_count = 0
    for index, tile in enumerate(current_state):
        if tile != 0 and tile != goal_state[index]:
            misplaced_count += 1
    return misplaced_count


def manhattan_distance_heuristic(current_state, goal_state=GOAL_STATE):
    # first, map each tile to its goal row/col position
    goal_position = {}
    for goal_index, tile in enumerate(goal_state):
        goal_row = goal_index // BOARD_SIZE
        goal_col = goal_index % BOARD_SIZE
        goal_position[tile] = (goal_row, goal_col)

    total_distance = 0

    # then, for each tile in current state, add row diff + col diff
    # again skip 0 because blank tile does not count
    for current_index, tile in enumerate(current_state):
        if tile == 0:
            continue

        current_row = current_index // BOARD_SIZE
        current_col = current_index % BOARD_SIZE

        goal_row, goal_col = goal_position[tile]
        total_distance += abs(current_row - goal_row) + abs(current_col - goal_col)

    return total_distance


def choose_heuristic(choice):
    # user menu choice -> (algorithm name, function)
    options = {
        "1": ("Uniform Cost Search", uniform_cost_heuristic),
        "2": ("A* with Misplaced Tile heuristic", misplaced_tile_heuristic),
        "3": ("A* with Manhattan Distance heuristic", manhattan_distance_heuristic),
    }

    # throw error if input is not valid
    if choice not in options:
        raise ValueError("Invalid algorithm choice. Please enter 1, 2, or 3.")

    return options[choice]
