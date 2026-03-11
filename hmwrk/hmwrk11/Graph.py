from typing import Any, Iterator
from queue import Queue

class Graph:

    def __init__(self, V: set[Any]=None, E: set[tuple]=None) -> None:
        """ Raises NotImplementedError """
        raise NotImplementedError

    def is_connected(self, v1: Any, v2: Any) -> bool:
        """  Returns True (False) if there is (is not) a path between v1 and v2. """
        temp = v1
        checked = set()
        to_check = list(v1)

        for node in to_check:
            for neighbor in self.nbrs(node):
                # Base case
                if neighbor == v2:
                    return True

                # Check all the unchecked neighbors of this node
                if neighbor not in checked:
                    to_check.append(neighbor)

            checked.add(node)

        # All nodes have been checked by now
        return False

    def bfs(self, v: Any) -> dict:
        """ Returns tree made from breadth first search on node v """
        tree = {v: None}

        to_search = Queue()
        to_search.put(v)

        checked = set()

        while not to_search.empty():
            # Removes and returns front of the queue
            vertex = to_search.get()

            for neighbor in self.nbrs(vertex):
                if neighbor not in tree:
                    tree[neighbor] = vertex
                if neighbor not in checked:
                    to_search.put(neighbor)

            checked.add(vertex)

        return tree

    def shortest_path(self, v1: Any, v2: Any) -> list:
        """ Returns the shortest path between v1 and v2. """
        tree = self.bfs(v1)
        path = list()

        # Calculate the number of edges to get back to the source vertex
        parent = v2
        while parent != v1:
            path.append(parent)
            parent = tree[parent]

        path.append(v1)
        path.reverse()

        return path

    def count_trees(self) -> (list[dict], int):
        """ 
        We will use "trees" to describe isolated structures within an overall graph, or "forest".

        Returns:
            A list of trees and the number of trees as a tuple
        """
        count = 0
        trees = list()

        for vertex in self:
            checked = False

            for tree in trees:
                if vertex in tree:
                    checked = True

            if not checked:
                tree = self.bfs(vertex)
                trees.append(tree)
                count += 1

        return (trees, count)


class AdjacencySetGraph(Graph):
    def __init__(self, V: set[Any]=None, E: set[tuple]=None) -> None:
        self._V = set()
        self._E = dict()

        # Using the methods to make sure everything is set up correctly
        if V is not None:
            for vertex in V:
                self.add_vertex(vertex)

        if E is not None:
            for edge in E:
                self.add_edge(edge)

    def __iter__(self) -> Iterator:
        """ Returns an iterator over all vertices in the graph. """
        for vertex in self._V:
            yield vertex

    def add_vertex(self, v: Any) -> None:
        """ Adds a vertex to the graph. """
        self._V.add(v)
        self._E[v] = set()

    def add_edge(self, e: tuple) -> None:
        """ Adds an edge to the graph. """
        v1, v2 = e

        self._E[v1].add(v2)
        self._E[v2].add(v1)

    def nbrs(self, v: Any) -> Iterator:
        """ Returns an iterator over all neighbors of v. """
        for neighbor in self._E[v]:
            yield neighbor

class EdgeSetGraph(Graph):
    def __init__(self, V: set[Any]=None, E: set[tuple]=None) -> None:
        if V is not None:
            self._V = V
        else: 
            self._V = set()

        if E is not None:
            self._E = E
        else: 
            self._E = set()

    def __iter__(self) -> Iterator:
        """ Returns an iterator over all vertices in the graph. """
        for vertex in self._V:
            yield vertex

    def add_vertex(self, v: Any) -> None:
        """ Adds a vertex to the graph. """
        self._V.add(v)

    def add_edge(self, e: tuple) -> None:
        """ Adds an edge to the graph. """
        self._E.add(e)

    def nbrs(self, v: Any) -> Iterator:
        """ Returns an iterator over all neighbors of v. """
        for edge in self._E:
            v1, v2 = edge

            if v1 == v:
                yield v2
            elif v2 == v:
                yield v1

