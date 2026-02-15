# puzzle.py
# this file has the 8-puzzle rules: parsing input, checking goal, generating moves, solvability

BOARD_SIZE = 3
GOAL_STATE = (1, 2, 3, 4, 5, 6, 7, 8, 0)


def parse_state_input(raw_text):
    # split user input into tokens
    parts = raw_text.strip().split()

    # must be exactly 9 numbers for 3x3 board
    if len(parts) != 9:
        raise ValueError("You must enter exactly 9 numbers.")

    # convert tokens to integers
    try:
        numbers = [int(x) for x in parts]
    except ValueError:
        raise ValueError("All values must be integers from 0 to 8.")

    # must contain each number 0..8 exactly once
    if sorted(numbers) != list(range(9)):
        raise ValueError("Numbers must be exactly 0 through 8, each used once.")

    return tuple(numbers)


def print_state(state):
    # print board in 3 rows
    for i in range(0, 9, 3):
        print(state[i:i + 3])


def goal_test(current_state, goal_state=GOAL_STATE):
    # true if current board matches goal board
    return current_state == goal_state


def get_blank_index(current_state):
    # blank tile is represented by 0
    return current_state.index(0)


def Expand(current_state):
    # find where blank is right now
    blank_index = get_blank_index(current_state)
    blank_row = blank_index // BOARD_SIZE
    blank_col = blank_index % BOARD_SIZE

    # possible blank moves: up, down, left, right
    directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]
    next_states = []

    for row_change, col_change in directions:
        new_row = blank_row + row_change
        new_col = blank_col + col_change

        # skip moves that go off the board
        if new_row < 0 or new_row >= BOARD_SIZE or new_col < 0 or new_col >= BOARD_SIZE:
            continue

        new_blank_index = new_row * BOARD_SIZE + new_col

        # make new state by swapping blank with neighbor tile
        state_list = list(current_state)
        state_list[blank_index], state_list[new_blank_index] = (
            state_list[new_blank_index],
            state_list[blank_index],
        )

        # save as tuple so state is immutable/hashable
        next_states.append(tuple(state_list))

    return next_states


def is_solvable(current_state):
    # for 3x3 puzzle:
    # puzzle is solvable if inversion count is even
    numbers_only = [num for num in current_state if num != 0]
    inversion_count = 0

    for left_index in range(len(numbers_only)):
        for right_index in range(left_index + 1, len(numbers_only)):
            if numbers_only[left_index] > numbers_only[right_index]:
                inversion_count += 1

    return inversion_count % 2 == 0
