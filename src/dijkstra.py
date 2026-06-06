import heapq

def dijkstra(graph, start, end):

    pq = [(0, start)]
    distances = {node: float('inf') for node in graph}
    distances[start] = 0

    previous = {}

    while pq:

        current_distance, current_node = heapq.heappop(pq)

        if current_node == end:
            break

        for neighbor, weight in graph[current_node]:

            distance = current_distance + weight

            if distance < distances[neighbor]:

                distances[neighbor] = distance
                previous[neighbor] = current_node

                heapq.heappush(
                    pq,
                    (distance, neighbor)
                )

    path = []

    current = end

    while current in previous:
        path.insert(0, current)
        current = previous[current]

    path.insert(0, start)

    return distances[end], path