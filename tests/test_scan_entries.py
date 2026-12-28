"""The search for entry points in made-up programs. No game data."""
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import scan_entries as scan

BASE = 0x100000


def program(tail_call=False):
    """A kernel patch, constructors of four instructions each right behind it, and their table."""
    words = [scan.TLBWI, 1, scan.JR_RA, 0] * 30
    first = BASE + 4 * len(words)
    for i in range(12):
        words += [0x24020001, 0x08040000 if tail_call else 0xAC820000, 0 if tail_call else scan.JR_RA, 0][:4]
    if tail_call:
        words[-4:] = [0x24020001, 1, 0x08040000, 0]  # the last one ends with a jump, not a return
    entries = [first + 16 * i for i in range(12)]
    return words + entries + [0, 0, 5, 9], entries


class Scan(unittest.TestCase):
    def test_constructors_behind_a_kernel_patch_come_from_their_table(self):
        for tail_call in (False, True):
            words, entries = program(tail_call)
            self.assertEqual(scan.constructors(BASE, words), set(entries))
            self.assertEqual(scan.code_ranges(BASE, words), [])  # the range itself is dropped with the patch

    def test_other_rising_words_are_no_table(self):
        words, entries = program()
        self.assertEqual(scan.constructors(BASE, words[:-16] + [0] * 0x1100 + words[-16:]), set())  # too far from the code
        self.assertEqual(scan.constructors(BASE, [scan.JR_RA, 0] + [BASE + 0x800 + 16 * i for i in range(12)]), set())  # points forward
        self.assertEqual(scan.constructors(BASE, list(range(1, 40))), set())


if __name__ == "__main__":
    unittest.main()
