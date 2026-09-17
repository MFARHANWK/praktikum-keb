"""
Implementasi AIMA Python untuk LKP 3a - Algoritme Pencarian (Uninformed Search)
Kasus: Pencarian Rute dari Bogor ke Pangandaran pada Graf Jawa Barat
Membutuhkan pustaka aima-python (search.py)
"""

from search import Problem, GraphProblem, Graph, \
                   breadth_first_graph_search, \
                   depth_first_graph_search, \
                   uniform_cost_search

# ==============================================================================
# DEFINISI GRAF KOTA-KOTA DI JAWA BARAT (LKP 3a)
# ==============================================================================

jabar_graph_dict = {
    'Bekasi': {'Bogor': 10, 'Karawang': 10},
    'Karawang': {'Bekasi': 10, 'Purwakarta': 8, 'Subang': 8},
    'Subang': {'Indramayu': 10, 'Karawang': 8, 'Purwakarta': 8, 'Sumedang': 10},
    'Bogor': {'Bekasi': 10, 'Cianjur': 8, 'Sukabumi': 15},
    'Purwakarta': {'Cianjur': 8, 'Karawang': 8, 'Subang': 8},
    'Sukabumi': {'Bogor': 15, 'Cianjur': 15},
    'Cianjur': {'Bandung': 8, 'Bogor': 8, 'Purwakarta': 8, 'Sukabumi': 15, 'West Bandung': 8},
    'West Bandung': {'Bandung': 5, 'Cianjur': 8},
    'Bandung': {'Cianjur': 8, 'Garut': 8, 'Sumedang': 10, 'West Bandung': 5},
    'Sumedang': {'Bandung': 10, 'Indramayu': 5, 'Majalengka': 5, 'Subang': 10},
    'Indramayu': {'Cirebon': 8, 'Subang': 10, 'Sumedang': 5},
    'Majalengka': {'Kuningan': 10, 'Sumedang': 5},
    'Cirebon': {'Indramayu': 8, 'Kuningan': 8},
    'Kuningan': {'Ciamis': 8, 'Cirebon': 8, 'Majalengka': 10, 'Tasikmalaya': 5},
    'Garut': {'Bandung': 8, 'Tasikmalaya': 8},
    'Tasikmalaya': {'Ciamis': 5, 'Garut': 8, 'Kuningan': 5, 'Pangandaran': 8},
    'Ciamis': {'Kuningan': 8, 'Pangandaran': 5, 'Tasikmalaya': 5},
    'Pangandaran': {'Ciamis': 5, 'Tasikmalaya': 8}
}

# Objek Graf tak berarah (undirected graph)
jabar_graph = Graph(jabar_graph_dict, directed=False)


# ==============================================================================
# FUNGSI UNTUK ENCAPSULATE DAN MENAMPILKAN HASIL EKSEKUSI
# ==============================================================================

def print_result(title, node):
    """Mencetak rute solusi dan total biaya jalur."""
    print(f"--- {title} ---")
    if node is None:
        print("Solusi tidak ditemukan.\n")
        return

    path = node.path()
    route = [n.state for n in path]
    print(f"Jalur Solusi : {' -> '.join(route)}")
    print(f"Total Biaya  : {node.path_cost} km\n")


def run_lkp3a_searches():
    # Inisialisasi Problem AIMA: Start = 'Bogor', Goal = 'Pangandaran'
    problem = GraphProblem('Bogor', 'Pangandaran', jabar_graph)

    print("=" * 65)
    print("HASIL EKSEKUSI AIMA PYTHON - LKP 3a (Bogor -> Pangandaran)")
    print("=" * 65 + "\n")

    # 1. Breadth-First Search (BFS)
    bfs_result = breadth_first_graph_search(problem)
    print_result("1. Breadth-First Search (BFS)", bfs_result)

    # 2. Depth-First Search (DFS)
    dfs_result = depth_first_graph_search(problem)
    print_result("2. Depth-First Search (DFS)", dfs_result)

    # 3. Uniform-Cost Search (UCS)
    ucs_result = uniform_cost_search(problem)
    print_result("3. Uniform-Cost Search (UCS)", ucs_result)


# ==============================================================================
# EKSEKUSI UTAMA
# ==============================================================================

if __name__ == '__main__':
    run_lkp3a_searches()