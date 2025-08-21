#WAP to implement greedy best first search. 
import heapq

def greedy_bfs(graph, heuristics, start, goal):
    visited = set()
    pq = [(heuristics[start], start)]

    print("Greedy Best-First Search Path:")

    while pq:
        h, node = heapq.heappop(pq)

        if node in visited:
            continue

        print(node, end=' ')
        visited.add(node)

        if node == goal:
            print("Goal reached!")
            break

        for neighbor in graph.get(node, []):
            if neighbor not in visited:
                heapq.heappush(pq, (heuristics[neighbor], neighbor))

graph = {
    'A': ['B', 'C'],
    'B': ['D', 'E'],
    'C': ['F'],
    'D': [],
    'E': ['F'],
    'F': []
}

heuristics = {
    'A': 5,
    'B': 2,
    'C': 4,
    'D': 6,
    'E': 1,
    'F': 0
}

greedy_bfs(graph, heuristics, 'A', 'F')
