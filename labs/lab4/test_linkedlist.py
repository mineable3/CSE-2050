import unittest
from node import Node
from linkedlist import LinkedList

class TestLinkedList(unittest.TestCase):
    
    def test_node(self):
        node1 = Node("data")
        node2 = Node("more data", node1)
        node3 = Node(500.013, node2)

        self.assertEqual(node1.link, None)
        self.assertEqual(node2.link, node1)
        self.assertEqual(node3.link, node2)

        self.assertEqual(node1.item, "data")
        self.assertEqual(node2.item, "more data")
        self.assertEqual(node3.item, 500.013)

        self.assertEqual(repr(node1), f"Node({node1.item})")
        self.assertEqual(repr(node2), f"Node({node2.item})")
        self.assertEqual(repr(node3), f"Node({node3.item})")

    def test_empty_linkedlist(self):
        ll1 = LinkedList()
        
        self.assertEqual(len(ll1), 0)
        self.assertEqual(ll1.get_head(), None)
        self.assertEqual(ll1.get_tail(), None)

    def test_add_last(self):
        ll1 = LinkedList()

        for i in range(5):
            ll1.add_last(i)

            self.assertEqual(len(ll1), i+1)
            self.assertEqual(ll1.get_head(), 0)
            self.assertEqual(ll1.get_tail(), i)

    def test_non_empty_linkedlist(self):
        ll1 = LinkedList(['a', 'b', 'c'])
        ll2 = LinkedList(range(10))

        self.assertEqual(ll1.get_head(), 'a')
        self.assertEqual(ll1.get_tail(), 'c')
        self.assertEqual(ll2.get_head(), 0)
        self.assertEqual(ll2.get_tail(), 9)

    def test_add_first(self):
        ll1 = LinkedList()

        for i in range(5):
            ll1.add_first(i)

            self.assertEqual(len(ll1), i+1)
            self.assertEqual(ll1.get_head(), i)
            self.assertEqual(ll1.get_tail(), 0)

    def test_remove_first(self):
        ll1 = LinkedList(range(10))
        tail = ll1.get_tail()
        
        for i in range(10):
            head = ll1.get_head()
            removed = ll1.remove_first()

            self.assertEqual(head, removed)
            self.assertEqual(len(ll1), 10-(i+1))
            self.assertTrue(ll1.get_tail() == tail or ll1.get_tail() == None)

        self.assertRaises(RuntimeError, ll1.remove_first)

    def test_remove_last(self):
        ll1 = LinkedList(range(10))
        head = ll1.get_head()
        
        for i in range(10):
            tail = ll1.get_tail()
            removed = ll1.remove_last()

            self.assertEqual(len(ll1), 10-(i+1))
            self.assertEqual(tail, removed)
            self.assertNotEqual(ll1.get_tail(), tail)
            self.assertTrue(ll1.get_head() == head or ll1.get_head() == None)

        self.assertRaises(RuntimeError, ll1.remove_last)

if __name__ == "__main__":
    unittest.main()
