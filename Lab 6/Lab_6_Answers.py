# =====================================================================
# TASK 4.1 - Implement the graph (tree with nodes 1..12) in Python
# =====================================================================
print("=" * 60)
print("TASK 4.1: Graph implementation (nodes 1-12) + DFS")
print("=" * 60)

graph_4_1 = {
    1: [2, 7, 8],
    2: [3, 6],
    3: [4, 5],
    4: [],
    5: [],
    6: [],
    7: [],
    8: [9, 12],
    9: [10, 11],
    10: [],
    11: [],
    12: [],
}

print("Adjacency list:")
for node, neighbours in graph_4_1.items():
    print(f"  {node} -> {neighbours}")


def dfs_recursive(graph, node, visited=None):
    """Recursive DFS (matches DFS-recursive pseudocode)."""
    if visited is None:
        visited = []
    visited.append(node)                      # mark as visited
    for w in graph[node]:
        if w not in visited:
            dfs_recursive(graph, w, visited)
    return visited


def dfs_iterative(graph, start):
    """Iterative DFS using a stack (matches DFS-iterative pseudocode)."""
    visited = []
    stack = [start]
    while stack:
        v = stack.pop()
        if v not in visited:
            visited.append(v)
            # push neighbours in reverse so the left-most is popped first
            for w in reversed(graph[v]):
                if w not in visited:
                    stack.append(w)
    return visited


print("\nDFS (recursive) from 1:", dfs_recursive(graph_4_1, 1))
print("DFS (stack)     from 1:", dfs_iterative(graph_4_1, 1))


# =====================================================================
# TASK 5.2.1 - Walkthrough: C++ DFS implementation converted to Python
# =====================================================================
print("\n" + "=" * 60)
print("TASK 5.2.1: DFS walkthrough (C++ code converted to Python)")
print("=" * 60)


class Graph:
    """Directed graph using adjacency list representation."""

    def __init__(self, V):
        self.V = V                                   # No. of vertices
        self.adj = [[] for _ in range(V)]            # adjacency lists

    def addEdge(self, v, w):
        self.adj[v].append(w)                        # Add w to v's list

    def DFSUtil(self, v, visited):
        # Mark the current node as visited and print it
        visited[v] = True
        print(v, end=" ")

        # Recur for all the vertices adjacent to this vertex
        for i in self.adj[v]:
            if not visited[i]:
                self.DFSUtil(i, visited)

    def DFS(self, v):
        # Mark all the vertices as not visited
        visited = [False] * self.V

        # Call the recursive helper function to print DFS traversal
        self.DFSUtil(v, visited)


g = Graph(4)
g.addEdge(0, 1)
g.addEdge(0, 2)
g.addEdge(1, 2)
g.addEdge(2, 0)
g.addEdge(2, 3)
g.addEdge(3, 3)

print("Following is Depth First Traversal (starting from vertex 2)")
g.DFS(2)
print()          # Expected output: 2 0 1 3


# =====================================================================
# TASK 6.1 - Practice Task 1
# Tree: start node = A, goal node = G. Apply DFS using a Stack.
# =====================================================================
print("\n" + "=" * 60)
print("TASK 6.1: DFS using Stack (Start = A, Goal = G)")
print("=" * 60)

tree = {
    'A': ['B', 'F', 'D', 'E'],
    'B': ['K', 'J'],
    'K': ['N', 'M'],
    'N': [],
    'M': [],
    'J': [],
    'F': [],
    'D': ['G'],
    'G': [],
    'E': ['C', 'H', 'I'],
    'C': [],
    'H': [],
    'I': ['L'],
    'L': [],
}

print("Adjacency list:")
for node, children in tree.items():
    print(f"  {node} -> {children}")


def dfs_stack_search(graph, start, goal):
    """
    DFS using an explicit stack.
    Returns (path from start to goal, order in which nodes were visited).
    """
    stack = [(start, [start])]       # each entry: (node, path to that node)
    visited = []

    while stack:
        node, path = stack.pop()     # pop from top of the stack

        if node in visited:
            continue
        visited.append(node)         # mark as visited
        print(f"Visiting: {node:2}   Stack after pop: {[n for n, _ in stack]}")

        if node == goal:
            print(f"\nGoal node '{goal}' found!")
            return path, visited

        # push children in reverse so the left-most child is explored first
        for child in reversed(graph[node]):
            if child not in visited:
                stack.append((child, path + [child]))

    return None, visited


path, visited_order = dfs_stack_search(tree, 'A', 'G')

print("Order of visited nodes :", " -> ".join(visited_order))
print("Path from A to G       :", " -> ".join(path))
