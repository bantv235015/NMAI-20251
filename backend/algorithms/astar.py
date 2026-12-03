import heapq
import networkx as nx

def astar_search(G, start, goal):
    """Giải thuật A*"""
    queue = [(0, start)]
    came_from = {start: None}
    g_cost = {start: 0}

    while queue:
        _, current = heapq.heappop(queue)
        if current == goal:
            break
        for neighbor in G.neighbors(current):
            weight = G[current][neighbor][0].get("length", 1)
            new_cost = g_cost[current] + weight
            if neighbor not in g_cost or new_cost < g_cost[neighbor]:
                g_cost[neighbor] = new_cost
                f_cost = new_cost + nx.shortest_path_length(G, neighbor, goal, weight="length", method="dijkstra")
                heapq.heappush(queue, (f_cost, neighbor))
                came_from[neighbor] = current

    path = []
    node = goal
    while node is not None:
        path.append(node)
        node = came_from.get(node)
    path.reverse()
    return path
