from unittest import TestCase
from main import solution


class Test(TestCase):
    def test1_solution(self):
        self.assertEqual(2, solution(0, 5, 30, 0, 7, 0))

    def test2_solution(self):
        self.assertEqual(1, solution(12, 0, 0, 12, 0, 30))

    def test3_solution(self):
        self.assertEqual(0, solution(0, 6, 1, 0, 6, 6))

    def test4_solution(self):
        self.assertEqual(1, solution(11, 59, 30, 12, 0, 0))

    def test5_solution(self):
        self.assertEqual(1, solution(11, 58, 59, 11, 59, 0))

    def test6_solution(self):
        self.assertEqual(2, solution(1, 5, 5, 1, 5, 6))

    def test7_solution(self):
        self.assertEqual(2852, solution(0, 0, 0, 23, 59, 59))
