from collections import deque

# Possible actions from a given state
def get_next_states(state):
    a, b = state
    maxA, maxB = 4, 3  # Capacities of the jugs
    states = []

    # Fill Jug A or Jug B
    states.append((maxA, b))      # Fill A
    states.append((a, maxB))      # Fill B

    # Empty Jug A or Jug B
    states.append((0, b))         # Empty A
    states.append((a, 0))         # Empty B

    # Pour A -> B
    pour = min(a, maxB - b)
    states.append((a - pour, b + pour))

    # Pour B -> A
    pour = min(b, maxA - a)
    states.append((a + pour, b - pour))

    return states

# BFS to find solution
def water_jug_bfs():
    visited = set()
    queue = deque()
    parent = dict()  # To trace path
    start = (0, 0)
    queue.append(start)
    visited.add(start)
    parent[start] = None

    goal_state = None

    while queue:
        current = queue.popleft()
        a, b = current

        if a == 2:  # Goal: 2 gallons in 4-gallon jug
            goal_state = current
            break

        for state in get_next_states(current):
            if state not in visited:
                visited.add(state)
                parent[state] = current
                queue.append(state)

    # Print solution path
    if goal_state:
        path = []
        while goal_state:
            path.append(goal_state)
            goal_state = parent[goal_state]
        path.reverse()
        print("Steps to reach goal (2 gallons in 4-gallon jug):")
        for step in path:
            print(f"Jug A: {step[0]} gal, Jug B: {step[1]} gal")
    else:
        print("No solution found.")

# Run the program
water_jug_bfs()
print("Name: Ajay Tamang, Roll no:94") 

