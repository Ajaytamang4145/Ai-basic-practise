#WAP to implement Uniform-cost search.
import heapq

def uniform_cost_search(graph, start, goal):
    visited = set()
    pq = [(0, start)]

    print("Path & Costs:")

    while pq:
        cost, node = heapq.heappop(pq)

        if node in visited:
            continue

        print(f"Visited: {node} with cost: {cost}")
        visited.add(node)

        if node == goal:
            print("Goal reached!")
            break

        for neighbor, weight in graph.get(node, []):
            if neighbor not in visited:
                heapq.heappush(pq, (cost + weight, neighbor))

graph = {
    'A': [('B', 1), ('C', 4)],
    'B': [('D', 2), ('E', 5)],
    'C': [('F', 3)],
    'D': [],
    'E': [('F', 1)],
    'F': []
}

uniform_cost_search(graph, 'A', 'F')
