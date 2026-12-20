from unittest import TestCase
from main import solution


class Test(TestCase):
    def test1_solution(self):
        self.assertEqual(7, solution(["...D..R", ".D.G...", "....D.D", "D....D.", "..D...."]))