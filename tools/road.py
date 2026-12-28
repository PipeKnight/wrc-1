"""The road of a stage and the stage clock, as WRC: World Rally Championship keeps them in main memory. For tools/pilot.py.

Translated to Python from the autopilot of WRC-Recomp by ADHD-TISM (wrcrecomp/runtime/pad.c, commit 6648824d58de, MIT, see
third_party/wrc-recomp/LICENSE), who found this layout in the American edition:

- The road is a table of 8 to 64 pointers to parallel lines across the road. Each line is one run of points (x, y, z, w), about 5 units
  apart in driving order, 1 unit about 1 m, y up. The middle line is the road's middle; the outer ones climb the banks.
- No fixed pointer leads to the table on every stage, so memory is searched for its form, and the table whose middle line passes the car wins.
- The clock is a count of pictures inside the car's data, followed by the rate. It runs from the countdown and stops at the finish.

Changed: Python, whole numbers for the rate of both editions, no search state. Nothing here was tried with a disc yet.
"""
from array import array
import math
import struct
import sys

LOW = 0x100000
GAP = 100.0  # the first gap of a line can be 50 units
LIMIT = 1e6
CLOCK = 0x26C8  # from the car's matrix; American edition


def point(ram, at):
    p = struct.unpack_from("<3f", ram, at)
    return p if all(-LIMIT < v < LIMIT for v in p) else None  # false for NaN too


def is_line(ram, address):
    """Four sound points at most GAP apart, and not all the same."""
    at = address & 0x1FFFFFFF
    if at & 15 or at < LOW or at + 128 > len(ram):
        return False
    points = [point(ram, at + 16 * k) for k in range(4)]
    if None in points:
        return False
    steps = [math.dist(p, q) for p, q in zip(points, points[1:])]
    return max(steps) <= GAP and max(steps) > 0.5


def line(ram, address, most=16384):
    """The points of a line, up to a jump, a bad value or the end of memory."""
    at, points = address & 0x1FFFFFFF, []
    while len(points) < most and at + 16 <= len(ram):
        p = point(ram, at)
        if p is None or points and math.dist((p[0], p[2]), (points[-1][0], points[-1][2])) > GAP:
            break
        points.append(p)
        at += 16
    return points


def find(ram, near, reach=40.0, least=400):
    """(address of the table, number of lines, points of the middle line) of the road closest to near = (x, z), or None."""
    words = array("I", ram[:len(ram) & ~3])
    if sys.byteorder == "big":
        words.byteswap()
    known, best, k, n = {}, None, LOW // 4, len(words)

    def good(word):
        if word & 15 or not LOW <= word & 0x1FFFFFFF < len(ram):
            return False
        if word not in known:
            known[word] = is_line(ram, word)
        return known[word]

    while k < n:
        if not good(words[k]):
            k += 1
            continue
        end = k + 1
        while end < n and end - k < 64 and good(words[end]):
            end += 1
        if end - k >= 8:
            points = line(ram, words[k + (end - k) // 2])
            if len(points) >= least:  # what the menus leave in memory has about 200
                far, at = min((math.dist((p[0], p[2]), near), i) for i, p in enumerate(points))
                if far < reach and at < len(points) - 3 and (best is None or far < best[0]):
                    best = far, k * 4, end - k, points
        k = end
    return best and best[1:]


def clock(data):
    """(pictures, rate) from the eight bytes at CLOCK behind the car's matrix, or None if no clock is there."""
    count, rate = struct.unpack("<2I", data)
    return (count, rate) if rate in (50, 60) else None
