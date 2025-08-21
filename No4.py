#WAP to implement DFS for a graph 
def dfs(graph, start, visited):
    visited.append(start)
    print(start, end=' ')

    for neighbor in graph[start]:
        if neighbor not in visited:
            dfs(graph, neighbor, visited)

graph = {
    '1': ['2', '0'],
    '0': ['1', '2'],
    '2': ['0', '3', '4'],
    '3': [],
    '4': []
}

visited = []
print("DFS Traversal:")
dfs(graph, '1', visited)