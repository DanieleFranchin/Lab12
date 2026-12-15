from copy import deepcopy

import networkx as nx
from database.dao import DAO

class Model:
    def __init__(self):
        """Definire le strutture dati utili"""
        self._nodes = []
        self._edges = []
        self.G2 = nx.Graph()
        self.G = nx.Graph()


    def build_weighted_graph(self, year: int):
        """
        Costruisce il grafo pesato dei magazzini considerando solo le rotte con campo `anno` <= year passato
        come argomento.
        Il peso del grafo è dato dal prodotto "distanza * fattore_strada"
        """
        self._nodes = DAO.cerca_magazzini()
        self._edges = DAO.cerca_rotte(year)
        self.G.add_nodes_from(self._nodes)
        self.G.add_weighted_edges_from(self._edges)

    def get_edges_weight_min_max(self):
        """
        Restituisce min e max peso degli archi nel grafo
        :return: il peso minimo degli archi nel grafo
        :return: il peso massimo degli archi nel grafo
        """
        min=float("inf")
        max=0
        for edge in self._edges:
            if edge[2]>max:
                max=edge[2]
            if edge[2]<min:
                min=edge[2]
        return min, max

    def count_edges_by_threshold(self, soglia):
        """
        Conta il numero di archi con peso < soglia e > soglia
        :param soglia: soglia da considerare nel conteggio degli archi
        :return minori: archi con peso < soglia
        :return maggiori: archi con peso > soglia

        conto direttamente da self._edges
        """
        minori=0
        maggiori=0
        for edge in self._edges:
            if edge[2]<soglia:
                minori += 1
            if edge[2]>soglia:
                maggiori += 1
        return minori, maggiori

    """Implementare la parte di ricerca del cammino minimo"""
    def cerca_cammino_minimo(self, soglia):

        for edge in self._edges:
            if edge[2]>soglia:
                self.G2.add_edge(edge[0], edge[1], weight=edge[2])
        path = dict(nx.all_pairs_bellman_ford_path(self.G2))
        result=[]
        min = float("inf")

        for key1 in path:
            for key2 in path[key1]:
                if len(path[key1][key2])>=3:
                    peso = 0
                    for i in range(len(path[key1][key2])-1):
                        try:
                            peso += self.G2.edges[path[key1][key2][i], path[key1][key2][i+1]]["weight"]
                        except KeyError:
                            continue
                    if peso < min:
                        result.clear()
                        min = peso
                        result = path[key1][key2]

        return result



