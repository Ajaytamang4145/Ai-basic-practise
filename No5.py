#WAP to implement Depth limited search for a graph
def dls(graph, node, goal, limit, visited):
    print(f"Visiting: {node}, Depth remaining: {limit}")
    
    if node == goal:
        print("Goal node found!")
        return True

    if limit <= 0:
        return False

    visited.append(node)
    
    for neighbor in graph[node]:
        if neighbor not in visited:
            if dls(graph, neighbor, goal, limit - 1, visited):
                return True

    return False

# Example Graph
graph = {
    'A': ['B', 'C'],
    'B': ['D', 'E'],
    'C': ['F'],
    'D': [],
    'E': ['F'],
    'F': []
}

# Input
start_node = 'A'
goal_node = 'F'
depth_limit = 2
visited_nodes = []

# Run DLS
found = dls(graph, start_node, goal_node, depth_limit, visited_nodes)

# Output
if not found:
    print("Goal node not found within the depth limit.")

visited = []
found = dls(graph, 'A', 'F', 2, visited)
if not found:
    print("Goal not found within depth limit.")