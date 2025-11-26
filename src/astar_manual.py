"""
astar_manual.py
Implementação didática do algoritmo A* sobre grafos NetworkX (usa arestas e weight).
Retorna caminho e custo.
"""

import heapq
import networkx as nx
from typing import Dict, Tuple, List, Callable
import math

Coord = Tuple[int,int]

def reconstruct_path(came_from: Dict, current):
    path = [current]
    while current in came_from:
        current = came_from[current]
        path.append(current)
    path.reverse()
    return path

def manhattan(a: Coord, b: Coord) -> float:
    return abs(a[0]-b[0]) + abs(a[1]-b[1])

def astar_manual(G: nx.Graph, start: Coord, goal: Coord,
                 heuristic: Callable[[Coord,Coord], float] = manhattan):
    open_set = []
    heapq.heappush(open_set, (0, start))
    came_from = {}
    g_score = {start: 0}
    f_score = {start: heuristic(start, goal)}

    visited = set()

    while open_set:
        f, current = heapq.heappop(open_set)
        if current == goal:
            path = reconstruct_path(came_from, current)
            return path, g_score[current]

        visited.add(current)

        for neighbor in G.neighbors(current):
            tentative_g = g_score[current] + G[current][neighbor].get('weight', 1.0)
            if neighbor in g_score and tentative_g >= g_score[neighbor]:
                continue
            came_from[neighbor] = current
            g_score[neighbor] = tentative_g
            fscore = tentative_g + heuristic(neighbor, goal)
            f_score[neighbor] = fscore
            if neighbor not in visited:
                heapq.heappush(open_set, (fscore, neighbor))

    raise nx.NetworkXNoPath(f"No path between {start} and {goal}")
