from sre_parse import SubPattern
from tokenize import Whitespace

from search import GraphProblem, astar_search, best_first_graph_search, UndirectedGraph

jabar_map = UndirectedGraph(
    dict(
        Bekasi=dict(Karawang=10, Bogor=10),
        Karawang=dict(Subang=8, Bekasi=10, Purwakarta=8),
        Subang=dict(Karawang=8, Purwakarta=8, Sumedang=10, Indramayu=10),
        Bogor=dict(Cianjur=8, Bekasi=10, Sukabumi=15),
        Bandung=dict(WestBandung=5, Cianjur=8, Garut=8, Sumedang=10),
        Tasikmalaya=dict(Ciamis=5, Garut=8, Pangandaran=8),
        Ciamis=dict(Pangandaran=5, Tasikmalaya=5, Kuningan=8),
        Majalengka=dict(Sumedang=5, Kuningan=10),
        Sumedang=dict(Majalengka=5, Bandung=10, Subang=10),
        Purwakarta=dict(Karawang=8, Subang=8, Cianjur=8),
        Sukabumi=dict(Bogor=15, Cianjur=15),
        Cianjur=dict(Bogor=8, Purwakarta=8, WestBandung=8, Bandung=8, Sukabumi=15),
        WestBandung=dict(Bandung=5, Cianjur=8),
        Garut=dict(Bandung=8, Tasikmalaya=8),
        Pangandaran=dict(Ciamis=5, Tasikmalaya=8),
        Kuningan=dict(Ciamis=8, Cirebon=8, Majalengka=10),
        Cirebon=dict(Indramayu=8, Kuningan=8),
        Indramayu=dict(Cirebon=8, Subang=10),
    )
)

jabar_map.locations = dict(
    Bekasi=(10, 50),
    Karawang=(20, 50),
    Subang=(20, 40),
    Bogor=(20, 30),
    Bandung=(30, 10),
    Tasikmalaya=(45, 5),
    Ciamis=(50, 20),
    Majalengka=(40, 20),
    Sumedang=(35, 25),
    Purwakarta=(30, 30),
    Sukabumi=(20, 20),
    Cianjur=(23, 20),
    WestBandung=(25, 10),
    Garut=(40, 5),
    Pangandaran=(50, 5),
    Kuningan=(45, 20),
    Cirebon=(45, 30),
    Indramayu=(40, 30),
)

jabar_problem = GraphProblem("Bogor", "Pangandaran", jabar_map)

# Eksekusi Best-First Graph Search
node_best_first = best_first_graph_search(
    jabar_problem, lambda node: jabar_problem.h(node), display=True
)
path_best_first = [node.state for node in node_best_first.path()]
print("Hasil Best-First Search  :", path_best_first)
print("Total Cost Best-First    :", node_best_first.path_cost)
print()

# Eksekusi A-Star Search
node_astar = astar_search(jabar_problem, display=True)
path_astar = [node.state for node in node_astar.path()]

print("Hasil A* Search          :", path_astar)
print("Total Cost A*            :", node_astar.path_cost)