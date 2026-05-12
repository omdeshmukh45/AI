import heapq

def prim(graph, start):
    visited = set()
    min_heap = [(0, start, -1)]   # (weight, current_node, parent)

    mst = []
    total_cost = 0

    while min_heap:
        weight, node, parent = heapq.heappop(min_heap)

        if node in visited:
            continue

        visited.add(node)
        total_cost += weight

        if parent != -1:
            mst.append((parent, node, weight))

        for neighbor, edge_weight in graph[node]:
            if neighbor not in visited:
                heapq.heappush(min_heap, (edge_weight, neighbor, node))

    return mst, total_cost


graph = {
    0: [(1, 2), (3, 6)],
    1: [(0, 2), (2, 3), (3, 8), (4, 5)],
    2: [(1, 3), (4, 7)],
    3: [(0, 6), (1, 8), (4, 9)],
    4: [(1, 5), (2, 7), (3, 9)]
}

mst, cost = prim(graph, 0)

print("Edges in MST:")
for u, v, w in mst:
    print(u, "-", v, "=", w)

print("Total cost =", cost)