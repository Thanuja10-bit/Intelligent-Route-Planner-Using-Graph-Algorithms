from src.dijkstra import dijkstra
from src.bfs import bfs
from src.dfs import dfs

graph = {
    'A': [('B', 4), ('C', 2)],
    'B': [('A', 4), ('D', 5)],
    'C': [('A', 2), ('D', 8)],
    'D': [('B', 5), ('C', 8)]
}

print("BFS Traversal:")
bfs(graph, 'A')

print("\n")

print("DFS Traversal:")
dfs(graph, 'A')

print("\n")

distance, path = dijkstra(graph, 'A', 'D')

print("\nShortest Path:", path)
print("Total Distance:", distance)