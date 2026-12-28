"""Give functions of the boot program the names that the same functions have in a program with symbols.

usage: names.py PROGRAM OTHER OUT       OUT: ADDRESS NAME, one per line; keep it below local/, it comes from a build that is only for study

A function fits if every instruction is the same after addresses (jumps, upper halves, offsets and constants that follow them) are left out.
Only functions of at least eight instructions count, and only if exactly one place fits and only one name claims it.
"""
import argparse
from collections import defaultdict
from pathlib import Path
import struct

IMMEDIATE = {9, 13, 15, *range(32, 47), 49, 54, 55, 57, 62, 63}  # addiu, ori, lui, loads and stores
STACK = 29


def mask(w):
    op, base = w >> 26, w >> 21 & 31
    if op in (2, 3):
        return w & 0xFC000000
    if op in IMMEDIATE and not (op != 15 and base in (0, STACK)):  # stack offsets and small constants tell functions apart
        return w & 0xFFFF0000
    return w


def loaded(data):
    """The parts in memory (address, words) and the functions (address, size, name)."""
    parts, functions = [], []
    head, sections = struct.unpack_from("<II", data, 28)
    count, = struct.unpack_from("<H", data, 44)
    for i in range(count):
        kind, offset, base, _, size = struct.unpack_from("<5I", data, head + 32 * i)
        if kind == 1 and size:
            parts.append((base, struct.unpack_from(f"<{size // 4}I", data, offset)))
    for i in range(struct.unpack_from("<H", data, 48)[0]):
        s = struct.unpack_from("<10I", data, sections + 40 * i)
        if s[1] == 2:
            names = struct.unpack_from("<10I", data, sections + 40 * s[6])[4]
            for at in range(s[4], s[4] + s[5], 16):
                name, value, size, info = struct.unpack_from("<IIIB", data, at)
                if info & 15 == 2:
                    functions.append((value, size, data[names + name:data.index(b"\0", names + name)].decode("latin-1")))
    return parts, sorted(functions)


def match(program, other, least=8):
    parts, _ = loaded(program)
    places = defaultdict(list)
    masked = []
    for number, (base, words) in enumerate(parts):
        m = [mask(w) for w in words]
        masked.append(m)
        for i in range(len(m) - least):
            places[tuple(m[i:i + least])].append((number, i))
    sources, functions = loaded(other)
    claims, tried = defaultdict(set), 0
    for address, size, name in functions:
        for base, words in sources:
            i, n = (address - base) // 4, size // 4
            if 0 <= i and i + n <= len(words) and n >= least:
                tried += 1
                want = [mask(w) for w in words[i:i + n]]
                while n > least and want[-1] == 0:
                    want.pop()
                    n -= 1
                fit = [(k, j) for k, j in places.get(tuple(want[:least]), ()) if masked[k][j:j + n] == want]
                if len(fit) == 1:
                    claims[parts[fit[0][0]][0] + 4 * fit[0][1], n].add(name)
    return {at: names.pop() for (at, _), names in claims.items() if len(names) == 1}, tried, len(functions)


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("program", type=Path)
    p.add_argument("other", type=Path)
    p.add_argument("out", type=Path)
    a = p.parse_args()
    found, tried, known = match(a.program.read_bytes(), a.other.read_bytes())
    a.out.write_text("".join(f"{at:08x} {name}\n" for at, name in sorted(found.items())))
    print(f"{known} functions named, {tried} long enough, {len(found)} found in {a.program.name}")


if __name__ == "__main__":
    main()
