"""
Task 3 - 8-Puzzle solved with A* Search

State  : tuple of 9 numbers read row by row, 0 = the empty square
Move   : slide a tile next to the blank into the blank (blank moves Up/Down/Left/Right)
g(n)   : number of moves made so far
h(n)   : number of misplaced tiles (blank not counted)  -- Manhattan distance is also provided
f(n)   : g(n) + h(n)
"""
import heapq

INITIAL = (1, 2, 3,
           5, 6, 0,
           7, 8, 4)

GOAL = (1, 2, 3,
        5, 8, 6,
        0, 7, 4)


# ---------- heuristics ----------
def misplaced_tiles(state, goal=GOAL):
    return sum(1 for s, g in zip(state, goal) if s != 0 and s != g)


def manhattan(state, goal=GOAL):
    pos = {tile: divmod(i, 3) for i, tile in enumerate(goal)}
    total = 0
    for i, tile in enumerate(state):
        if tile != 0:
            r, c = divmod(i, 3)
            gr, gc = pos[tile]
            total += abs(r - gr) + abs(c - gc)
    return total


# ---------- helpers ----------
def is_solvable(state, goal=GOAL):
    def inversions(s):
        t = [x for x in s if x != 0]
        return sum(1 for i in range(len(t)) for j in range(i + 1, len(t)) if t[i] > t[j])
    return inversions(state) % 2 == inversions(goal) % 2


def neighbours(state):
    """Yield (move_name, new_state) for every legal move of the blank."""
    b = state.index(0)
    r, c = divmod(b, 3)
    for name, dr, dc in (("Up", -1, 0), ("Down", 1, 0), ("Left", 0, -1), ("Right", 0, 1)):
        nr, nc = r + dr, c + dc
        if 0 <= nr < 3 and 0 <= nc < 3:
            n = nr * 3 + nc
            lst = list(state)
            lst[b], lst[n] = lst[n], lst[b]
            yield name, tuple(lst)


def print_state(state):
    for i in range(0, 9, 3):
        print(" ".join(str(x) if x else "_" for x in state[i:i + 3]))


# ---------- A* ----------
def a_star(start, goal=GOAL, h=misplaced_tiles):
    counter = 0                                   # tie-breaker for the heap
    open_heap = [(h(start), counter, start)]
    g = {start: 0}
    parent = {start: (None, None)}
    closed = set()
    expanded = 0

    while open_heap:
        f, _, current = heapq.heappop(open_heap)
        if current in closed:
            continue

        expanded += 1
        if current == goal:
            moves, states = [], []
            node = current
            while node is not None:
                prev, move = parent[node]
                states.append(node)
                if move:
                    moves.append(move)
                node = prev
            return states[::-1], moves[::-1], expanded

        closed.add(current)

        for move, nxt in neighbours(current):
            new_g = g[current] + 1
            if nxt in closed and g.get(nxt, float("inf")) <= new_g:
                continue
            if new_g < g.get(nxt, float("inf")):
                g[nxt] = new_g
                parent[nxt] = (current, move)
                counter += 1
                heapq.heappush(open_heap, (new_g + h(nxt), counter, nxt))
                closed.discard(nxt)

    return None, None, expanded


if __name__ == "__main__":
    print("Initial state:")
    print_state(INITIAL)
    print("\nGoal state:")
    print_state(GOAL)

    if not is_solvable(INITIAL):
        print("\nThis puzzle cannot be solved.")
        raise SystemExit

    for name, heuristic in (("Misplaced Tiles", misplaced_tiles),
                            ("Manhattan Distance", manhattan)):
        states, moves, expanded = a_star(INITIAL, GOAL, heuristic)
        print(f"\n===== Heuristic: {name} =====")
        print(f"Solution length : {len(moves)} moves")
        print(f"Nodes expanded  : {expanded}")
        print("Moves           :", ", ".join(moves))

        if name == "Misplaced Tiles":
            for i, s in enumerate(states):
                g = i
                print(f"\nStep {i}  (g={g}, h={heuristic(s)}, f={g + heuristic(s)})"
                      + (f"  move: {moves[i-1]}" if i else ""))
                print_state(s)
