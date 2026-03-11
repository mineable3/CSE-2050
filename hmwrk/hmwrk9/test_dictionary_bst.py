import unittest
import random
import time
import math

from dictionary_bst import DictionaryBST

class Test_Dictionary_BST(unittest.TestCase):
    def setUp(self):
        self.dictionary = DictionaryBST()

        cars = {
            "toyota prius": "A small, fuel efficient car.",
            "ford": "A big pickup truck.",
            "volkswagon": "A medium sized, reliable, station wagon.",
            "hummer": "A humvee like, commercial, car.",
        }
    
        self.bst_cars = DictionaryBST(cars)

        self.dictionary.insert("banana", "A yellow tropical fruit.")
        self.dictionary.insert("apple", "A fruit that grows on trees.")
        self.dictionary.insert("cherry", "A small, round, red fruit.") 
        self.dictionary.insert("grape", "A small, round, purple fruit.")
        self.dictionary.insert("coconut", "A hairy, round, hard, tropical nut.")

    def test_search(self):
        """ Tests that all words retrieve their associated meanings """
        self.assertEqual(self.dictionary.search("apple"), "A fruit that grows on trees.")
        self.assertEqual(self.dictionary.search("banana"), "A yellow tropical fruit.")
        self.assertEqual(self.dictionary.search("cherry"), "A small, round, red fruit.") 
        self.assertEqual(self.dictionary.search("coconut"), "A hairy, round, hard, tropical nut.")
        self.assertEqual(self.dictionary.search("grape"), "A small, round, purple fruit.")
        self.assertEqual(self.dictionary.search("mango"), None)

        self.assertEqual(self.bst_cars.search("toyota prius"), "A small, fuel efficient car.")
        self.assertEqual(self.bst_cars.search("ford"), "A big pickup truck.")
        self.assertEqual(self.bst_cars.search("volkswagon"), "A medium sized, reliable, station wagon.")
        self.assertEqual(self.bst_cars.search("hummer"), "A humvee like, commercial, car.")

    def test_updating_meaning(self):
        """ Tests that meanings can be updated """
        self.dictionary.insert("apple", "A vegetable")
        self.dictionary.insert("cherry", "A small apple, with a pit")

        self.assertEqual(self.dictionary.search("apple"), "A vegetable")
        self.assertEqual(self.dictionary.search("cherry"), "A small apple, with a pit")

    def test_alphabetical_order(self):
        """ Tests that words are all returned in alphabetical order """
        prev = None
        for item in self.dictionary.print_alphabetical():
            if prev is not None:
                self.assertGreater(item[0], prev[0])
            prev = item

        prev = None
        for item in self.bst_cars.print_alphabetical():
            if prev is not None:
                self.assertGreater(item[0], prev[0])
            prev = item

    def test_balanced_insert(self):
        """ Tests the tree self balances by checking insertion time on large dataset """
        big_dictionary = DictionaryBST()

        n_test = 30
        n_iterations = 1_000

        start = time.perf_counter()
        
        # Getting an approximate time of a hundred insertions
        for _ in range(n_test):
            word = ""
            for _ in range(10):
                # Adds a random character from the lowercase ASCII range
                word += chr(random.randint(97, 122))

            meaning = ""
            for _ in range(20):
                # Adds a random character from the lowercase ASCII range
                meaning += chr(random.randint(97, 122))

            big_dictionary.insert(word, meaning)

        insert_time = time.perf_counter() - start

        start = time.perf_counter()

        for _ in range(n_iterations):
            word = ""
            for _ in range(10):
                # Adds a random character from the lowercase ASCII range
                word += chr(random.randint(97, 122))

            meaning = ""
            for _ in range(20):
                # Adds a random character from the lowercase ASCII range
                meaning += chr(random.randint(97, 122))

            big_dictionary.insert(word, meaning)

        # Testing the time grows at O(log(n)) time
        self.assertLess(time.perf_counter() - start, 3.0 * (insert_time * (n_iterations / n_test)) * math.log(n_iterations))

    def test_balanced_search(self):
        """ Tests the tree self balances by checking search time on large dataset """
        big_dictionary = DictionaryBST()

        n_test = 30
        n_iterations = 100_000
        start = time.perf_counter()
        
        # Getting an approximate time of a hundred insertions
        for _ in range(n_test):
            word = ""
            for _ in range(10):
                # Adds a random character from the lowercase ASCII range
                word += chr(random.randint(97, 122))

            meaning = ""
            for _ in range(20):
                # Adds a random character from the lowercase ASCII range
                meaning += chr(random.randint(97, 122))

            big_dictionary.search(word)

        search_time = time.perf_counter() - start

        start = time.perf_counter()

        for _ in range(n_iterations):
            word = ""
            for _ in range(10):
                # Adds a random character from the lowercase ASCII range
                word += chr(random.randint(97, 122))

            meaning = ""
            for _ in range(20):
                # Adds a random character from the lowercase ASCII range
                meaning += chr(random.randint(97, 122))

            big_dictionary.search(word)

        # Testing the time grows at O(log(n)) time
        self.assertLess(time.perf_counter() - start, 3.0 * (search_time * (n_iterations / n_test)) * math.log(n_iterations))

if __name__ == "__main__":
    unittest.main()
