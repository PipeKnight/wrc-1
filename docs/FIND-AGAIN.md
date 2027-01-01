# What has to be found, and in what order

The general table stands in `docs/FIND-AGAIN.md` of my WRC II Extreme port. Here is only what is different or already known for this game. "American" facts come from
[WRC-Recomp's notes](FINDINGS.md) and have to be checked on the European disc.

| Step | What | Known | To do |
| --- | --- | --- | --- |
| 1 | Is the boot program packed? | **No, in both editions.** European 1.02: one segment from `0x100000` to `0x23ba00`, main code up to `0x20e0a4` | Done, 28 December 2026. `tools/build.sh` translates everything and keeps `entries.txt`. The players' setup does the same since 29 December 2026 |
| 2 | Entry points | European: 24 constructors at `0x23ab00` to `0x23b420`, their table right behind them; kernel patch apart from them. American: 23, directly behind the kernel patch | `tools/scan_entries.py` takes them from the table, because the rule for code ranges alone would drop them in the American edition. Test: `tests/test_scan_entries.py` |
| 3 | Boot | The game reboots the IOP with `IOPRP234.IMG`; its loader wants version "2340". `LGDEV.IRX` is for Logitech wheels | **Done, 28 December 2026.** All modules load; the wheel driver does not hold up the boot |
| 4 | Route to the menu and into a stage | American, 60 Hz, blank card: right and Cross create the save, Start at the title, main menu by picture 2300; Single Rally, Monte Carlo, first stage from about 5200. Cross ends the opening film, Start does not; the logos cannot be shortened. Cross is the throttle, not Up | **Done for the first stage, 29 December 2026:** `tests/start.route` leads to the start line. **Open:** other rallies, `tests/boot.sha256` |
| 5 | Kicks | WRC-Recomp: one program stores the fourth corner one pair after the kick, another writes one quadword every two pairs after having kicked with three of nine | **Done, 29 December 2026.** Packets leave at the kick, so no `PS2_VU_DEFER_XGKICK`; `vu-kick-store.patch` waits for the one pair. The second form did not occur in 272 million packets on the way to Monte Carlo SS1 and through it. If shapes are stretched in another place, count there |
| 6 | Clipping near the camera | A program computes 1/x and 1/y; the second division ends during a wait for P. Flags are read exactly four pairs after they are set | My runtime counts both. Test: the camera at the start line and a crash into the barrier; long wedges mean it does not |
| 7 | Car, road, clock | American: pointer to the car's matrix at `0x22e664`, clock at +`0x26c8` and rate behind it | **Done, 29 December 2026.** European pointer: `0x23c414`; clock in the same place, rate 50; forward is +z. `pilot.py --car-pointer 0x23c414 --grip 4 --brake 3` finishes Monte Carlo SS1 |
| 8 | Sound | Sum of the voices up to 93,000 at the start of a stage | European: 2.8 % of the samples at full scale in the first 20 seconds. **Open:** the cause. Record the first 20 seconds of a stage, look for jumps; count voice starts a second |
| 9 | Sun | Row of 32 depth values read back in every picture with the sun in view | Done 30 December: once a picture with the sun in view; `late-sun.patch` no longer waits for them (`docs/STATUS.md`) |
| 10 | 16:9 | Option word at +`0x28` of the settings, header `0x01000098`; the camera gets 4/3 or 16/9 | **Done, 1 January 2027:** `patches/race-cameras.patch`, a form of its own (see "The camera's shape" below). **Open:** the American program |
| 11 | Films | 512 x 224 at 60 pictures a second, every other picture holds the lines between | Runs on the runtime's video chip. European: 50 a second and other lines |
| 12 | Default controls | European: the routine at `0x13af10` writes the default settings; set-up and buttons of both players at `0x13b178` and `0x13b184` (options +52 and +56) | **Done, 29 December 2026:** `game-patches/SCES-50139_B9373369.pnach`. **Open:** the same loop in the American program; until then that edition starts with the d-pad |

Rally roads: some lines begin with a gap of 50 units, and tables from the menus with about 200 points stay in memory; `tools/road.py` allows for both.

## The camera's shape

Read from the code of the European program 1.02 with the help of [WRC-Recomp's notes](FINDINGS.md); then tried in the running game.

| What | WRC II Extreme | This game |
| --- | --- | --- |
| Where the shape is kept | one number, height / width, that the whole game reads in every picture | width / height (4/3 or 16/9) as fixed numbers in the code, in about ten places, from where it is handed to every camera |
| When a change counts | at once | only when the game hands it on again |
| "A stage is running" | a byte found by its code | the main object has a list of cameras only then |

- Main object, pointer at gp - 32108 (written at `0x100300`): the option "widescreen" is the word at +`0x28`, read by `0x1398b0`; the shape of the race views is the float at +`0xc68`. `0x1214f0` hands that one to the cameras; it runs after a change of the option or of the views.
- A camera keeps its shape at +`0x3d4`. Only two routines set it and compute the rest from it: `0x15fd00` (shape) and `0x15fc30` (shape and angle of view), both with the shape in `f12`. American: `0x1609b0` and `0x1608a0`.
- The list of cameras: address at +`0xc48` of the main object, number at +`0xc60`, 92 bytes an entry, what it is for at +56 (one byte), the camera at +64. 0 is the race (two of them with two players), 2 the map, 3 the speed and the gear. In the menus the number is 0.
- A camera computes the rest again when the byte at +`0x33d` is 0. +`0x354` is +`0x358` divided by the shape.
- So no call inside the game's routines is needed: `patches/race-cameras.patch` writes the window's shape into the cameras of the list once a field. It finds the main object by the code around `0x1214f0`, not by address. In three places
  (`0x121748`, `0x1218d0`, `0x177808`) the game gives 4/3 whatever the option says; a camera with a shape of its own is left alone.
- The displays are drawn with fog, flat and at one depth, those without a texture without a depth test, the map in the window 6,48 to 124,166. Nothing of the scene is drawn like that. So they can be told apart and keep their shape.

## Early builds

A preview of 10 August 2001 and a prototype of 11 January 2002 may become available. They are only searched for symbols and debug data that help to name functions. Nothing from them goes into Git.

## American edition

Needs its own image for every step: route at 60 Hz, `--ntsc`, language, card, packages. Until then the README says that nobody tried it here.
