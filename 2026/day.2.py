#!/usr/bin/env python3

import unittest
import typing
from parameterized import parameterized
from collections import defaultdict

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
        self.assertEqual(expected, Elf().complete_route(input))

    @parameterized.expand([
        [(32, "rrbbyy"), ["rybryb"]],
        [(33, "rvvvbg"), ["vrvbvg"]],
        [(55, None), ["groovyyoyo"]],
        [(103, None), ["roygbvroygbvroygbv"]],
    ])
    def test_longest_route(self, expected, input):
        self.assertEqual(expected[0], Elf().longest_route(input)[0])
        if expected[1] is not None:
            self.assertEqual(expected[1], Elf().longest_route(input)[1])

class Elf():
    def open_file(self) -> list[str]:
        with open('2026/input/day.2.txt') as inp:
            lines = inp.readlines()
        return [l.strip() for l in lines if len(l.strip()) > 0]

    def execute(self) -> int:
        return (self.solve(self.open_file()), self.longest_route(self.open_file())[0])

    def next_color_distance(self, current_color: str, next_color: str) -> int:
        route = "roygbv"
        if current_color == next_color:
            return len(route)
        current_index = route.index(current_color)
        next_index = route.index(next_color)
        return (next_index - current_index) % len(route)

    def complete_route(self, line: str | list[str]) -> int:
        if isinstance(line, list):
            line = ''.join(line)
        total = 0
        if len(line) == 0:
            return total
        current_color = "r"
        for color in line:
            distance_travelled = self.next_color_distance(current_color, color)
            total += distance_travelled
            current_color = color
        return total

    def longest_route(self, line: str | list[str]) -> tuple[int, str]:
        if isinstance(line, list):
            line = ''.join(line)
        count_colours = defaultdict(int)
        for color in line:
            count_colours[color] += 1
        new_route = ''.join(["r" * count_colours['r'],
                            "v" * count_colours['v'], 
                            "b" * count_colours['b'], 
                            "g" * count_colours['g'], 
                            "y" * count_colours['y'], 
                            "o" * count_colours['o']]  )
        return (self.complete_route(new_route), new_route)

    def solve(self, data: list[str]) -> int:
        return self.complete_route(data[0])

if __name__ == "__main__":
    unittest.main()
    print(Elf().execute())