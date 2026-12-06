#!/usr/bin/env python3

import unittest
import typing
from parameterized import parameterized

class Test(unittest.TestCase):
    data = """obbvb""".splitlines()

    route = "roygbv"

    def test_run(self):
        self.assertTrue(True)

    def test_result(self):
        self.assertEqual("File Result", Elf().execute())

    def test_data(self):
        self.assertEqual(16, Elf().solve(self.data))

    @parameterized.expand([
        [16, ["obbvb"]],
        [11, ["roygbv"]],
        [30, ["vbgyor"]],
        [35, ["vvvvvv"]],
    ])
    def test_examples(self, expected, input):
        self.assertEqual(expected, Elf().solve(input))

class Elf():
    def open_file(self) -> list[str]:
        with open('2026/input/day.2.txt') as inp:
            lines = inp.readlines()
        return [l.strip() for l in lines if len(l.strip()) > 0]

    def execute(self) -> int:
        return self.solve(self.open_file())

    def next_color_distance(self, current_color: str, next_color: str) -> int:
        route = "roygbv"
        if current_color == next_color:
            return len(route)
        current_index = route.index(current_color)
        next_index = route.index(next_color)
        return (next_index - current_index) % len(route)

    def complete_route(self, line: str) -> int:
        total = 0
        if len(line) == 0:
            return total
        current_color = "r"
        for color in line:
            distance_travelled = self.next_color_distance(current_color, color)
            total += distance_travelled
            current_color = color
        return total

    def solve(self, data: list[str]) -> int:
        return self.complete_route(data[0])

if __name__ == "__main__":
    unittest.main()
    print(Elf().execute())