graph = {}

# Number of nodes
n = int(input("Enter number of nodes: "))

# Input graph
for i in range(n):
    node = input("Enter node: ")

    neighbours = input(f"Enter neighbours of {node} separated by space: ").split()

    graph[node] = neighbours


def bfs(graph, start, end):

    visited = []
    queue = []

    visited.append(start)
    queue.append(start)

    while queue:

        m = queue.pop(0)

        print(m)

        if m == end:
            print("NODE IS FOUND IN THE GRAPH")
            break

        else:
            for neighbour in graph[m]:

                if neighbour not in visited:

                    visited.append(neighbour)
                    queue.append(neighbour)


# User input for start and end node
start = input("Enter start node: ")
end = input("Enter end node: ")

print("BFS Traversal is:")
bfs(graph, start, end)