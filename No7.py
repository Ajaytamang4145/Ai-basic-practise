#WAP to implement A* search. 
import heapq

def a_star(graph, heuristics, start, goal):
    pq = [(heuristics[start], 0, start)]
    visited = set()

    print("A* Search Path:")

    while pq:
        f, g, node = heapq.heappop(pq)

        if node in visited:
            continue

        print(f"{node} (g={g}, h={heuristics[node]}, f={f})")
        visited.add(node)

        if node == goal:
            print("Goal reached!")
            break

        for neighbor, cost in graph.get(node, []):
            if neighbor not in visited:
                new_g = g + cost
                new_f = new_g + heuristics[neighbor]
                heapq.heappush(pq, (new_f, new_g, neighbor))

graph = {
    'A': [('B', 1), ('C', 4)],
    'B': [('D', 2), ('E', 5)],
    'C': [('F', 3)],
    'D': [],
    'E': [('F', 1)],
    'F': []
}

heuristics = {
    'A': 6,
    'B': 4,
    'C': 4,
    'D': 2,
    'E': 2,
    'F': 0
}

a_star(graph, heuristics, 'A', 'F')
