# search.py


import heapq
from itertools import count


def make_node(state, g_cost, parent_node=None):
    # each node stores state, path cost g, heuristic h, total f, and parent pointer
    return {
        "state": state,
        "g": g_cost,
        "h": 0,
        "f": 0,
        "parent": parent_node,
    }


def MAKE_QUEUE(start_node):
    # heap item format: (f, h, tie_break_order, node)
    nodes = []
    heapq.heappush(nodes, (start_node["f"], start_node["h"], 0, start_node))
    return nodes


def EMPTY(nodes):
    # returns true when queue has no nodes left
    return len(nodes) == 0


def REMOVE_FRONT(nodes):
    # pop node with smallest priority from heap
    return heapq.heappop(nodes)[3]


def EXPAND_NODE(node, operators_function):
    # generate child states and turn each one into a node
    child_states = operators_function(node["state"])
    child_nodes = []
    for child_state in child_states:
        child_nodes.append(make_node(child_state, node["g"] + 1, node))
    return child_nodes


def reconstruct_path(goal_node):
    # follow parent links from goal back to start, then reverse
    path = []
    current = goal_node
    while current is not None:
        path.append(current["state"])
        current = current["parent"]
    path.reverse()
    return path


def build_queueing_function(heuristic_function, goal_state):
    # counter to keep push order stable when f and h tie
    order_counter = count(1)

    def QUEUEING_FUNCTION(nodes, expanded_nodes, best_cost):
        for child_node in expanded_nodes:
            child_state = child_node["state"]
            child_g = child_node["g"]

            # only keep this child if it is a new state or a cheaper path to same state
            if child_state not in best_cost or child_g < best_cost[child_state]:
                best_cost[child_state] = child_g

                # compute h and f, then push to heap
                child_h = heuristic_function(child_state, goal_state)
                child_node["h"] = child_h
                child_node["f"] = child_g + child_h

                heapq.heappush(
                    nodes,
                    (child_node["f"], child_node["h"], next(order_counter), child_node),
                )

        return nodes

    return QUEUEING_FUNCTION


def General_Search(problem, QUEUEING_FUNCTION):
    # create start node from initial state
    start_node = make_node(problem["INITIAL_STATE"], 0, None)

    # initialize start node scores
    start_h = problem["HEURISTIC_FUNCTION"](problem["INITIAL_STATE"], problem["GOAL_STATE"])
    start_node["h"] = start_h
    start_node["f"] = start_node["g"] + start_h

    # initialize priority queue (queue)
    nodes = MAKE_QUEUE(start_node)

    # best known g-cost per state
    best_cost = {problem["INITIAL_STATE"]: 0}
    nodes_expanded = 0
    max_queue_size = 1

    # search loop
    while True:
        # failure case: nothing left to expand
        if EMPTY(nodes):
            return {
                "solved": False,
                "depth": -1,
                "nodes_expanded": nodes_expanded,
                "max_queue_size": max_queue_size,
                "path": [],
            }

        # get best node from queue
        node = REMOVE_FRONT(nodes)

        # skip stale entries in heap
        if node["g"] > best_cost.get(node["state"], float("inf")):
            continue
        # success case: reached goal
        if problem["GOAL_TEST"](node["state"], problem["GOAL_STATE"]):
            path = reconstruct_path(node)
            return {
                "solved": True,
                "depth": len(path) - 1,
                "nodes_expanded": nodes_expanded,
                "max_queue_size": max_queue_size,
                "path": path,
            }

        # expand node and push valid children into queue
        expanded_nodes = EXPAND_NODE(node, problem["OPERATORS"])
        nodes = QUEUEING_FUNCTION(nodes, expanded_nodes, best_cost)

        nodes_expanded += 1
        if len(nodes) > max_queue_size:
            max_queue_size = len(nodes)
