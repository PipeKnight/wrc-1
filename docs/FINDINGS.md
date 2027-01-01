# What others found out, and what this port takes from it

Read on 28 December 2026: [ADHD-TISM/WRC-Recomp](https://github.com/ADHD-TISM/WRC-Recomp) at `6648824d58debf8b5a70ec98aee84c9cca651d05` (26 December 2026), MIT: its notes, the parts named
below and its tools. Read again on 31 December 2026 at `d5f953a` (30 December 2026, still MIT); what is new stands under "The changes up to d5f953a". I read the source and ran nothing. It is a recompilation of this game for Windows, for `SLUS-20419` only, with a translator and a runtime of its own in C.
What other sources say about the sister games stands in `docs/FINDINGS.md` of my WRC II Extreme port.

## Which base

**My own stack, as in WRC 3, WRC 4 and WRC II Extreme.** It has Linux and macOS, setup, launcher profile, saves, controllers and all fixes shared by my ports. WRC-Recomp's runtime uses
the Windows interface directly in its window, sound, threads and graphics, and its hooks and lists hold addresses of the American program, so they would have to be found
again for the European disc in either case. After reading it I found no reason for the opposite. What it has ahead of me is knowledge of this game, and that is what I take.

## Taken

| What | From | Form here |
| --- | --- | --- |
| Search for the road: a table of 8 to 64 lines, the middle one is the way | `wrcrecomp/runtime/pad.c`, autopilot | **code**, translated to Python: `tools/road.py`, tests with made-up memory |
| Stage clock behind the car's data: pictures, then the rate; it stops at the finish | the same | **code**, `tools/road.py` and `tools/pilot.py` |
| Car matrix: right, up, forward, position; forward is +z, unlike WRC 3 | the same | finding, in `tools/pilot.py` |
| Stuck cars: back up two seconds with Square, steering the other way | the same | `pilot.py` already did that; its own way kept |
| Route: power-on, card question, title, Single Rally, first stage; between stages | `NOTES.md`, `pad.c` | finding, for step 4 of [FIND-AGAIN](FIND-AGAIN.md); the European disc also asks for a language, so frames will differ |
| 23 constructors behind the data, one block of code linked for other addresses | `regen.sh`, `extra_ee.txt` | finding; the list of addresses checks my scan if an American image comes |
| Kicks before the packet is whole, the wait for P that lets a division finish, flags read exactly four pairs later | `NOTES.md`, `vu.c`, `vu_core.h` | finding: test cases for my runtime. Counted on 29 December 2026: no kick before the packet is whole in the first stage ([STATUS](STATUS.md)) |
| Sum of the voices passes full scale at the start of a stage | `NOTES.md`, `spu2.c` | finding: my runtime already multiplies in 64 bits (`sound-headroom`); to be heard once |
| A movie's sound ring needs an interrupt for each half; a voice clip larger than the free IOP memory must be refused, not fatal; a missing folder on the card answers -4 | `NOTES.md` | finding: things to check when the menus run |
| Row of the depth buffer read back for the sun's flare | `rowcache.c`, `main.c` | finding, used: the hint led to the read (at 160B10 in SCES_501.39); `late-sun.patch` keeps the game's own answer instead of one from a neighbouring row |
| 16:9 is the game's own option; the camera takes 4/3 or 16/9 | `docs/widescreen-plan.md`, `main.c` | finding: used for `patches/race-cameras.patch`, searched by code, not by address |
| Eighteen program images of the second vector unit, their start addresses | `vu_recipe.json` | finding: a list to compare with, American edition only |

## The changes up to d5f953a

| What | Here |
| --- | --- |
| Vector unit 1 has starts that only rain (0748) and night (0010, 0400) use; interpreted, a night picture took 22 to 24 ms there | **finding, used.** `tools/vectors.py` offered all three for the European disc already. Driving one rain and one night stage showed another one that it missed, 0408 in two modules; repaired, see [STATUS](STATUS.md) |
| Which stages these are: Spain 4 in rain; Sweden 5, Italy 5, France 5, Great Britain 4 and 5 at night | finding, for tests. On the European disc I looked at Spain 4 and Sweden 5 |
| Throttle and "select" in the menus are both Cross; the throttle has a binding of its own (hooks at two American addresses). In controller setups 1 and 2 no pedal is on the right stick | finding, used without the hooks. It led to a fault here: the keys W and S pushed only the right stick and did nothing. `patches/key-pedals.patch` gives throttle and brake keys of their own |
| Vulkan: freed pictures are used again instead of making new memory, 11.3 to 3.6 ms a picture at 2x on its author's PC | not taken. My renderer paints into buffers and has no picture targets that come and go; only a debug check makes textures. Read in the source, buffers were not counted |
| The sound fades in and out when the menu opens, and when it runs dry | not looked at yet: whether opening F1 here can be heard as a pop |
| New menu with mouse, window mode "borderless", straight start from the launcher | not taken, my menu and window exist |

## The archive

`WRC/DATA/DVD.DAT` (2.84 GB) with `DVD.BIN` as its table of 14,208 entries, read by the studio's own driver `EVO_OPT4.IRX`, which finds names by a sum over the name in capital letters. **WRC-Recomp has
no reader for it**, only this description; `tools/filetable.py` there belongs to another game. The port does not need one, because the game's driver runs and reads
the archive itself. Rally Evolved has the same pair of files.

Checked on the European disc on 28 December 2026: `DVD.BIN` holds words of 32 bits, little endian: the count (14,678), the constants 31415 and 27183, then for each file its offset in `DVD.DAT` in bytes, its size and the hash of
its name, rising by hash. All files join exactly, without gap or overlap. The session of WRC II Extreme found the joining offsets first; the grouping and the hash come from the driver's own
function `Hash` on this disc: h = (a h + letter) mod (2^31 - 1), a = a b mod (2^31 - 2), letters in capitals, names without a folder. 337 names that stand in the boot program are in the table,
and the contents fit the names I looked at. `tools/archive.py` reads files by name.

## Names of functions

`EVO_OPT4.IRX` on the **retail** disc still has its symbols (167 functions) and debug data: sound of the cars, co-driver, weather, film sound, disc. The preview of 10 August 2001 has the same for its older
driver, and nothing more: its boot program has no symbols, only names of source files in messages (`CarModel.h`, `Engine.h`, `Gearbox.h`, `Chassis.h`, `Body.h`, `Damage.h` and others). It carries the serial
`SCES-50139` with version 1.00; the setup refuses it, because its driver is not at `WRC/IRX/EVO_OPT4.IRX`. The review build that its source dates 11 January 2002 is the **Japanese** version,
not an American one: `SLPS-25099` version 1.00, 60 Hz, 14,207 files in the archive, 23 constructors. Its boot program has no symbols, its driver has them like the retail one. The Japanese game of 14 March 2002 by Spike has the same
serial, and a reissue `SLPM-74406` exists ([PCSX2 wiki](https://wiki.pcsx2.net/World_Rally_Championship), sellers' pages; I found no entry with sums).

An early build of WRC II Extreme (July 2002) has 3,564 named functions. Compared instruction by instruction without addresses (`tools/names.py`), 378 of them stand in this program. Nearly all belong to
the console's library (controllers, settings, loading), one to the game. The studio's own code of the two games is therefore not the same once compiled, and its names help only by comparing
texts or by eye. The list stays outside Git.

Its debug data (DWARF 1, Metrowerks) also describes 452 structures, read with `tools/debug_info.py`. For the stages: race time and stage clock in milliseconds, and the road as one path of 32-byte records, as in WRC 3.
WRC-Recomp found something else in the first game: a table of parallel lines and a clock that counts pictures. So the layouts of the two games differ at least there, and none is carried over without a check.

## Not taken, and why

| Part | Why not |
| --- | --- |
| Models of the hardware: graphics chip (`gs*.c`), vector units (`vu*.c`, `vu_core.h`, `vu0_macro.h`), `vif.c`, `mmi.c`, `spu2.c`, `iop.c`, `sif.c`, `kernel.c`, `mc.c`, `hw.c`, `cdvd.c` | My runtime has its own. Besides, **where they come from cannot be told**: they were copied from the author's earlier projects, the notes compare results with PCSX2 (GPL) and one comment names it as the model for the threads. I found no copied text or foreign copyright line, but I compared nothing with PCSX2's source, so this is no proof either way. Only findings, tried by my own measurements |
| Translator (`recomp_ee.py`, `recomp_iop.py`, `recomp_vu.py`) | Mine does this, and vector programs are compiled from the player's disc |
| `video.c`, films decoded without the video chip and joined to 448 lines | Hooks one address of the American program. The joining is a good idea for later; its tables follow the MPEG-2 standard, but the decoder is not needed here |
| Hooks for the camera, the sun and the fatal error (`main.c`) | Fixed addresses. The ideas are listed above |
| Vulkan and OpenGL drawing, FSR 1, FXAA, texture packs, menu | My renderer and menu exist. FSR (MIT, AMD) and the Vulkan headers (MIT) therefore do not come in either |
| HUD at the edges of wide pictures (`gs_gl.c`, `hud_anchor`) | Bound to its renderer. Read again for the wide camera; the rule here is an own one, from the registers this game sets for its displays |
| Launcher program, texts, icon | Mine exist |
