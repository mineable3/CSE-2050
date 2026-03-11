import unittest
import time
import random

from hw6 import bubble_sort, insertion_sort, selection_sort

class Test_Hw6(unittest.TestCase):

    def test_bubble_sort(self) -> None:
        rand = [5,2,7,4,5,1,8,9,3,0]
        data = [random.randint(1, 100) for _ in range(10)]
        reverse = [9,8,7,6,5,4,3,2,1,0]
        empty = []
        singular = [1]

        bubble_sort(rand)
        self.assertEqual([0,1,2,3,4,5,5,7,8,9], rand)
        bubble_sort(reverse)
        self.assertEqual([0,1,2,3,4,5,6,7,8,9], reverse)
        bubble_sort(empty)
        self.assertEqual([], empty)
        bubble_sort(singular)
        self.assertEqual([1], singular)

    def test_insertion_sort(self) -> None:
        rand = [5,2,7,4,5,1,8,9,3,0]
        reverse = [9,8,7,6,5,4,3,2,1,0]
        empty = []
        singular = [1]

        insertion_sort(rand)
        self.assertEqual([0,1,2,3,4,5,5,7,8,9], rand)
        insertion_sort(reverse)
        self.assertEqual([0,1,2,3,4,5,6,7,8,9], reverse)
        insertion_sort(empty)
        self.assertEqual([], empty)
        insertion_sort(singular)
        self.assertEqual([1], singular)

    def test_selection_sort(self) -> None:
        rand = [5,2,7,4,5,1,8,9,3,0]
        reverse = [9,8,7,6,5,4,3,2,1,0]
        empty = []
        singular = [1]

        selection_sort(rand)
        self.assertEqual([0,1,2,3,4,5,5,7,8,9], rand)
        selection_sort(reverse)
        self.assertEqual([0,1,2,3,4,5,6,7,8,9], reverse)
        selection_sort(empty)
        self.assertEqual([], empty)
        selection_sort(singular)
        self.assertEqual([1], singular)

    def test_large_random_lists(self) -> None:
        for i in range(20):
            data = [random.randint(-100, 100) for _ in range(100)]
            
            copy1 = data[:]
            copy2 = data[:]
            copy3 = data[:]

            data.sort()
            bubble_sort(copy1)
            insertion_sort(copy2)
            selection_sort(copy3)

            self.assertEqual(data, copy1)
            self.assertEqual(data, copy2)
            self.assertEqual(data, copy3)
        
if __name__ == "__main__":
    unittest.main()

