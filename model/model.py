import copy

import networkx as nx

from database.DAO import DAO


class Model:
    def __init__(self):
        self._graph= nx.DiGraph()
        self._idMap= {}
        self.bestSoluzione = []
        self.bestScore = 0

    def getDateRange(self):
        return DAO.getDateRange()

    def getCategories(self):
        return DAO.getCategories()

    def buildGraph(self, datai, dataf, categoria):
        self._graph.clear()
        self._nodi = DAO.getAllNodes(categoria.category_id)
        for nodi in self._nodi:
            self._idMap[nodi.product_id]=nodi
        self._graph.add_nodes_from(self._nodi)
        archi = DAO.getAllArchi(datai, dataf, categoria.category_id)
        for a in archi:
            u = self._idMap[a[0]]
            v = self._idMap[a[1]]
            peso = a[2]
            self._graph.add_edge(u, v, weight=peso)

    def getDetails(self):
        return len(self._graph.nodes), len(self._graph.edges)

    def getTopProdotti(self):
        tupleProdotti = []
        for nodi in self._graph.nodes:
            vend = 0
            for n in self._graph.in_edges(nodi, data=True):
                vend += n[2]['weight']
            for n in self._graph.out_edges(nodi, data=True):
                vend -= n[2]['weight']
            tupleProdotti.append((nodi, vend))
        tupleProdotti.sort(key=lambda x: x[1], reverse=True)
        return tupleProdotti[:5]

    def getNodi(self):
        return self._graph.nodes()

    def getPercorso(self, source, dest, lun):
        self.bestSoluzione = []
        self.bestScore = 0
        parziale = [source]
        self._ricorsione(parziale, dest, lun)
        return self.bestSoluzione, self.bestScore

    def _ricorsione(self, parziale, dest, lun):
        #condizione di ottimalità e terminazione
        if len(parziale) == lun:
            if self.score(parziale) > self.bestScore and  parziale[-1] == dest:
                self.bestSoluzione = copy.deepcopy(parziale)
                self.bestScore=self.score(parziale)
            return
        #condizione di terminazione
        if (len(parziale) == lun and parziale[-1] != dest) or (dest in parziale and len(parziale) < lun):
            return
        #condizione ricorsiva
        for nodi in self._graph.successors(parziale[-1]):
            if nodi not in parziale:
                parziale.append(nodi)
                self._ricorsione(parziale, dest, lun)
                parziale.pop()

    def score(self, parziale):
        tot = 0
        for n in range(0, len(parziale)-1):
            tot += self._graph[parziale[n]][parziale[n+1]]['weight']
        return tot