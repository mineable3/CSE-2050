import unittest
from hw3 import generate_lists, find_common, find_common_efficient

class Test(unittest.TestCase):
    def test_generate_list(self):
        size = 8
        list1, list2 = generate_lists(size)
        
        self.assertEqual(size, len(list1))
        self.assertEqual(size, len(list2))

        with self.assertRaises(TypeError):
            generate_lists("hi")
        with self.assertRaises(TypeError):
            generate_lists()
        with self.assertRaises(TypeError):
            generate_lists(3.4)

    def test_find_common(self):
        list1 = [1,2,3,4,5]
        list2 = [6,7,3,8,5,9,22,-4]
        copy = [1,2,3,4,5]
        empty_list = []
        no_common = [999,998,997,996,995]

        self.assertEqual(find_common(list1, list2), 2)
        self.assertEqual(find_common(list1, empty_list), 0)
        self.assertEqual(find_common(list2, empty_list), 0)
        self.assertEqual(find_common(list1, no_common), 0)
        self.assertEqual(find_common(list2, no_common), 0)
        self.assertEqual(find_common(list1, copy), len(list1))

    def test_find_common_efficient(self):
        list1 = [1,2,3,4,5]
        list2 = [6,7,3,8,5,9,22,-4]
        copy = [1,2,3,4,5]
        empty_list = []
        no_common = [999,998,997,996,995]

        self.assertEqual(find_common_efficient(list1, list2), 2)
        self.assertEqual(find_common_efficient(list1, empty_list), 0)
        self.assertEqual(find_common_efficient(list2, empty_list), 0)
        self.assertEqual(find_common_efficient(list1, no_common), 0)
        self.assertEqual(find_common_efficient(list2, no_common), 0)
        self.assertEqual(find_common_efficient(list1, copy), len(list1))

if __name__ == "__main__":
    unittest.main()
