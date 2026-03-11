# Import what you need
# Include unittests here. Focus on readability, including comments and docstrings.
import unittest
import time
import random
from RecordsMap import LocalRecord
from RecordsMap import RecordsMap

class TestLocalRecord(unittest.TestCase):
    def test_init(self):
        """ Initializes a list of 100 local records at random locations """
        self.testing_records = list()

        for i in range(100):
            self.testing_records.append(LocalRecord((random.randint(-90, 90), random.randint(-180, 180))))


    def test_hash(self):
        """ Tests that the object is hashed to the hash of its position """
        self.testing_records = list()
        positions = list()
        
        for i in range(100):
            pos = (random.randint(-90, 90), random.randint(-180, 180))
            positions.append(pos)
            self.testing_records.append(LocalRecord(pos))

        for i in range(len(positions)):
            self.assertEqual(hash(self.testing_records[i]), hash(positions[i]))

    def test_eq(self):
        """ Tests that positions are rounded to the correct grid tile """
        p1 = LocalRecord((29.0, 10.0))        # Should be equal
        p2 = LocalRecord((29.002, 10.003))    # Should be equal
        p3 = LocalRecord((29.4999, 10.5))     # Should be equal
        p4 = LocalRecord((29.0, 9.5))         # Should be equal
        p5 = LocalRecord((29.5, 10.0))        # Should not be equal - (30, 10)
        p6 = LocalRecord((29.0, 10.51))       # Should not be equal - (29, 11)
        p7 = LocalRecord((-29, 10))           # Should not be equal - (-29, 10)
        p8 = LocalRecord((29, -10))           # Should not be equal - (29, -10)

        self.assertEqual(p1, p2)
        self.assertEqual(p1, p3)
        self.assertEqual(p1, p4)
        self.assertNotEqual(p1, p5)
        self.assertNotEqual(p1, p6)
        self.assertNotEqual(p1, p7)
        self.assertNotEqual(p1, p8)

    def test_add_report(self):
        """ Tests that information gets updated in the report """
        # A list of all the temperatures that have occurred
        compiled_weather = list()
        record = LocalRecord((-10, -30))

        for i in range(100):
            # A somewhat realistic range of temperature in Fahrenheit
            daily_weather = random.randint(-20, 110)

            # Updates both
            record.add_report(daily_weather)
            compiled_weather.append(daily_weather)

            self.assertEqual(record.max, max(compiled_weather))
            self.assertEqual(record.min, min(compiled_weather))

class TestRecordsMap(unittest.TestCase):
    def test_add_one_report(self):
        """ Tests adding just one report to the record map """
        map = RecordsMap()
        pos = (57,-23)

        # RecordMap should be empty
        self.assertEqual(len(map), 0)
        with self.assertRaises(KeyError):
            map[pos]

        map.add_report(pos, 80)

        # Checking for that one report
        self.assertEqual(len(map), 1)
        self.assertTrue(pos in map)
        self.assertEqual(map[pos], (80, 80))
        with self.assertRaises(KeyError):
            map[(56.5, -23)]


    def test_add_many_reports(self):
        """ Tests adding many random reports """
        map = RecordsMap()
        dict_map = dict()
        n_locations = 1000
        n_weather_reports = 100

        # RecordMap should be empty
        self.assertEqual(len(map), 0)
        with self.assertRaises(KeyError):
            map[0,0]

        # Creating a list of 1000 random positions
        random_positions = [(random.randint(-90, 90), random.randint(-180, 180)) for i in range(n_locations)]

        # Adding 10 reports for every position in our list
        for pos in random_positions:
            for _ in range(n_weather_reports):
                weather = random.randint(-20, 100)

                if pos in dict_map:
                    dict_map[pos].add(weather)
                else:
                    dict_map[pos] = set([weather])

                map.add_report(pos, weather)

        # Checking all the reports were accurately added
        self.assertEqual(len(map), n_weather_reports * n_locations)

        for pos in random_positions:
            self.assertTrue(pos in map)

            self.assertEqual(map[pos], (min(dict_map[pos]), max(dict_map[pos])))

    def test_linear_time_rehashing(self):
        """ Tests that the average time complexity is constant """
        map = RecordsMap()
        n_locations = 100
        n_weather_reports = 10

        # Measuring the time of one read and write operation
        # that we know is in constant time because it's the first one
        start = time.perf_counter()

        map.add_report((12, -12), random.randint(-20, 100))
        map[(12,-12)]

        constant_time = time.perf_counter() - start

        # Creating a list of n random positions
        random_positions = [(random.randint(-90, 90), random.randint(-180, 180)) for i in range(n_locations)]

        start = time.perf_counter()

        # Adding n reports for every position in our list
        for pos in random_positions:
            for _ in range(n_weather_reports):
                map.add_report(pos, random.randint(-20, 100))
                map[pos]

        end = time.perf_counter()

        # Making sure it doesn't take more than three times the constant time on average
        # This is still much faster than linear time
        self.assertLess(end - start, constant_time * n_locations * n_weather_reports * 2)

# You need to add a line here to run the unittests
if __name__ == "__main__":
    unittest.main()
