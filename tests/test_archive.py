"""The archive's table with made-up files. No game data."""
from pathlib import Path
import struct
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import archive


class Archive(unittest.TestCase):
    def test_the_hash_ignores_case_and_follows_the_constants(self):
        self.assertEqual(archive.key(""), 0)
        self.assertEqual(archive.key("a"), 65)
        self.assertEqual(archive.key("ab"), 31415 * 27183 % (2 ** 31 - 2) * 65 % 2 ** 32 % (2 ** 31 - 1) + 66)
        self.assertEqual(archive.key("Made_Up.Str"), archive.key("MADE_UP.STR"))
        self.assertNotEqual(archive.key("ab", 3, 5), archive.key("ab"))

    def test_records_are_offset_size_hash_behind_three_words(self):
        names = {"one.txt": (0, 5), "two.txt": (5, 9)}
        records = sorted((archive.key(n), *f) for n, f in names.items())
        data = struct.pack("<3I", 2, 31415, 27183) + b"".join(struct.pack("<3I", o, s, h) for h, o, s in records) + bytes(4)
        files, constants = archive.table(data)
        self.assertEqual({n: files[archive.key(n, *constants)] for n in names}, names)
        with self.assertRaises(ValueError):
            archive.table(data[:-8])


if __name__ == "__main__":
    unittest.main()
