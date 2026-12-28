# What has to be found, and in what order

The general table stands in `docs/FIND-AGAIN.md` of my WRC II Extreme port. Here is only what is different or already known for this game. "American" facts come from
[WRC-Recomp's notes](FINDINGS.md) and have to be checked on the European disc.

| Step | What | Known | To do |
| --- | --- | --- | --- |
| 1 | Is the boot program packed? | American: no. One segment from `0x100000` to `0x22dd80`, no section names, code up to `0x20b244` | `tools/inspect_disc.py` shows the segments. If plain, translate everything in advance: entry list for `eerecomp`, and `build.sh` must keep `entries.txt` |
| 2 | Entry points | American: 23 constructors at `0x22ce80` to `0x22d7c0`, their table right behind them. A block linked for other addresses (kernel patch) ends exactly where they begin | **Trap:** `scan_entries.py` of my Kaido Battle 2 port joins code less than 16 KB apart and drops a range that writes the TLB, so it would probably drop these constructors with the kernel patch. Start from the table instead: a run of rising pointers into the block in front of it |
| 3 | Boot | The game reboots the IOP with `IOPRP234.IMG`; its loader wants version "2340". `LGDEV.IRX` is for Logitech wheels | Watch the module list. A wheel driver that finds nothing must not stop the boot |
| 4 | Route to the menu and into a stage | American, 60 Hz, blank card: right and Cross create the save, Start at the title, main menu by picture 2300; Single Rally, Monte Carlo, first stage from about 5200. Cross ends the opening film, Start does not; the logos cannot be shortened. Cross is the throttle, not Up | From captures at 50 Hz, with the language question. Then `tests/boot.sha256` |
| 5 | Kicks | One program stores the fourth corner one pair after the kick, another writes one quadword every two pairs after having kicked with three of nine | With `PS2_VU_DEFER_XGKICK=1` the packet leaves at the next kick or at the end of the program. That covers both forms, but reads late: look for a program that uses the same buffer again before its next kick. Compare with `vu-xgkick-delay.patch`, which waits for one pair and so misses the second form |
| 6 | Clipping near the camera | A program computes 1/x and 1/y; the second division ends during a wait for P. Flags are read exactly four pairs after they are set | My runtime counts both. Test: the camera at the start line and a crash into the barrier; long wedges mean it does not |
| 7 | Car, road, clock | American: pointer to the car's matrix at `0x22e664`, clock at +`0x26c8` and rate behind it | European: find the pointer by two memory copies from one drive, then `pilot.py --car-pointer`. The rate should read 50 |
| 8 | Sound | Sum of the voices up to 93,000 at the start of a stage | Record the first 20 seconds of a stage, look for jumps; count voice starts a second |
| 9 | Sun | Row of 32 depth values read back in every picture with the sun in view | Count downloads; `late-depth.patch` if there are any |
| 10 | 16:9 | Option word at +`0x28` of the settings, header `0x01000098`; the camera gets 4/3 or 16/9 | Third form for `game-format.patch` |
| 11 | Films | 512 x 224 at 60 pictures a second, every other picture holds the lines between | Runs on the runtime's video chip. European: 50 a second and other lines |

Rally roads: some lines begin with a gap of 50 units, and tables from the menus with about 200 points stay in memory; `tools/road.py` allows for both.

## Early builds

A preview of 10 August 2001 and a prototype of 11 January 2002 may become available. They are only searched for symbols and debug data that help to name functions. Nothing from them goes into Git.

## American edition

Needs its own image for every step: route at 60 Hz, `--ntsc`, language, card, packages. Until then the README says that nobody tried it here.
