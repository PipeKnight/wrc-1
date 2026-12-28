# WRC: World Rally Championship — status

## 2026-12-28 · Skeleton, without a disc

**Nothing of the game has run.** No image was here. Nothing below says anything about how the game behaves.

- **Structure** from my WRC II Extreme skeleton at `23fcece`, which comes from my WRC 3 port at `4415305`. The 144 patches in `patches/order.txt` are its list, unchanged; three more files
  lie in the folder and are not applied.
- **Disc check** by serial: `SCES-50139` (runs at 50 Hz) and `SLUS-20419` (60 Hz). Sums are only written to the log and never refuse a disc. No demo or other edition is known to the check
  yet; such a disc is refused with the serial found on it.
- **Images others describe, not compared with a disc or with Redump by me:** European, 2,727,444,480 bytes, SHA-1 `0bb3d41737bc5465241eb7bb23b5170034c3766f` (the source of my copy says so);
  American 1.00, 2,843,541,504 bytes, CRC-32 `1c2f8881` (WRC-Recomp's profile). They are not in the list of published images until they are compared.
- **Test driver** (`tools/pilot.py`, `tools/road.py`): follows the road as WRC-Recomp found it. Tried only on made-up memory.
- **Checked:** on Linux, 17 quick unit tests with made-up images and memory: both serials are accepted with unknown sums and give their video mode; other games and named
  editions are refused; the log holds serial, version, volume name and sums and no path; the road and the clock are found in made-up memory. The remaining unit tests (player, packages,
  Linux tools) and the check that the patch list applies wait for a free place on the test machine.
- **Not checked:** a real disc, a build of the runner in this repository, `Launcher.cs` with a compiler, packages, Windows, macOS, RecompLauncher.

**Taken over and still to be proven here.** `recomplauncher.json`, `packaging/` and the workflow are WRC 3's with this game's name and both serials. They are a draft, not a claim. `tools/package.py`
stops until `packaging/` has the icon (`icon.png`, `icon.ico`, `icon.icns` and `ICON.md`, the official European cover).

**Open question.** RecompLauncher already lists WRC-Recomp under this game's name. Whether and how mine appears beside it is not decided.

**Next.** With the image: compare its sums, then steps 1 to 4 of [FIND-AGAIN](FIND-AGAIN.md).
