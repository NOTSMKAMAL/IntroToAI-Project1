# main.py
# simple driver file: set up puzzle -> run search -> print results

from problem import initialize_problem
from search import General_Search
from puzzle import print_state


def display_result(result, algorithm_name):
    # print summary header
    print("\n=== RESULT ===")

    # if search failed, stop here
    if not result["solved"]:
        print("No solution found.")
        return

    # print basic stats
    print(f"Algorithm: {algorithm_name}")
    print(f"Depth: {result['depth']}")
    print(f"Nodes expanded: {result['nodes_expanded']}")
    print(f"Max queue size: {result['max_queue_size']}")

    # optional: show full path from start state to goal
    show_path = input("\nShow solution path? (y/n): ").strip().lower()
    if show_path == "y":
        for step, state in enumerate(result["path"]):
            print(f"\nStep {step}:")
            print_state(state)


def main():
    # initialize puzzle setup and selected algorithm
    try:
        setup = initialize_problem()
    except ValueError as error:
        # handle invalid user input cleanly
        print(f"Input error: {error}")
        return

    # stop early if puzzle parity says unsolvable
    if not setup["solvable"]:
        print("\nThis puzzle is not solvable.")
        return

    # run general search with chosen queueing function
    result = General_Search(
        problem=setup["problem"],
        QUEUEING_FUNCTION=setup["queueing_function"],
    )

    # print final output
    display_result(result, setup["algorithm_name"])


# standard Python entry point
if __name__ == "__main__":
    main()
