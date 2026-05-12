def find(parent, i):
    if parent[i] == i:
        return i
    return find(parent, parent[i])


def union(parent, x, y):
    parent[find(parent, x)] = find(parent, y)


def kruskal(v, edges):

    edges.sort(key=lambda x: x[2])

    parent = [i for i in range(v)]

    cost = 0

    print("Edges in MST:")

    for u, v, w in edges:

        if find(parent, u) != find(parent, v):
            union(parent, u, v)
            print(u, "-", v, "=", w)
            cost += w

    print("Total cost =", cost)


edges = [
    (0, 1, 2),
    (0, 3, 6),
    (1, 2, 3),
    (1, 3, 8),
    (1, 4, 5),
    (2, 4, 7),
    (3, 4, 9)
]

kruskal(5, edges)