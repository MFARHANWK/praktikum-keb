"""
Implementasi AIMA Python untuk LKP 3b - Algoritme Pencarian (Uninformed Search)
Membutuhkan pustaka aima-python (search.py)
"""

from search import Problem, GraphProblem, Graph, \
                   breadth_first_graph_search, \
                   depth_first_graph_search, \
                   uniform_cost_search

# ==============================================================================
# DEFINISI GRAF KASUS 1 & KASUS 2
# ==============================================================================

# Kasus 1 - Jalur Distribusi Pupuk di Jawa Tengah
kasus1_dict = {
    'Semarang': {'Kendal': 20, 'Ungaran': 15},
    'Kendal': {'Semarang': 20, 'Batang': 25},
    'Batang': {'Kendal': 25, 'Pekalongan': 30},
    'Ungaran': {'Semarang': 15, 'Ambarawa': 10, 'Salatiga': 20},
    'Ambarawa': {'Ungaran': 10, 'Magelang': 25},
    'Salatiga': {'Ungaran': 20, 'Boyolali': 18},
    'Boyolali': {'Salatiga': 18, 'Solo': 22},
    'Solo': {'Boyolali': 22, 'Sragen': 25, 'DesaA': 30},
    'Magelang': {'Ambarawa': 25, 'DesaA': 40},
    'Sragen': {'Solo': 25, 'DesaA': 15},
    'DesaA': {'Magelang': 40, 'Sragen': 15, 'Solo': 30}
}

# Kasus 2 - Rute Kapal Pengiriman Hasil Laut di Sulawesi
kasus2_dict = {
    'Makassar': {'ParePare': 5, 'Jeneponto': 4},
    'ParePare': {'Makassar': 5, 'Palopo': 7},
    'Palopo': {'ParePare': 7, 'Kolaka': 6},
    'Jeneponto': {'Makassar': 4, 'Bira': 3},
    'Bira': {'Jeneponto': 3, 'Kendari': 8},
    'Kolaka': {'Palopo': 6, 'Kendari': 5},
    'Kendari': {'Kolaka': 5, 'Bira': 8, 'BauBau': 6},
    'BauBau': {'Kendari': 6, 'PasarB': 4},
    'PasarB': {'BauBau': 4}
}

# Membuat objek Graph tak berarah (undirected)
graph_kasus1 = Graph(kasus1_dict, directed=False)
graph_kasus2 = Graph(kasus2_dict, directed=False)


# ==============================================================================
# FUNGSI BANTUAN UNTUK MENJALANKAN DAN MENAMPILKAN HASIL
# ==============================================================================

def print_solution_details(title, node):
    """Mencetak jalur solusi dan total biaya dari node tujuan AIMA."""
    print(f"\n--- {title} ---")
    if node is None:
        print("Solusi tidak ditemukan.")
        return

    path = node.path()
    route = [n.state for n in path]
    print(f"Jalur Solusi : {' -> '.join(route)}")
    print(f"Total Biaya  : {node.path_cost}")


def run_all_searches(problem, case_name):
    """Menjalankan BFS, DFS, dan UCS pada suatu masalah/problem."""
    print("=" * 60)
    print(f"HASIL EKSEKUSI AIMA PYTHON: {case_name}")
    print("=" * 60)

    # 1. Breadth-First Search
    bfs_node = breadth_first_graph_search(problem)
    print_solution_details("Breadth-First Search (BFS)", bfs_node)

    # 2. Depth-First Search
    dfs_node = depth_first_graph_search(problem)
    print_solution_details("Depth-First Search (DFS)", dfs_node)

    # 3. Uniform-Cost Search
    ucs_node = uniform_cost_search(problem)
    print_solution_details("Uniform-Cost Search (UCS)", ucs_node)
    print("\n")


# ==============================================================================
# EKSEKUSI UTAMA
# ==============================================================================

if __name__ == '__main__':
    # Problem Kasus 1: Semarang ke DesaA
    problem_kasus1 = GraphProblem('Semarang', 'DesaA', graph_kasus1)
    run_all_searches(problem_kasus1, "KASUS 1 (Semarang -> DesaA)")

    # Problem Kasus 2: Makassar ke PasarB
    problem_kasus2 = GraphProblem('Makassar', 'PasarB', graph_kasus2)
    run_all_searches(problem_kasus2, "KASUS 2 (Makassar -> PasarB)")