import unittest
from algorithms import bubble_sort, merge_sort


class TestSorting(unittest.TestCase):

    def check_sort(self, arr, expected):
        self.assertEqual(bubble_sort(arr.copy()), expected)
        self.assertEqual(merge_sort(arr.copy()), expected)

    def test_normal(self):
        self.check_sort([5, 2, 8, 1], [1, 2, 5, 8])

    def test_empty(self):
        self.check_sort([], [])

    def test_single(self):
        self.check_sort([7], [7])

    def test_duplicates(self):
        self.check_sort([4, 2, 4, 1], [1, 2, 4, 4])

    def test_sorted(self):
        self.check_sort([1, 2, 3], [1, 2, 3])

    def test_reverse(self):
        self.check_sort([5, 4, 3, 2], [2, 3, 4, 5])

    def test_negative(self):
        self.check_sort([-3, 2, -1], [-3, -1, 2])

    def test_invalid(self):
        with self.assertRaises(TypeError):
            bubble_sort([1, "abc"])

        with self.assertRaises(TypeError):
            merge_sort([1, "abc"])


if __name__ == "__main__":
    unittest.main(verbosity=2)