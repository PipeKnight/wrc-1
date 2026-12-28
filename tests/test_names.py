"""Names carried from one made-up program to another. No game data."""
from pathlib import Path
import struct
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import names


def program(words, functions=()):
    strings = b"\0" + b"".join(n.encode() + b"\0" for _, _, n in functions)
    symbols, at = b"", 1
    for address, size, name in functions:
        symbols += struct.pack("<IIIBBH", at, address, size, 2, 0, 1)
        at += len(name) + 1
    code = struct.pack(f"<{len(words)}I", *words)
    start = 52 + 32
    sections = start + len(code) + len(symbols) + len(strings)
    head = b"\x7fELF\1\1\1".ljust(16, b"\0") + struct.pack("<HHIIIIIHHHHHH", 2, 8, 1, 0x100000, 52, sections, 0, 52, 32, 1, 40, 2, 0)
    table = struct.pack("<10I", 0, 2, 0, 0, start + len(code), len(symbols), 1, 0, 4, 16)
    table += struct.pack("<10I", 0, 3, 0, 0, start + len(code) + len(symbols), len(strings), 0, 0, 1, 0)
    return head + struct.pack("<8I", 1, start, 0x100000, 0x100000, len(code), len(code), 5, 16) + code + symbols + strings + table


def function(first, target, constant=7):
    """lui, addiu, a call, a stack slot, a small constant, four sums, return."""
    return [0x3C040000 | first, 0x24840000 | first, 0x0C000000 | target, 0xAFBF0010, 0x24050000 | constant, *[0x00851021 + 0x800 * i for i in range(4)], 0x03E00008, 0]


class Names(unittest.TestCase):
    def test_addresses_do_not_matter_but_constants_do(self):
        other = program(function(0x12, 0x40000) + function(0x12, 0x40000, 9), [(0x100000, 44, "seven"), (0x10002C, 44, "nine")])
        mine = program([0] * 5 + function(0x34, 0x50000, 9) + function(0x35, 0x50010))
        self.assertEqual(names.match(mine, other), ({0x100014: "nine", 0x100040: "seven"}, 2, 2))

    def test_doubtful_places_get_no_name(self):
        other = program(function(0x12, 0x40000), [(0x100000, 44, "one")])
        self.assertEqual(names.match(program(function(1, 1) + function(2, 2) + [0]), other)[0], {})  # fits twice
        both = program(function(1, 1) + function(2, 2), [(0x100000, 44, "one"), (0x10002C, 44, "two")])
        self.assertEqual(names.match(program(function(3, 3) + [0]), both)[0], {})  # two names claim it


if __name__ == "__main__":
    unittest.main()
