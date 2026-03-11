from solve_puzzle import solve_puzzle as puzzle
import unittest

class TestSolvePuzzle(unittest.TestCase):
    def testClockwise(self):
        """Tests a board solveable using only CW moves"""
        p1 = [2, 4, 1, 0]
        p2 = [3, 1, 1, 3, 4, 6, 0]
        p3 = [2, 3, 0]

        self.assertTrue(puzzle(p1))
        self.assertTrue(puzzle(p2))
        self.assertTrue(puzzle(p3))

    def testCounterClockwise(self):
        """Tests a board solveable using only CCW moves"""
        p1 = [2, 2, 5, 2, 0]
        p2 = [4, 2, 1, 6, 6, 0]
        p3 = [1, 2, 0]

        self.assertTrue(puzzle(p1))
        self.assertTrue(puzzle(p2))
        self.assertTrue(puzzle(p3))


    def testMixed(self):
        """Tests a board solveable using only a combination of CW and CCW moves"""
        p1 = [3, 4, 2, 2, 0]
        p2 = [2, 3, 5, 1, 0]
    
        self.assertTrue(puzzle(p1))
        self.assertTrue(puzzle(p2))

    def testUnsolveable(self):
        """Tests an unsolveable board"""
        p1 = [2, 0]
        p2 = [3, 4, 1, 2, 0]
        p3 = [2, 1, 1, 5, 3, 2, 0]

        self.assertFalse(puzzle(p1))
        self.assertFalse(puzzle(p2))
        self.assertFalse(puzzle(p3))

if __name__ == "__main__":
    unittest.main()
