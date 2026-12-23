from collections import deque

# Graph using adjacency list
graph = {
    "Python Basics": ["Advanced Python"],
    "Advanced Python": ["Machine Learning"],
    "Machine Learning": [],
    "SQL Basics": ["Data Analytics"],
    "Data Analytics": []
}

# Graph using adjacency matrix
nodes = [
    "Python Basics",
    "Advanced Python",
    "Machine Learning",
    "SQL Basics",
    "Data Analytics"
]

matrix = []

for i in range(len(nodes)):
    row = []

    for j in range(len(nodes)):
        if nodes[j] in graph[nodes[i]]:
            row.append(1)
        else:
            row.append(0)

    matrix.append(row)

print("Adjacency Matrix:")

for row in matrix:
    print(row)


# BFS Traversal
def bfs(graph, start):

    visited = set()
    queue = deque()

    queue.append(start)
    visited.add(start)

    while queue:

        current = queue.popleft()
        print(current, end=" ")

        for neighbour in graph[current]:

            if neighbour not in visited:
                visited.add(neighbour)
                queue.append(neighbour)


# DFS Traversal
def dfs(graph, start, visited=None):

    if visited is None:
        visited = set()

    visited.add(start)
    print(start, end=" ")

    for neighbour in graph[start]:

        if neighbour not in visited:
            dfs(graph, neighbour, visited)


# Find path using BFS
def find_path(graph, start, destination):

    queue = deque()
    queue.append([start])

    visited = set()
    visited.add(start)

    while queue:

        path = queue.popleft()
        current = path[-1]

        if current == destination:
            return path

        for neighbour in graph[current]:

            if neighbour not in visited:

                visited.add(neighbour)
                new_path = path + [neighbour]
                queue.append(new_path)

    return None


print("\nBFS Traversal:")
bfs(graph, "Python Basics")

print("\nDFS Traversal:")
dfs(graph, "Python Basics")

print("\nBFS Path:")
print(find_path(graph, "Python Basics", "Machine Learning"))