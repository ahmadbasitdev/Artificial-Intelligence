# ==============================================================================
# Task 2: Breadth First Search (BFS) using Queue
# ==============================================================================
# Problem Description:
# Given tree structure:
#                    A
#       /      /     \     \
#      B      F       D     E
#    /   \            |   / | \
#   K     J           G  C  H  I
#  / \                         |
# N   M                        L
#
# Starting Node: A
# Goal Node:     G
# Requirement:
# Implement the graph and apply Breadth First Search using a Queue.
# Stop the search as soon as the goal node is achieved.
# ==============================================================================

from collections import deque

# 1. Graph / Tree Representation using an Adjacency List (Dictionary)
# Keys are parent nodes and values are lists of child nodes ordered from left to right.
tree = {
    'A': ['B', 'F', 'D', 'E'],
    'B': ['K', 'J'],
    'F': [],
    'D': ['G'],
    'E': ['C', 'H', 'I'],
    'K': ['N', 'M'],
    'J': [],
    'G': [],
    'C': [],
    'H': [],
    'I': ['L'],
    'N': [],
    'M': [],
    'L': []
}

def bfs_search(graph, start_node, goal_node):
    """
    Performs Breadth First Search (BFS) using a FIFO (First-In, First-Out) Queue.
    
    Parameters:
        graph (dict): The tree/graph represented as an adjacency list.
        start_node (str): The node to begin the search from.
        goal_node (str): The target node to find.
        
    Returns:
        explored_nodes (list): Sequence of nodes visited/explored during the search.
        path (list): The final path found from start_node to goal_node.
    """
    # queue stores tuples: (current_node, path_taken_to_reach_current_node)
    # deque is Python's double-ended queue:
    # append() adds to rear (enqueue), popleft() removes from front (dequeue)
    queue = deque()
    
    # visited set to prevent duplicate visits in case of cycles or re-visiting
    visited = set()
    
    # List to record the exact order in which nodes are visited/explored
    explored_nodes = []
    
    # Enqueue the starting node along with the initial path [start_node]
    queue.append((start_node, [start_node]))
    visited.add(start_node)
    
    print(f"Starting BFS search from node '{start_node}' for goal node '{goal_node}'...\n")
    step = 1

    while queue:
        # Dequeue the front node (FIFO - First In First Out)
        current_node, path = queue.popleft()
        
        # Record the node as currently explored
        explored_nodes.append(current_node)
        
        print(f"Step {step}: Visiting node '{current_node}' | Current Queue: {[node for node, _ in queue]}")
        step += 1
        
        # Check if goal node is achieved
        if current_node == goal_node:
            print(f"\n>>> GOAL NODE '{goal_node}' ACHIEVED! Stopping search immediately. <<<\n")
            return explored_nodes, path
        
        # Explore all children / neighbors of the current node
        for neighbor in graph.get(current_node, []):
            if neighbor not in visited:
                visited.add(neighbor)
                # Enqueue neighbor with the updated path
                queue.append((neighbor, path + [neighbor]))
                
    print(f"Goal node '{goal_node}' could not be reached.")
    return explored_nodes, []


# ==============================================================================
# Main Execution
# ==============================================================================
if __name__ == "__main__":
    start = 'A'
    goal = 'G'
    
    print("================ TASK 2: BFS USING QUEUE ================\n")
    explored_order, path_to_goal = bfs_search(tree, start, goal)
    
    # Print results
    print("--- Search Summary ---")
    print(f"Start Node:        {start}")
    print(f"Goal Node:         {goal}")
    print(f"Exploration Order: {' -> '.join(explored_order)}")
    print(f"Path to Goal:      {' -> '.join(path_to_goal)}")
