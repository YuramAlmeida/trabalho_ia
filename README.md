# IAS A* — Pathfinding em Grid (exemplo)

## Descrição do problema
Modelagem de um problema de busca: encontrar o caminho mais curto entre duas posições em um grid 2D com obstáculos. O grid é modelado como um grafo (cada célula livre é um nó; arestas ligam vizinhos 4-direções). O objetivo é demonstrar a implementação do algoritmo A* (usando `networkx.astar_path` e uma implementação manual didática) e apresentar resultados visualmente.

## Arquivos principais
- `src/graph_builder.py` — constrói grafo a partir do grid.
- `src/astar_networkx.py` — wrapper usando `networkx.astar_path`.
- `src/astar_manual.py` — implementação manual do A*.
- `src/visualize.py` — plota grid e caminho (matplotlib).
- `src/main.py` — exemplo completo (carrega grid, roda ambos A*, salva figura).
- `data/example_grids/grid1.json` — grid de exemplo.
- `requirements.txt` — dependências.

## Como rodar (passo a passo)
1. Abra a pasta no terminal powershell windowns
2. ative o ambiente virtual venv .\.venv\Scripts\Activate.ps1
3. digite :  python -m src.main


## O que acontecerá: 
o software achará o menor caminho pelo mapa com obstáculos e gerará um arquivo de imagem na pasta demo_output com o nome de sample_path

## Exemplo do Grid Utilizado

Arquivo: `data/example_grids/grid1.json`


[
  [0,0,0,0,0,0,1,0,0],
  [0,1,1,1,0,0,1,0,0],
  [0,0,0,1,0,0,0,0,0],
  [1,0,0,1,0,1,1,1,0],
  [0,0,0,0,0,0,0,1,0],
  [0,1,1,1,1,1,0,1,0],
  [0,0,0,0,0,0,0,0,0],
  [0,1,1,1,0,1,1,1,0],
  [0,0,0,0,0,0,0,0,0]
]# Projeto_busca_ia



## video no youtube: https://www.youtube.com/watch?v=_wke3ZurOSY
