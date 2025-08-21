# WAP to implement BFS for a graph.

def bfs(graph, start):
    visited = []
    queue = []

    visited.append(start)
    queue.append(start)

    print("BFS Traversal:")

    while queue:
        node = queue.pop(0)
        print(node, end=' ')

        for neighbor in graph[node]:
            if neighbor not in visited:
                visited.append(neighbor)
                queue.append(neighbor)

graph = {
    '1': ['2', '0'],
    '0': ['1', '2'],
    '2': ['0', '3', '4'],
    '3': [],
    '4': []
}

bfs(graph, '1')