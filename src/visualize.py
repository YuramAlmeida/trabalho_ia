"""
visualize.py
Plota o grid, obstáculos e caminho encontrado usando matplotlib.
"""

import matplotlib.pyplot as plt
import numpy as np
from typing import List, Tuple

Coord = Tuple[int,int]
Grid = List[List[int]]

def plot_grid_path(grid: Grid, path: List[Coord], start: Coord, goal: Coord,
                   save_path: str = None, title: str = "IAS A* path"):
    grid_arr = np.array(grid)
    rows, cols = grid_arr.shape

    fig, ax = plt.subplots(figsize=(cols/2, rows/2))
    # mostra grid: obstáculos em preto, livres em branco
    ax.imshow(grid_arr, cmap='gray_r')  # 1 -> preto (obstáculo), 0 -> branco

    # desenha caminho (se houver)
    if path is not None and len(path) > 0:
        ys = [p[0] for p in path]
        xs = [p[1] for p in path]
        ax.plot(xs, ys, linewidth=2, marker='o', markersize=6, label='path')

    # marca start/goal
    ax.scatter([start[1]], [start[0]], marker='s', color='green', s=90, label='start')
    ax.scatter([goal[1]], [goal[0]], marker='X', color='red', s=90, label='goal')

    ax.set_title(title)
    ax.set_xlim(-0.5, cols-0.5)
    ax.set_ylim(rows-0.5, -0.5)
    ax.set_xticks(range(cols))
    ax.set_yticks(range(rows))
    ax.grid(True, which='both', color='lightgray', linestyle='-', linewidth=0.5)
    ax.legend(loc='upper right')

    plt.tight_layout()
    if save_path:
        plt.savefig(save_path, dpi=150)
    plt.show()
