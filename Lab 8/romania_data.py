"""Shared data for Task 1 and Task 2: the Romania / Bucharest map (Figure 3)."""

# Road distances between neighbouring cities (km)
GRAPH = {
    "Arad":           {"Zerind": 75, "Sibiu": 140, "Timisoara": 118},
    "Zerind":         {"Arad": 75, "Oradea": 71},
    "Oradea":         {"Zerind": 71, "Sibiu": 151},
    "Timisoara":      {"Arad": 118, "Lugoj": 111},
    "Lugoj":          {"Timisoara": 111, "Mehadia": 70},
    "Mehadia":        {"Lugoj": 70, "Dobreta": 75},
    "Dobreta":        {"Mehadia": 75, "Craiova": 120},
    "Craiova":        {"Dobreta": 120, "Rimnicu Vilcea": 146, "Pitesti": 138},
    "Sibiu":          {"Arad": 140, "Oradea": 151, "Fagaras": 99, "Rimnicu Vilcea": 80},
    "Rimnicu Vilcea": {"Sibiu": 80, "Craiova": 146, "Pitesti": 97},
    "Fagaras":        {"Sibiu": 99, "Bucharest": 211},
    "Pitesti":        {"Rimnicu Vilcea": 97, "Craiova": 138, "Bucharest": 101},
    "Bucharest":      {"Fagaras": 211, "Pitesti": 101, "Giurgiu": 90, "Urziceni": 85},
    "Giurgiu":        {"Bucharest": 90},
    "Urziceni":       {"Bucharest": 85, "Hirsova": 98, "Vaslui": 142},
    "Hirsova":        {"Urziceni": 98, "Eforie": 86},
    "Eforie":         {"Hirsova": 86},
    "Vaslui":         {"Urziceni": 142, "Iasi": 92},
    "Iasi":           {"Vaslui": 92, "Neamt": 87},
    "Neamt":          {"Iasi": 87},
}

# Heuristic h(n): straight-line distance to Bucharest (km)
H = {
    "Arad": 366, "Bucharest": 0, "Craiova": 160, "Dobreta": 242, "Eforie": 161,
    "Fagaras": 176, "Giurgiu": 77, "Hirsova": 151, "Iasi": 226, "Lugoj": 244,
    "Mehadia": 241, "Neamt": 234, "Oradea": 380, "Pitesti": 100,
    "Rimnicu Vilcea": 193, "Sibiu": 253, "Timisoara": 329, "Urziceni": 80,
    "Vaslui": 199, "Zerind": 374,
}
