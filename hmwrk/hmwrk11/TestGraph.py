import unittest
import random
from Graph import Graph, AdjacencySetGraph, EdgeSetGraph

class GraphTestFactory:
    def test_agraph_construction(self):
        """ Create an empty graph, then adds vertices and edges """
        #  A---C---D
        #  |   |
        #  B   E

        simple = self.graph()
        simple.add_vertex('A')
        simple.add_vertex('B')
        simple.add_vertex('C')
        simple.add_vertex('D')
        simple.add_vertex('E')

        simple.add_edge(('A', 'B'))
        simple.add_edge(('A', 'C'))
        simple.add_edge(('C', 'D'))
        simple.add_edge(('C', 'E'))

        vertices = set()
        for vert in simple:
            vertices.add(vert)

        self.assertEqual({'A', 'B', 'C', 'D', 'E'}, vertices)

        # B---A---C---E---D
        # |       |
        # |-------|

        cycle = self.graph()
        cycle.add_vertex('A')
        cycle.add_vertex('B')
        cycle.add_vertex('C')
        cycle.add_vertex('D')
        cycle.add_vertex('E')

        cycle.add_edge(('B', 'A'))
        cycle.add_edge(('A', 'C'))
        cycle.add_edge(('C', 'E'))
        cycle.add_edge(('E', 'D'))
        cycle.add_edge(('B', 'C')) # creating the cycle

        vertices = set()
        for vert in cycle:
            vertices.add(vert)

        self.assertEqual({'A', 'B', 'C', 'D', 'E'}, vertices)

    def test_graph_initialization(self):
        """ Creates a graph with vertices and edges through constructor """
        random_graph = self.graph(V = {'A', 'B', 'C', 'D', 'E'}, E = {('A', 'B'), ('A', 'C'), ('B', 'C'), ('C', 'E'), ('E', 'D')})
        vertices = set()
        for vert in random_graph:
            vertices.add(vert)

        self.assertEqual({'A', 'B', 'C', 'D', 'E'}, vertices)


    def test_is_connected_simple(self):
        """ Tests is_connected on a simple graph """
        #  A---C    D
        #  |   |
        #  B   E
        simple = self.graph()
        simple.add_vertex('A')
        simple.add_vertex('B')
        simple.add_vertex('C')
        simple.add_vertex('D')
        simple.add_vertex('E')

        simple.add_edge(('A', 'B'))
        simple.add_edge(('A', 'C'))
        simple.add_edge(('C', 'E'))

        # for each vertex of the graph
        for vertex in simple:
            # checks non neighbor vertices aren't connected
            for other in simple:
                if vertex != 'D' and other != 'D':
                    self.assertTrue(simple.is_connected(vertex, other))
                else:
                    self.assertFalse(simple.is_connected(vertex, other))
        
    def test_is_connected_cycle(self):
        """ Tests is_connected on a graph with a cycle """
        # B---A---C---E     D
        # |       |
        # |-------|
        cycle = self.graph()
        cycle.add_vertex('A')
        cycle.add_vertex('B')
        cycle.add_vertex('C')
        cycle.add_vertex('D')
        cycle.add_vertex('E')

        cycle.add_edge(('B', 'A'))
        cycle.add_edge(('A', 'C'))
        cycle.add_edge(('C', 'E'))
        cycle.add_edge(('B', 'C')) # creating the cycle

        # for each vertex of the graph
        for vertex in cycle:
            for other in cycle:
                if vertex != 'D' and other != 'D':
                    self.assertTrue(cycle.is_connected(vertex, other))
                else:
                    self.assertFalse(cycle.is_connected(vertex, other))

    def test_bfs(self):
        """ Ensures bfs returns correct dict of distances """
        G = self.graph(V = {'A', 'B', 'C', 'D', 'E'}, E = {('A', 'B'), ('B', 'C'), ('A', 'C'), ('C', 'E'), ('E', 'D')})
        dist_from_A_expected = {'A': 0, 'B': 1, 'C': 1, 'D': 3, 'E': 2}
        tree = G.bfs('A')

        dist_from_A_actual = dict()

        for child in tree:
            # Calculate the number of edges to get back to the source vertex
            parent = child
            num_of_edges = 0
            while parent != 'A':
                parent = tree[parent]
                num_of_edges += 1

            dist_from_A_actual[child] = num_of_edges

        self.assertEqual(dist_from_A_actual, dist_from_A_expected)

    def test_count_trees(self):
        # 1 tree      | 2 trees    | 3 trees  | 4 trees  | 5 trees
        # ==========  | ========== | ======== | ======== | =========
        # A--B  D--E  | A--B D--E  | A C E    | A C D E  | A B C D E
        # | /      |  | |/         | | |      | |        | 
        # C--------+  | C          | B D      | B        | 

        tree1 = self.graph(V = {'A', 'B', 'C', 'D', 'E'}, E = {('A', 'B'), ('A', 'C'), ('B', 'C'), ('C', 'E'), ('E', 'D')})
        tree2 = self.graph(V = {'A', 'B', 'C', 'D', 'E'}, E = {('A', 'B'), ('A', 'C'), ('B', 'C'), ('E', 'D')})
        tree3 = self.graph(V = {'A', 'B', 'C', 'D', 'E'}, E = {('A', 'B'), ('C', 'D')})
        tree4 = self.graph(V = {'A', 'B', 'C', 'D', 'E'}, E = {('A', 'B')})
        tree5 = self.graph(V = {'A', 'B', 'C', 'D', 'E'}, E = {})

        trees, count = tree1.count_trees()
        self.assertEqual(count, 1)
        self.assertEqual(len(trees), 1)
        self.assertEqual(len(trees[0]), 5)
        self.assertTrue('A' in trees[0])
        self.assertTrue('B' in trees[0])
        self.assertTrue('C' in trees[0])
        self.assertTrue('D' in trees[0])
        self.assertTrue('E' in trees[0])

        trees, count = tree2.count_trees()
        self.assertEqual(count, 2)
        self.assertEqual(len(trees), 2)

        if len(trees[0]) == 3:
            self.assertTrue('A' in trees[0])
            self.assertTrue('B' in trees[0])
            self.assertTrue('C' in trees[0])
            self.assertTrue('D' in trees[1])
            self.assertTrue('E' in trees[1])
        else:
            self.assertTrue('D' in trees[0])
            self.assertTrue('E' in trees[0])
            self.assertTrue('A' in trees[1])
            self.assertTrue('B' in trees[1])
            self.assertTrue('C' in trees[1])

        trees, count = tree3.count_trees()
        self.assertEqual(count, 3)
        self.assertEqual(len(trees), 3)
        for tree in trees:
            if len(tree) == 1:
                self.assertTrue('E' in tree)
            else:
                if 'A' in tree:
                    self.assertTrue('B' in tree)
                else:
                    self.assertTrue('C' in tree)
                    self.assertTrue('D' in tree)


        trees, count = tree4.count_trees()
        self.assertEqual(count, 4)
        self.assertEqual(len(trees), 4)

        vertices = ['A', 'B', 'C', 'D', 'E']
        for tree in trees:
            if len(tree) == 2:
                self.assertTrue('A' in tree and 'B' in tree)

            i = 0
            while i < len(vertices):
                if vertices[i] in tree:
                    vertices.pop(i)
                    i -= 1
                i += 1

        # Making sure all the verts were removed
        self.assertEqual(len(vertices), 0)

        trees, count = tree5.count_trees()
        self.assertEqual(count, 5)
        self.assertEqual(len(trees), 5)
        vertices = ['A', 'B', 'C', 'D', 'E']
        for tree in trees:
            for vert in vertices:
                if vert in tree:
                    vertices.remove(vert)

        # Making sure all the verts were removed
        self.assertEqual(len(vertices), 0)

    def test_shortest_path(self):
        # B---A---C---E---D
        # |       |
        # |-------|
        graph = self.graph(V = {'A', 'B', 'C', 'D', 'E'}, E = {('A', 'B'), ('B', 'C'), ('A', 'C'), ('C', 'E'), ('E', 'D')})

        path = graph.shortest_path('A', 'B')
        self.assertTrue(graph.is_connected('A', 'B'))
        self.assertEqual(len(path), 2)

        path = graph.shortest_path('B', 'C')
        self.assertTrue(graph.is_connected('B', 'C'))
        self.assertEqual(len(path), 2)

        path = graph.shortest_path('B', 'D')
        for i in range(1, len(path)):
            self.assertTrue(graph.is_connected(path[i-1], path[i]))

        self.assertEqual(len(path), 4)


class TestGenericGraph(unittest.TestCase):
    def test_unimplemented(self):
        """ Tests the Graph class does not initialize """
        with self.assertRaises(NotImplementedError):
            g = Graph()

class TestAdjacency(GraphTestFactory, unittest.TestCase):
    def setUp(self):
        self.graph = AdjacencySetGraph

class TestEdge(GraphTestFactory, unittest.TestCase):
    def setUp(self):
        self.graph = EdgeSetGraph

if __name__ == "__main__":
    unittest.main()
