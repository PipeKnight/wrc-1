"""The small changes to the game's program (game-patches/) are named after one exact version and well formed."""
import re
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import game


class GamePatches(unittest.TestCase):
    def test_names_and_lines(self):
        files = sorted((ROOT / "game-patches").glob("*.pnach"))
        self.assertTrue(files)
        for file in files:
            name = re.fullmatch(r"([A-Z]{4}-\d{5})_[0-9A-F]{8}", file.stem)
            self.assertTrue(name and name[1] in game.EDITIONS, file.name)
            lines = [x for x in file.read_text(encoding="ascii").splitlines() if x and not x.startswith(("//", "gametitle=", "comment="))]
            self.assertTrue(lines)
            for line in lines:
                self.assertRegex(line, r"^patch=0,EE,2[0-9A-F]{7},extended,[0-9A-F]{8}$")


if __name__ == "__main__":
    unittest.main()
