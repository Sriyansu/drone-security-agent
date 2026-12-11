
import unittest

from database.frame_index import (
    get_all_objects,
    search_by_object,
    search_by_time
)


class TestDroneDatabase(unittest.TestCase):

    def test_objects_exist(self):
        objects = get_all_objects()

        self.assertIn("person", objects)
        self.assertIn("truck", objects)
        self.assertIn("van", objects)

    def test_search_person(self):
        results = search_by_object("person")

        self.assertGreater(len(results), 0)

    def test_search_van(self):
        results = search_by_object("van")

        self.assertGreater(len(results), 0)

        timestamps = [row[0] for row in results]

        self.assertIn("00:07", timestamps)

    def test_search_by_time(self):
        results = search_by_time("00:01", "00:04")

        self.assertEqual(len(results), 4)

    def test_case_insensitive_search(self):
        lower = search_by_object("van")
        upper = search_by_object("VAN")

        self.assertEqual(lower, upper)


if __name__ == "__main__":
    unittest.main()
