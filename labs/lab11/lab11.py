from typing import Any, Iterator

class Graph_AS:
    def __init__(self, V: set[Any] = None, E: set[tuple] = None):
        self.vertices = set()
        self.edges = dict()

        if V:
            self.vertices = V
        if E:
            for pair in E:
                v1, v2 = pair

                if v1 not in self.edges:
                    self.edges[v1] = [v2]
                else:
                    self.edges[v1].append(v2)

    def __len__(self) -> int:
        """ Returns the number of vertices in the graph """
        return len(self.vertices)

    def __iter__(self) -> Iterator:
        """ Returns an iterator over the vertices in the graph """
        return iter(self.vertices)

    def add_vertex(self, v: Any) -> None:
        """ Adds the vertex v to the graph """
        self.vertices.add(v)

    def remove_vertex(self, v: Any) -> None:
        """ Removes vertex v and any edges connecting to it """
        if v in self.vertices:
            self.vertices.remove(v)
            if v in self.edges:
                self.edges.pop(v)
        else:
            raise KeyError

    def add_edge(self, e: tuple) -> None:
        """ Adds edge from the first vertex to the second in the tuple """
        v1, v2 = e

        if v1 not in self.edges:
            self.edges[v1] = [v2]
        else:
            self.edges[v1].append(v2)

    def remove_edge(self, e: tuple) -> None:
        """ Removes the edge from the first vertex to the second """
        v1, v2 = e

        if v1 in self.edges:
            self.edges[v1].remove(v2)
        else:
            raise KeyError

    def _neighbors(self, v: Any) -> Iterator:
        """ Returns an Iterator over the neighbors of v """
        if v in self.edges:
            return iter(self.edges[v])
        else:
            return iter(list())

class Graph_ES:
    def __init__(self, V: set[Any] = None, E: set[tuple] = None):
        self.vertices = set()
        self.edges = set()

        if V:
            self.vertices = V
        if E:
            self.edges = E

    def __len__(self) -> int:
        """ Returns the number of vertices in the graph """
        return len(self.vertices)

    def __iter__(self) -> Iterator:
        """ Returns an iterator over the vertices in the graph """
        return iter(self.vertices)

    def add_vertex(self, v: Any) -> None:
        """ Adds the vertex v to the graph """
        self.vertices.add(v)

    def remove_vertex(self, v: Any) -> None:
        """ Removes vertex v and any edges connecting to it """
        if v in self.vertices:
            self.vertices.remove(v)
        else:
            raise KeyError

    def add_edge(self, e: tuple) -> None:
        """ Adds edge from the first vertex to the second in the tuple """
        self.edges.add(e)

    def remove_edge(self, e: tuple) -> None:
        """ Removes the edge from the first vertex to the second """
        if e in self.edges:
            self.edges.remove(e)
        else:
            raise KeyError

    def _neighbors(self, v: Any) -> Iterator:
        """ Returns an Iterator over the neighbors of v """
        collection = list()

        for pair in self.edges:
            # tuple unpacking the edge
            v1, v2 = pair

            # Appending the neighbor of vertex v
            # Only checking one direction
            if v1 == v:
                collection.append(v2)
            #elif v2 == v:
            #    collection.append(v1)

        return iter(collection)


