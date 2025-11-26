"""
graph_builder.py
Constrói um grafo NetworkX a partir de um grid 2D com obstáculos.
Nós são coordenadas (row, col). Arestas ligam 4-vizinhos (up/down/left/right).
"""

from typing import List, Tuple
import networkx as nx

Grid = List[List[int]]  # 0 = livre, 1 = obstáculo
Coord = Tuple[int, int]

def build_grid_graph(grid: Grid, allow_diagonal: bool = False) -> nx.Graph:
    """
    Constrói um grafo a partir de grid.
    - grid[r][c] == 0 -> célula livre
    - grid[r][c] == 1 -> obstáculo (não vira nó)
    """
    rows = len(grid)
    cols = len(grid[0]) if rows > 0 else 0
    G = nx.Graph()

    # vizinhança básica 4-direções
    deltas = [(-1,0),(1,0),(0,-1),(0,1)]
    if allow_diagonal:
        deltas += [(-1,-1),(-1,1),(1,-1),(1,1)]

    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == 1:
                continue  # obstáculo
            G.add_node((r,c))
            for dr,dc in deltas:
                nr, nc = r+dr, c+dc
                if 0 <= nr < rows and 0 <= nc < cols:
                    if grid[nr][nc] == 0:
                        # peso 1 para arestas (pode ser ajustado)
                        G.add_edge((r,c), (nr,nc), weight=1.0)
    return G
