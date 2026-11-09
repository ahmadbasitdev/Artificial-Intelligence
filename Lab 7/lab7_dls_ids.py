"""Lab 7 - Task 1: Depth Limited Search (DLS) and Iterative Deepening Search (IDS)
Tree: start = A, goal = G. Children are expanded left to right."""

tree = {
    'A': ['B', 'F', 'D', 'E'],
    'B': ['K', 'J'],
    'K': ['N', 'M'],
    'D': ['G'],
    'E': ['C', 'H', 'I'],
    'I': ['L'],
}

def dls(node, target, limit, path, visited):
    visited.append(node)
    path.append(node)
    if node == target:
        return True
    if limit > 0:
        for child in tree.get(node, []):
            if dls(child, target, limit - 1, path, visited):
                return True
    path.pop()
    return False

def run_dls(start, target, limit):
    path, visited = [], []
    found = dls(start, target, limit, path, visited)
    return found, path, visited

def ids(start, target, max_depth):
    total = 0
    for limit in range(max_depth + 1):
        found, path, visited = run_dls(start, target, limit)
        total += len(visited)
        print(f"  limit={limit}: visited {' '.join(visited)} -> {'FOUND' if found else 'not found'}")
        if found:
            return path, limit, total
    return None, None, total

if __name__ == "__main__":
    S, G = 'A', 'G'
    print("a) Depth Limited Search")
    for lim in (1, 2, 3):
        f, p, v = run_dls(S, G, lim)
        print(f"  limit={lim}: visited {' '.join(v)} -> "
              f"{'FOUND, path ' + ' -> '.join(p) if f else 'not found'}")
    print("\nb) Iterative Deepening Search")
    p, lim, total = ids(S, G, 5)
    print(f"  Path: {' -> '.join(p)} (depth {lim}), total node visits: {total}")
