# ==============================================================================
# Task 1: Undirected Graph Implementation in Python
# ==============================================================================
# Problem Description:
# Nodes/Vertices: 0, 1, 2, 3, 4
# Connections/Edges (Undirected Graph):
#   - Node 0 is connected to 1 and 4
#   - Node 1 is connected to 0, 2, 3, and 4
#   - Node 2 is connected to 1 and 3
#   - Node 3 is connected to 1, 2, and 4
#   - Node 4 is connected to 0, 1, and 3
# ==============================================================================

# Method 1: Adjacency List (Using a Python Dictionary)
# This is the most common and simple way to represent a graph in Python.
# Each key represents a node, and its value is a list of connected neighbor nodes.
graph_adj_list = {
    0: [1, 4],
    1: [0, 2, 3, 4],
    2: [1, 3],
    3: [1, 2, 4],
    4: [0, 1, 3]
}

def display_adjacency_list(graph):
    """
    Function to display the adjacency list representation of the graph.
    Loops through each node and prints all of its connected neighbors.
    """
    print("--- Graph Representation: Adjacency List ---")
    for node, neighbors in graph.items():
        print(f"Node {node} -> Connected to: {neighbors}")
    print()


# Method 2: Adjacency Matrix (Using a 2D List)
# Rows and columns represent nodes (0 to 4).
# A value of 1 means an edge exists between the two nodes, and 0 means no edge.
nodes = [0, 1, 2, 3, 4]
num_nodes = len(nodes)

# Initialize a 5x5 matrix with all zeros
adj_matrix = [[0 for _ in range(num_nodes)] for _ in range(num_nodes)]

def add_edge(matrix, u, v):
    """
    Helper function to add an undirected edge between node u and node v.
    Since it is an undirected graph, an edge connects both u to v and v to u.
    """
    matrix[u][v] = 1
    matrix[v][u] = 1

# Adding all specified undirected edges
edges = [
    (0, 1), (0, 4),
    (1, 2), (1, 3), (1, 4),
    (2, 3),
    (3, 4)
]

for u, v in edges:
    add_edge(adj_matrix, u, v)

def display_adjacency_matrix(matrix):
    """
    Function to display the adjacency matrix in a clean table format.
    """
    print("--- Graph Representation: Adjacency Matrix ---")
    header = "    " + " ".join([f"[{i}]" for i in range(len(matrix))])
    print(header)
    for i, row in enumerate(matrix):
        row_str = "   ".join(str(val) for val in row)
        print(f"[{i}] {row_str}")
    print()


# ==============================================================================
# Main Execution
# ==============================================================================
if __name__ == "__main__":
    print("================ TASK 1: GRAPH IMPLEMENTATION ================\n")
    
    # 1. Display Adjacency List
    display_adjacency_list(graph_adj_list)
    
    # 2. Display Adjacency Matrix
    display_adjacency_matrix(adj_matrix)
    
    # 3. Print list of all edges
    print("--- List of Graph Edges ---")
    all_edges = []
    for node, neighbors in graph_adj_list.items():
        for neighbor in neighbors:
            # Avoid duplicate reverse pairs for undirected graph (e.g. (0,1) and (1,0))
            if node < neighbor:
                all_edges.append((node, neighbor))
    print(f"Total Edges ({len(all_edges)}): {all_edges}")
