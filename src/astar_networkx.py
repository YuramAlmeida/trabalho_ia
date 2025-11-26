"""
astar_networkx.py
Usa networkx.astar_path para encontrar o caminho em um grafo construído a partir do grid.
"""
"""Manhattan = |x1 - x2| + |y1 - y2|"""


import networkx as nx
from typing import Tuple, Callable
import math

Coord = Tuple[int, int]

def manhattan(u: Coord, v: Coord) -> float:
    return abs(u[0]-v[0]) + abs(u[1]-v[1])

def euclidean(u: Coord, v: Coord) -> float:
    return math.hypot(u[0]-v[0], u[1]-v[1])

def find_path_networkx(G: nx.Graph, start: Coord, goal: Coord,
                       heuristic: Callable[[Coord, Coord], float] = manhattan):
    """
    Retorna a lista de nós do caminho ou lança exceção se não houver caminho.
    """
    return nx.astar_path(G, start, goal, heuristic=heuristic, weight='weight')


