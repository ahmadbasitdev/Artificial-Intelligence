"""
Task 2 - A* Search (Romania map, Arad -> Bucharest)

Evaluation function:  f(n) = g(n) + h(n)
    g(n) = actual cost from the start to n
    h(n) = straight-line distance from n to Bucharest (heuristic)

Follows the OPEN / CLOSED list pseudocode given in the lab manual.
"""
from romania_data import GRAPH, H


def a_star(start, goal):
    open_list = {start}          # visited but not expanded
    closed_list = set()          # visited and expanded
    g = {start: 0}
    parent = {start: None}
    step = 0

    while open_list:
        # Take the node with the lowest f(n) = g(n) + h(n)
        current = min(open_list, key=lambda n: g[n] + H[n])
        step += 1
        print(f"Step {step:>2}: expand {current:<15} "
              f"f = {g[current] + H[current]:>3} = g {g[current]:>3} + h {H[current]:>3}")

        if current == goal:
            path = []
            node = current
            while node is not None:
                path.append(node)
                node = parent[node]
            return path[::-1], g[goal]

        open_list.remove(current)

        for successor, weight in GRAPH[current].items():
            new_cost = g[current] + weight

            if successor in open_list:
                if g[successor] <= new_cost:
                    continue
            elif successor in closed_list:
                if g[successor] <= new_cost:
                    continue
                closed_list.remove(successor)   # move back to OPEN
                open_list.add(successor)
            else:
                open_list.add(successor)

            g[successor] = new_cost
            parent[successor] = current

        closed_list.add(current)

    return None, None


if __name__ == "__main__":
    start, goal = "Arad", "Bucharest"
    print(f"A* Search: {start} -> {goal}\n")
    path, cost = a_star(start, goal)

    if path:
        print("\nPath found :", " -> ".join(path))
        print("Total cost :", cost, "km")
    else:
        print("No path found.")
