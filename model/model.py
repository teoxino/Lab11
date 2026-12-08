from collections import deque
import networkx as nx
from database.dao import DAO


class Model:
    def __init__(self):
        self.G = nx.Graph()
        self._id_map = {}

    def build_graph(self, year: int):
        self.G.clear()
        self._id_map.clear()

        # * carico tutte le stazioni nella mappa
        stazioni = DAO.get_all_stazioni()
        for s in stazioni:
            self._id_map[s.id] = s

        # * aggiungo solo gli archi delle tratte fino all'anno (i nodi vengono aggiunti in automatico)
        tratte = DAO.get_tratte_by_anno(year)
        for id1, id2 in tratte:
            if id1 in self._id_map and id2 in self._id_map:
                self.G.add_edge(self._id_map[id1], self._id_map[id2])

    def get_nodes(self):
        return list(self.G.nodes())

    def get_num_neighbors(self, node):
        return self.G.degree(node)

    def get_num_connected_components(self):
        return nx.number_connected_components(self.G)

    def get_reachable(self, start):
        a = self.get_reachable_bfs_tree(start)
        b = self.get_reachable_iterative(start)
        print(f"Confronto algoritmi -> bfs: {len(a)} stazioni, iterativo: {len(b)} stazioni")
        return a

    def get_reachable_bfs_tree(self, start):
        # * metodo networkx
        tree = nx.bfs_tree(self.G, start)
        nodi = list(tree.nodes())
        nodi.remove(start)
        return nodi

    def get_reachable_iterative(self, start):
        visitati = []
        da_visitare = deque([start])

        while da_visitare:
            nodo_corrente = da_visitare.popleft()
            if nodo_corrente not in visitati:
                visitati.append(nodo_corrente)
                for vicino in self.G.neighbors(nodo_corrente):
                    if vicino not in visitati:
                        da_visitare.append(vicino)

        visitati.remove(start)
        return visitati