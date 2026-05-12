graph = {}

n = int(input("Enter number of nodes: "))

for i in range(n):
    node = input("Enter node name: ")
    neighbours = input(f"Enter neighbours of {node} separated by space: ").split()
    graph[node] = neighbours


def dfs(graph, start, end):
    visited = []
    stack = []

    visited.append(start)
    stack.append(start)

    while stack:
        m = stack.pop()   # LIFO for DFS
        print(m)

        if m == end:
            print("NODE IS FOUND IN THE GRAPH")
            return

        for n in graph[m]:
            if n not in visited:
                visited.append(n)
                stack.append(n)

    print("NODE NOT FOUND")


# User Input
start = input("Enter Start Node: ")
end = input("Enter End Node: ")

print("\nDFS Traversal is:")
dfs(graph, start, end)