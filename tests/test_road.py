"""The search for the road in made-up memory. No game data."""
import math
from pathlib import Path
import struct
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import road


class Memory:
    def __init__(self):
        self.ram = bytearray(4 << 20)

    def line(self, at, points):
        for i, p in enumerate(points):
            struct.pack_into("<4f", self.ram, at + 16 * i, *p, 1.0)
        struct.pack_into("<4f", self.ram, at + 16 * len(points), 1e9, 0, 0, 0)

    def table(self, at, lines, count, bend, first=0x200000, mirror=0):
        for k in range(lines):
            start = first + k * 0x8000
            self.line(start, [((k - lines // 2) * 3.0 + bend(i), 0.0, i * 5.0) for i in range(count)])
            struct.pack_into("<I", self.ram, at + 4 * k, start | mirror)


class Road(unittest.TestCase):
    def test_the_table_beside_the_car_is_found_and_its_middle_line_is_the_road(self):
        m = Memory()
        bend = lambda i: 40 * math.sin(i / 60)
        m.table(0x180004, 9, 500, bend, mirror=0x20000000)  # an uncached mirror of the same memory
        m.table(0x190000, 9, 500, lambda i: 900.0, first=0x300000)  # another road, far away
        at, lines, points = road.find(m.ram, (bend(250) + 4, 1251.0))
        self.assertEqual((at, lines, len(points)), (0x180004, 9, 500))
        self.assertAlmostEqual(points[250][0], bend(250), places=3)
        self.assertEqual(road.find(m.ram, (903.0, 1000.0))[0], 0x190000)

    def test_no_road_where_none_is(self):
        m = Memory()
        m.table(0x180000, 9, 200, lambda i: 0.0)  # as short as what the menus leave behind
        m.table(0x190000, 7, 500, lambda i: 0.0, first=0x300000)  # too few lines
        self.assertIsNone(road.find(m.ram, (0.0, 500.0)))
        m.table(0x180000, 9, 500, lambda i: 0.0)
        self.assertIsNotNone(road.find(m.ram, (0.0, 500.0)))
        self.assertIsNone(road.find(m.ram, (60.0, 500.0)))  # the car is not on it
        self.assertIsNone(road.find(m.ram, (0.0, 2495.0)))  # the car has reached its end

    def test_lines_end_at_jumps_and_bad_values(self):
        m = Memory()
        m.line(0x200000, [(0, 0, 0), (0, 0, 50), (0, 0, 55), (0, 0, 60), (0, 0, 65)])  # a first gap of 50 is all right
        self.assertTrue(road.is_line(m.ram, 0x200000))
        self.assertEqual(len(road.line(m.ram, 0x200000)), 5)
        struct.pack_into("<f", m.ram, 0x200000 + 48, math.nan)
        self.assertEqual(len(road.line(m.ram, 0x200000)), 3)
        self.assertFalse(road.is_line(m.ram, 0x200000))
        self.assertFalse(road.is_line(m.ram, 0x200008))
        self.assertFalse(road.is_line(m.ram, 0x280000))  # zeros: four times the same point
        self.assertFalse(road.is_line(m.ram, len(m.ram) - 16))

    def test_the_clock_has_a_rate(self):
        self.assertEqual(road.clock(struct.pack("<2I", 7869, 60)), (7869, 60))
        self.assertEqual(road.clock(struct.pack("<2I", 7, 50)), (7, 50))
        self.assertIsNone(road.clock(bytes(8)))


if __name__ == "__main__":
    unittest.main()
