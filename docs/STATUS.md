# WRC: World Rally Championship — status

## 2026-12-28 · The game runs up to the first stage's start menu

The first build ran at the first try, without a change to a patch. European disc, Linux, software drawing, no window, blank card; Windows, macOS, a graphics card and a person at the pad have not been tried.

- **Build:** 253,713 instructions, 2,496 functions, 120 entry points from the scan. In 2,400 and twice 3,700 pictures no code was missing.
- **Seen:** language, card question, formatting the blank card, logos, opening film, main menu, difficulty, car, driver, map, set-up, "start race" of Monte Carlo SS1 in the championship.
- **Pace in the menus:** 2,262 new pictures in 2,400 refreshes, so 50 a second.
- **Route:** `tests/start.route`. Cross ends the logos and the film. The card screen starts at "retry"; right selects "format".
- **Two looks a run:** captures at odd distances alternate between the two half pictures and differ by one line. Capture at even distances.
- **Log:** the game writes register `0x0F` once for each vector program; the runtime calls it unknown. In this place it means "nothing", and the pictures show no fault.

## 2026-12-28 · The European disc

- **Disc:** `SCES-50139` version 1.02, volume `WRC2001`, 14 files, 2,727,444,480 bytes, SHA-1 `0bb3d41737bc5465241eb7bb23b5170034c3766f`, the same as [redump.org/disc/4607](http://redump.org/disc/4607/). Boot program 1,293,360 bytes,
  SHA-256 `7e497087328ab6d66b63c1a548c1c56932715ef94651fe57273bcf9fcc1955b1`. PAL. IOP modules: INET, LIBSD, MCMAN, MCSERV, PADMAN, SIO2MAN, EVO_OPT4, USBD, LGDEV, and IOPRP234.IMG.
- **Program:** plain, one segment. 24 constructors behind the data, taken from their table (`tools/scan_entries.py`).
- **Archive:** table and name hash read, `tools/archive.py`; see [FINDINGS](FINDINGS.md).
- **Two early builds with the same serial**, a preview of August 2001 and a build of WRC II Extreme of July 2002, are refused: they lack `WRC/IRX/EVO_OPT4.IRX`. The first was tried, the second is known from its list of files.
- **Checked:** the unit tests that these changes touch pass; the whole list has not run again since.

## 2026-12-28 · Skeleton, without a disc

**Nothing of the game has run.** No image was here. Nothing below says anything about how the game behaves.

- **Structure** from my WRC II Extreme skeleton at `23fcece`, which comes from my WRC 3 port at `4415305`. The 144 patches in `patches/order.txt` are its list, unchanged; three more files
  lie in the folder and are not applied.
- **Disc check** by serial: `SCES-50139` (runs at 50 Hz) and `SLUS-20419` (60 Hz). Sums are only written to the log and never refuse a disc. No demo or other edition is known to the check
  yet; such a disc is refused with the serial found on it.
- **Images others describe, not compared with a disc or with Redump by me:** European, 2,727,444,480 bytes, SHA-1 `0bb3d41737bc5465241eb7bb23b5170034c3766f` (the source of my copy says so);
  American 1.00, 2,843,541,504 bytes, CRC-32 `1c2f8881` (WRC-Recomp's profile). They are not in the list of published images until they are compared.
- **Test driver** (`tools/pilot.py`, `tools/road.py`): follows the road as WRC-Recomp found it. Tried only on made-up memory.
- **Checked:** on Linux, 39 unit tests, one skipped because there is no icon yet, and the patch list applies to the pinned runtime's source. The tests cover: both serials are accepted with unknown sums and give their video mode; other games and named
  editions are refused; the log holds serial, version, volume name and sums and no path; the road and the clock are found in made-up memory.
- **Not checked:** a real disc, a build of the runner in this repository, `Launcher.cs` with a compiler, packages, Windows, macOS, RecompLauncher.

**Taken over and still to be proven here.** `recomplauncher.json`, `packaging/` and the workflow are WRC 3's with this game's name and both serials. They are a draft, not a claim. `tools/package.py`
stops until `packaging/` has the icon (`icon.png`, `icon.ico`, `icon.icns` and `ICON.md`, the official European cover).

**Open question.** RecompLauncher already lists WRC-Recomp under this game's name. Whether and how mine appears beside it is not decided.

**Next.** With the image: compare its sums, then steps 1 to 4 of [FIND-AGAIN](FIND-AGAIN.md).
