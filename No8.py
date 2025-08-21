#WAP to implement Hill Climbing (Steepest Ascent) Search.
def hill_climb(start, goal, graph, heuristics):
    current = start
    print("Hill Climbing Path:")

    while True:
        print(f"Current Node: {current}, h={heuristics[current]}")

        if current == goal:
            print("Goal reached!")
            break

        neighbors = graph.get(current, [])
        if not neighbors:
            print("No better neighbor found.")
            break

        next_node = min(neighbors, key=lambda x: heuristics[x])
        if heuristics[next_node] >= heuristics[current]:
            print("Stuck at local maximum.")
            break

        current = next_node

graph = {
    'A': ['B', 'C'],
    'B': ['D', 'E'],
    'C': ['F'],
    'D': [],
    'E': ['F'],
    'F': []
}

heuristics = {
    'A': 6,
    'B': 5,
    'C': 4,
    'D': 3,
    'E': 2,
    'F': 0
}

hill_climb('A', 'F', graph, heuristics)
