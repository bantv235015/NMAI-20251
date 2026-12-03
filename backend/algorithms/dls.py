def dls_search(G, start, goal, limit):
    """Tìm kiếm chiều sâu có giới hạn (DLS)."""
    def recursive_dls(node, goal, depth):
        if node == goal:
            return [node]
        if depth == 0:
            return None
        for neighbor in G.neighbors(node):
            result = recursive_dls(neighbor, goal, depth - 1)
            if result:
                return [node] + result
        return None
    return recursive_dls(start, goal, limit)
