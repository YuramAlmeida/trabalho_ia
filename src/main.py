"""
main.py
Exemplo completo: carrega um grid de exemplo, cria grafo, encontra caminho com networkx A*
e com implementação manual, plota e salva figura.
"""

import json
from src.graph_builder import build_grid_graph
from src.astar_networkx import find_path_networkx, manhattan
from src.astar_manual import astar_manual
from src.visualize import plot_grid_path
from pathlib import Path

def load_grid_from_json(path):
    with open(path, 'r', encoding='utf8') as f:
        return json.load(f)

def main():
    # dados (pode carregar vários exemplos no diretório data/example_grids)
    grid_path = Path(__file__).resolve().parents[1] / 'data' / 'example_grids' / 'grid1.json'
    grid = load_grid_from_json(grid_path)

    start = (0, 0)
    goal = (8, 8)

    G = build_grid_graph(grid, allow_diagonal=False)

    print("Nós no grafo:", G.number_of_nodes(), "Arestas:", G.number_of_edges())

    # networkx A*
    try:
        path_nx = find_path_networkx(G, start, goal, heuristic=manhattan)
        print("NetworkX A* path length:", len(path_nx))
    except Exception as e:
        print("NetworkX A* falhou:", e)
        path_nx = None

    # implementação manual A*
    try:
        path_manual, cost = astar_manual(G, start, goal, heuristic=manhattan)
        print("Manual A* path length:", len(path_manual), "cost:", cost)
    except Exception as e:
        print("Manual A* falhou:", e)
        path_manual = None

    # visualização (salva em demo_output)
    out = Path(__file__).resolve().parents[1] / 'demo_output'
    out.mkdir(exist_ok=True)
    out_file = out / 'sample_path.png'
    plot_grid_path(grid, path_nx or path_manual, start, goal, save_path=str(out_file))
    print("Figura salva em:", out_file)

if __name__ == "__main__":
    main()
