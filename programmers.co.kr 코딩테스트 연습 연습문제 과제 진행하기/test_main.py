from unittest import TestCase
from main import solution


class Test(TestCase):
    def test1_solution(self):
        self.assertEqual(["korean", "english", "math"],
                         solution([["korean", "11:40", "30"], ["english", "12:10", "20"], ["math", "12:30", "40"]]))

    def test2_solution(self):
        self.assertEqual(["science", "history", "computer", "music"], solution(
            [["science", "12:40", "50"], ["music", "12:20", "40"], ["history", "14:00", "30"],
             ["computer", "12:30", "100"]]))

    def test3_solution(self):
        self.assertEqual(["bbb", "ccc", "aaa"],
                         solution([["aaa", "12:00", "20"], ["bbb", "12:10", "30"], ["ccc", "12:40", "10"]]))
