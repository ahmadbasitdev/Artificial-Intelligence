"""
Task 1 - Greedy Best-First Search (Romania map, Arad -> Bucharest)

Evaluation function:  f(n) = h(n)
The node that *looks* closest to the goal is always expanded first.
Greedy search ignores the cost already travelled, so it is fast but
NOT guaranteed to find the cheapest path.
"""
import heapq
from romania_data import GRAPH, H


def greedy_best_first(start, goal):
    # OPEN list: priority queue ordered by h(n) only
    open_list = [(H[start], start)]
    parent = {start: None}
    closed = set()
    step = 0

    while open_list:
        h, current = heapq.heappop(open_list)
        if current in closed:
            continue

        step += 1
        print(f"Step {step:>2}: expand {current:<15} h = {h}")

        if current == goal:
            path = []
            node = current
            while node is not None:
                path.append(node)
                node = parent[node]
            return path[::-1]

        closed.add(current)

        for neighbour in GRAPH[current]:
            if neighbour not in closed and neighbour not in parent:
                parent[neighbour] = current
                heapq.heappush(open_list, (H[neighbour], neighbour))

    return None


def path_cost(path):
    return sum(GRAPH[a][b] for a, b in zip(path, path[1:]))


if __name__ == "__main__":
    start, goal = "Arad", "Bucharest"
    print(f"Greedy Best-First Search: {start} -> {goal}\n")
    path = greedy_best_first(start, goal)

    if path:
        print("\nPath found :", " -> ".join(path))
        print("Total cost :", path_cost(path), "km")
    else:
        print("No path found.")
