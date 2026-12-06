#!/usr/bin/env python3

import unittest
import typing
from parameterized import parameterized

class Test(unittest.TestCase):
    data = """57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76""".splitlines()

    def test_run(self):
        self.assertTrue(True)

    def test_result(self):
        self.assertEqual("File Result", Elf().execute())

    def test_data(self):
        self.assertEqual((186276, 193050), Elf().solve(self.data))

    def test_rank(self):
        self.assertEqual([57, 43, 76], Elf().rank(self.data)[:3])

    @parameterized.expand([
        [(186276, 193050), [57,
57,
55,
57,
76,
78,
57,
45,
43,
78,
43,
76,
43,
78,
57,
45,
57,
76,
43,
43,
76]],
    ])
    def test_examples(self, expected, input):
        self.assertEqual(expected, Elf().solve(input))

class Elf():
    def open_file(self) -> list[str]:
        with open('2026/input/day.1.txt') as inp:
            lines = inp.readlines()
        return [l.strip() for l in lines if len(l.strip()) > 0]

    def execute(self) -> tuple[int, int]:
        return self.solve(self.open_file())

    def rank(self, data: list[str]) -> list[int]:
        counts = {}
        for line in data:
            num = int(line)
            if num not in counts:
                counts[num] = 0
            counts[num] += 1
        sorted_counts = sorted(counts.items(), key=lambda x: x[1], reverse=True)
        return [item[0] for item in sorted_counts]

    def score(self, data: list[str]) -> tuple[int, int]:
        most_common = self.rank(data)
        return (most_common[0] * most_common[1] * most_common[2], most_common[-1] * most_common[-2] * most_common[-3])

    def solve(self, data: list[str]) -> tuple[int, int]:
        return self.score(data)

if __name__ == "__main__":
    unittest.main()
    print(Elf().execute())