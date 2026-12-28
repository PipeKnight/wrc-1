"""Look into the game's archive: DVD.DAT with its table DVD.BIN. For study only; the game's own driver reads it by itself.

usage: archive.py IMAGE NAME...            size and first bytes of these files
       archive.py IMAGE --list             offset, size and hash of all files
       archive.py IMAGE NAME --out FILE    write one file, below local/ only

The table holds 32-bit words, little endian: the number of files, the two constants of the hash, then (offset, size, hash) for each file, rising by hash.
Names are not stored. The hash is the driver's function Hash, read from the player's EVO_OPT4.IRX, which still has its symbols.
"""
import argparse
from pathlib import Path
import struct
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))  # the portable Python does not add it
import disc

M = 2 ** 31 - 1
FOLDER = "WRC/DATA/"


def key(name, a=31415, b=27183):
    h = 0
    for c in name.upper().encode("latin-1"):
        h = (a * h + (c ^ 128) - 128) % 2 ** 32 % M
        a = a * b % 2 ** 32 % (M - 1)
    return h


def table(data):
    """hash -> (offset, size), and the hash's constants."""
    n, a, b = struct.unpack_from("<3I", data)
    if len(data) < 12 + 12 * n:
        raise ValueError("DVD.BIN is shorter than its count says")
    return {h: (offset, size) for offset, size, h in struct.iter_unpack("<3I", data[12:12 + 12 * n])}, (a, b)


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("image", type=Path)
    p.add_argument("names", nargs="*")
    p.add_argument("--list", action="store_true")
    p.add_argument("--out", type=Path)
    a = p.parse_args()
    d = disc.Disc(a.image)
    files, constants = table(d.file_data(FOLDER + "DVD.BIN"))
    start = d.files[FOLDER + "DVD.DAT"][0]
    if d.stride != 2048:
        raise SystemExit("Convert the image to .iso first")

    def read(offset, size):
        d.file.seek(start * 2048 + offset)
        return d.file.read(size)

    if a.list:
        for h, (offset, size) in sorted(files.items(), key=lambda f: f[1]):
            print(f"{offset:>11} {size:>10} {h:08x}")
    for name in a.names:
        found = files.get(key(name, *constants))
        print(name, found and (*found, read(found[0], min(found[1], 32))))
        if found and a.out:
            local = Path(__file__).resolve().parents[1] / "local"
            if local not in a.out.resolve().parents:
                raise SystemExit("Files from the disc are only written below local/")
            a.out.write_bytes(read(*found))


if __name__ == "__main__":
    main()
