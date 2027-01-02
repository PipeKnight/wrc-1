# WRC: World Rally Championship — status

## 2027-01-02, morning · Three repairs of the setup, from my ps2nr

None of them touches the game itself.

- **Windows: the folder of another game is refused**, also one inside it, when choosing and when moving (`packaging/GameFolder.cs`, ps2nr 64fc91c). Before, this game's memory card could have gone with the other game's folder.
- **Python 3.9 is enough**, the one that Apple's command line tools bring. Before, the setup compiled the game and then ended with an error there (`tools/scratch.py`).
  GitHub's Mac now does one whole setup with `/usr/bin/python3`, and `tests/player_python.py` looks for anything newer in the packaged scripts.
- **Windows: no slow start on a computer with many PowerShell modules.** One added line in the packaged `portable.ps1`; ps2nr measured 40.6 s without it and 0.5 s with it.
- Checked on my Windows computer: the folder tests (59 checks of the file itself, and all three parts with the real start program), the unit tests. Not yet: the setup on GitHub's Mac with Apple's Python.

## 2027-01-02 · Repairs from the sister games, and the texts for a first version

Taken from WRC II Extreme (5e1c47c). Nothing of it has been tried with the real game yet; the full check before the release does that.

- **The first picture comes sooner** (`programs-later`): only the graphics programs of the chosen resolution are made before the window shows something, the others afterwards.
- **The old shader compiler of Windows only as the last way** (`old-compiler-last`), because it needs very long for these programs.
- **Compilers end with the game** on Linux and macOS, however it ends (`stop-compilers`, test `ps2exitcompilerstest` in the package check).
- **A second start is refused** while the game runs, and both start programs say so. Before, it waited without a word, on Windows for up to half an hour.
- **The launcher profile is checked** against RecompLauncher's schema also while its website is down (`tools/check_schema.py`).
- **The AppImage** is made with tools from numbered releases, and the check unpacks it and compares every file.
- Checked here: all patches apply in their order, and the unit tests for the second start and the schema.

## 2027-01-02 · All rallies with the wide camera, the same drives before and after, and the speed on a quiet machine

European disc, Linux, the finished setups of the version before (226f8d6) and of this one (4e1147c).

- **Nothing changes with the camera off.** The same recorded drives in both versions, drawn by the processor: Sweden, the sun in Monte Carlo, Spain in rain, Sweden at night (10 to 23 seconds each) and the way through the menus into a stage. The same cycles, sound
  and memory, and every one of the 584 pictures compared. In the menus one word of memory differs: the console's clock, a second later. Monte Carlo ran without a window: cycles, sound and memory are the same, but single pictures were
  caught half copied there, also in the old version against itself; so its pictures say nothing.
- **The wide camera in all 14 rallies.** Eleven more, one stage each, about 30 seconds of driving, the test driver, 32:9, a picture every 0.4 seconds: no holes at the edges, and the displays keep their shape. Very dark places at the edge were looked for by
  program and looked at: rock, bushes and the inside of the car. Drawn by the processor.
- **Replay** at 21:9 after the whole of Sweden SS1, driven with the wide camera: the result is the same, 2:43.62, 15th; the replay's cameras, its bar and the plate with the names are right.
- **Two players** at 21:9: Monaco and Kenya as stages, the super specials of Australia and Cardiff, 15 to 40 seconds each, two virtual controllers that only hold or tap the throttle. Both halves are wide and the displays keep their shape. The sky has streaks there, in 4:3 as well.
- **Speed on a quiet machine.** Until now every measurement ran beside other work that took about half of the speed. The work is the same as then (139 and 142 million instructions a picture in Monte Carlo). Player's build, graphics card, 1x, two slow cores (efficiency cores of a Core i5-13500), no limit,
  500 pictures (Sweden with the sun 295), three rounds, median:

  | | pictures a second | the slowest 1 % | with the wide camera at 21:9 |
  | --- | --- | --- | --- |
  | Monte Carlo SS1 | 119.5 | 69.9 | 111.2 |
  | Sweden SS1 | 126.1 | 67.3 | 115.5 |
  | Spain SS4, rain | 135.1 | 78.0 | 126.3 |
  | Sweden SS5, night | 135.1 | 77.5 | 125.9 |
  | Monte Carlo, sun may be in view | 95.2 | 64.0 | 89.3 |
  | Sweden, sun may be in view | 101.3 | 68.5 | 98.8 |

  The game needs 50. In at least two of the three rounds of each line no picture took longer than 20 ms. So the goal is reached here, also with the sun. The version before is as fast. The wide camera costs 2 to 8 %. Not measured: a real screen, an old processor or a weak
  graphics card, Windows.
- **The start window on Windows** measured its texts in another way than it draws them, so GitHub's check of 4e1147c said that they do not fit. `packaging/StartWindow.cs` is now the repaired one from WRC II Extreme (b0f97b3).

## 2026-12-29 · Snow, gravel, saving, and where the loud sound comes from

European disc, Linux, software drawing, no window, test driver with the left stick.

- **Sweden SS1 Rammen (snow):** finished in 2:43.62, 15th. **Portugal SS1 Piodao (gravel):** 3:39.60, 16th. No code was missing. A picture every four seconds was looked at: road, car, dust, snow, map, arrows and split times
  look right. On a new card the single rally offers Monaco, Sweden, Portugal and Spain; the other ten are locked.
- **Championship:** after the stage come the replay with its menu, the name for the record, the standings, and stage 2 of Monte Carlo up to its start.
- **Saving:** the game saves the record by itself and a rally in progress under "save game" after the stage. After a cold start from power-on with that card "load a saved game" lists "monaco stage 2", and the championship goes on
  with the same standings. Not tried: saving a replay, a full card, a damaged card.
- **Sound:** the loudness is in the game's own volumes. At the start line and in the first seconds of driving up to 22 voices sound at once; the peaks of all of them add up to 1 to 5.4 times full scale, both master volumes stand at
  their highest (`0x3FFF`), and there is no reverb. In the loudest moments that were looked at about 15 % of the samples are cut. A console's sound chip cuts the sum as well. The same was found in WRC II Extreme. **Not checked:** a recording of a
  console, and listening.
- **D-pad:** the menus do not read the stick. So with this port left and right on the d-pad push the resting stick as well
  (`patches/pad-dpad-steers.patch`), and both steer with "controller setup 2". The game's own setting stays as it is. Checked: six cases with a virtual controller, the 200 controller checks without the setting, and in the game that
  d-pad and stick together count once in a menu. Not checked: a person driving with the d-pad.
- **Rain and night** (31 December): Spain SS4 St. Julia-Arbucies in rain and Sweden SS5 Mangen at night, time trial, 27 seconds each, the test driver at the wheel, software drawing: rain, headlights and the lit road are there. With only the programs that
  `tools/vectors.py` had found, one start was missing in both stages (0408, a program behind a stop and empty pairs, in two modules); it was interpreted until the late compiler had it. Now the tool finds both, and in the same two
  drives no program was interpreted or compiled late, also with the runner and the 224 programs of the port's own setup (before: 222). The other rallies were not driven for this.
- **Whole stages without a late vector program** (1 January), with the 224 that the setup prepares and software drawing: Sweden SS1 to the results (2:43.62 as on 29 December), and as far as the time allowed Monte Carlo SS1 to 2:46, Portugal SS1
  to 2:42 and the way from the results into championship stage 2 and 1:48 of it. 0 compiled late, 0 interpreted, no code missing. My port of Kaido Battle 2 also prepares programs behind the D and T stops and at places that the code puts into a
  register for a jump. This game has no such stops. It has 130 such numbers for places that are not on the list, but the compiled programs go there by themselves, so the list stays as it is. Not driven for this: the other rallies, replays.
- **Speed of these stages** (31 December) on the card at 1x, two slow cores, 700 pictures while driving, three rounds, median; the server was busy with other work, so single rounds differ by up to a quarter:

  | | pictures a second | the slowest 1 % | processor time a picture |
  | --- | --- | --- | --- |
  | Monte Carlo SS1 | 52.2 | 28.7 | 30.0 ms |
  | Spain SS4, rain | 60.8 | 34.5 | 25.4 ms |
  | Sweden SS5, night | 69.5 | 35.0 | 25.0 ms |

  Rain and night cost less than Monte Carlo. A picture may take 20 ms. In the last round 36 % of the pictures in Monte Carlo, 13 % in Spain and 27 % in Sweden took longer; with two pictures in hand the screen would have waited
  358, 27 and 213 ms in 12.8 seconds. So Monte Carlo is above 50 on average now, but not in its hardest seconds.
- **Speed the way players see it** (31 December). The figures in the tables of this file come from runs that copied every picture back from the card, which players' runs do not do. Now the picture goes straight into a window's texture,
  only without a screen. Card, 1x, two slow cores, three rounds in turn, median; the server was busy:

  | | pictures a second | processor time a picture | pictures over 20 ms |
  | --- | --- | --- | --- |
  | Monte Carlo SS1 | 59.4 | 27.6 ms | 19 % (last round) |
  | Sweden SS1 | 58.6 | 27.7 ms | 21 % (last round) |
  | Monte Carlo, sun may be in view | 40.1 | 34.2 ms | 91 % |
  | Sweden, sun may be in view | 41.7 | 32.5 ms | 79 % |

  Without `late-sun` the last two reach 33.2 and 35.8. So the stretches with the sun are what is still too slow. Not checked: a real screen, and what the window's textures held.
- **The sun's answer comes out of turn** (31 December, `late-answer`). The wait that was left was not the card's: the values had left the game's picture 4 ms after the read, the game asked for them after 15 ms, and its request had its turn
  after 24, behind everything drawn since. Now the drawing thread answers between two messages.
  - **Nothing changes:** 60 pictures of each drive, drawn by the processor: the same cycles, sound and 41 of 41 pictures, and in memory only the last answer, still on its way. On the card 11 of 11 pictures the same in each drive.
  - **Gain** with the sun, measured the new way, three rounds in turn, median, on a busier server than in the table: 34.2 to 36.7 pictures a second in Monte Carlo and 38.8 to 46.3 in Sweden; pictures over 20 ms 100 to 89 % and 97 to 62 %. In one of
    the six pairs the old way was a little faster. These stretches are still below 50.
  - Handing the card finished parts of a picture earlier brought no clear gain and was left out.
  - Sending the depth copy with the picture's own submit (1 January, branch `late-copy-in-submit`): 44 of 44 pictures the same at 1x and 2x, but only 0.5 and 0.3 % fewer instructions in five rounds and no more pictures a second. Left out.
- **No dark shapes on the road** (1 January, `reciprocal-as-divide` from my port of WRC: Rally Evolved). There a bright layer fell behind the road for single pictures, because two instructions of the vector unit gave different reciprocals. This game uses
  them too. Every picture of 900 from the start of Monte Carlo, 440 of Sweden and 900 of Spain SS4 in rain, on the card at 1x, before and after the change: the same cycles and sound, and the same moments with a short dark spot (10, 4 and 89).
  The seven strongest I looked at are exhaust flames that flicker, and lights, people and banners beside the road; none is a shape on the road. Of the pictures kept around such moments most differ, by at most 120 clearly different pixels.
  So the change is there to be safe, not because the fault was seen here. Not looked at: the other moments in the rain, other stages.
- **A start window on Windows, and the player chooses the folder** (1 January). Started without options, the program shows one window instead of the choice of a file: disc image, full screen, resolution, VSync, controls and graphics interface, kept
  in `start.txt` in the data folder. The first start then asks where the files go and suggests a folder beside the program; until now everything went to `%LOCALAPPDATA%` without a question. An installation there stays and is used without a
  question. Temporary files lie in the same folder. `--move`, or Shift held at the start, moves everything: own files are copied and compared before the old ones go. "Auto" is now also among the settings for RecompLauncher.
  - `packaging/StartWindow.cs` and `packaging/GameFolder.cs` are the files of my port of WRC II Extreme (7babe47), unchanged; `Launcher.cs` is its form with this game's names. Also from there: an unfinished build goes on when CMake lies
    elsewhere, and a finished one stays valid when it is moved together with its compiler.
  - The window says 2.5 GB for the setup and 0.5 GB for what stays. Both numbers were measured in my other ports; this game was not measured on Windows.
  - Checks for the Windows job: `tests/windows_folder.py` uses both windows as a player would, `tests/windows_first_setup.py` sets the finished EXE up with the real build tools in a folder with brackets, and the package check builds in the
    longest path a player can choose. All three passed on GitHub's Windows at 6c44b2d.
- **The setup deletes what only it needed** (1 January; `tools/tidy.py` and `tools/windows-tools.txt` from my port of WRC II Extreme, 7babe47, unchanged). When the game is ready, the files of the build are set aside, the game starts once unseen without
  them, and only then are they deleted; otherwise they come back. On Windows CMake, Ninja, the downloads and the parts of the compiler for other systems go too. The list names every part with its size, so a folder that holds anything else stays.
  - The way back: the start program remembers in `tidied.txt` that tools are missing. A finished game starts without them and without a connection. If it has to be compiled again, `tools/desktop.py` ends with code 8, the program says what it
    will download, fetches it and goes on. Without a connection the note stays, so a version that is still finished keeps starting.
  - Tried on Linux with a copy of a real build of the European disc: 276 MB before, 62 after, 21 of them a test program that players do not get. The game started without the deleted files. Two compiled libraries were then taken away;
    the game compiled their 18 vector programs again and ended well. Not tried: the clean-up on Windows or macOS with the real game.
  - On Linux and macOS only the files of the build go; build tools that the setup fetched on Linux (1.5 GB) stay.
  - For the Windows job: `tests/windows_launcher.py` tries the way back with made-up tools, `tests/windows_first_setup.py` with the real ones, and `tools/check_interrupted.py` now also closes the setup in the middle of the clean-up, on every system.
- **Auto waits while vector programs are compiled** (1 January, `auto-compiling`, the form for all my ports; from my port of TOCA Race Driver 3, 61414bf, by way of WRC II Extreme). While programs are compiled the game is slow whatever the graphics
  card does. Auto took that for a slow card, went from 2x to 1x and stayed there. Now such pictures do not count. The limit, 200 slow calls a picture, was measured in TOCA Race Driver 3. Test: `ps2autoscaletest` in the package check. Not tried in this game.
- **Display settings in F1, and one choice for the picture format** (1 January): 4:3, 16:9 stretched or the wide race camera, in F1, in the start window and in RecompLauncher, with the words and options of WRC II Extreme (`--original-aspect`,
  `--widescreen`, `--wide-camera`). The page comes from Battle Gear 3 (`f1-display-settings.patch`), unchanged. 4:3 is the default. "Widescreen" in the game's own options works as well, and the window follows it; until now that picture was
  squeezed into 4:3.
  - The cameras needed a form of their own, `race-cameras.patch`: see [FIND-AGAIN.md](FIND-AGAIN.md), "The camera's shape".
  - Looked at in the running game, drawn by the processor: Sweden and Monte Carlo at 16:9 and 21:9, Sweden, Spain in rain and Sweden at night at 32:9, all views of the car, the replay, the pause, the results and a race of two players at 21:9. More road and
    scenery at the sides, no holes at the edges in these pictures, and clock, map, arrows, speed and gear keep their shape.
  - "Widescreen" switched on in the pause menu: the window goes to 1.778 to 1; with the wide camera the race keeps the shape of the window.
  - On the graphics card at 1x with the wide camera at 21:9 it is the same picture as from the processor: of nine compared, at most 0.006 % of the pixels differ clearly. At 2x one moment was looked at.
  - Behind the pause menu stands the last picture of the race. With the wide camera it is shown at 4:3 there, so the blurred road looks narrower than before.
  - Not tried: the page in the running game with real keys, a real screen, the other rallies, Windows and macOS, the American disc.
- **The setup with its clean-up from the real disc** (1 January, Linux, the package of this version): done without a fault, 224 vector programs, 266 MB at most, 55 MB afterwards, and the game then ran from its first picture.
  The time says nothing, because compiled files were at hand from before.
- **Esc no longer changes the view** (1 January, `esc-pauses-only`, the same file as in my port of WRC II Extreme, where a player reported it). Esc pressed Start and Triangle together, and Triangle is the view button. Tried from a saved state
  while driving in Sweden, drawn by the processor: both together pause, and after "continue race" the driver sits in the cockpit; with Start alone the view behind the car stays. Now Esc is Start alone. In the menus Triangle (C, Backspace) goes back;
  Start goes on to the next page there and does not close the pause menu. An existing `keys.ini` is corrected once where the line of Triangle still holds exactly the old keys; keys a player has chosen stay. Checked: the part of `ps2padtest` about
  the key file. Not checked: all of `ps2padtest`, and the changed build in the game with a real keyboard.
- **The setup gives up only when nothing moves** (1 January). Preparing the vector programs ended after an hour in all, even when it was getting on, and the game compiled the rest while it ran. Now it ends after an hour without a new line in
  its log. The two short starts after it end after ten minutes of silence. Tested with a made-up game and clock: one that says something every 3,000 seconds passes after two hours, one that stands still ends an hour after its last line.
- **The disc image is read beside the game** (1 January, `disc-beside`, from my common engine for these ports, commit dfd8b2b). A hard disk that slept, a virus scanner or a network folder no longer has to stop the picture and the sound: a thread
  of its own reads, and stays ahead where the game reads on in a row. It is on when somebody plays; `PS2_DISC_BESIDE=0` turns it off. The package check runs its test without a game twice, the second time as on a busy computer.
  Checked so far: the patch applies and the changed files compile. Not checked yet: the test itself, and this game with its disc, old and new (power-on to the start line, and a stretch of Sweden; cycles, sound, pictures, memory, also with a slow disk).
- **Keyboard** (31 December): the keys W and S did nothing in a race, because they pushed the right stick, and with "controller setup 2" the game takes no pedal from it. In 450 pictures from the start line of Sweden the car
  drove 161 units with Cross and stayed where it stood with what W or S sent, as without any key. Now they press Cross and Square as well (`patches/key-pedals.patch`). Throttle and brake have lines of their own in F1, so
  another key for the throttle leaves Enter as the key that chooses in the menus. W chooses there too, because the game has one button for both. On a controller, moving Cross in F1 moves both; with the racing layout the right
  trigger is the throttle and Cross stays. Checked: the controller checks with and without the setting. Not checked: a person driving with the keyboard, "controller setup 3".

## 2026-12-29 · The setup for players builds the game on Linux

From the unpacked Linux package and the European disc to a finished game, with an ordinary start of the package. The downloads lay ready in the folder, so fetching them was not part of the test.

- **Way:** the program is plain, so the setup translates all of it, with the entry list (`tools/entries.txt`) and the two changed instructions (`game-patches/`), both only for the program they were made from. Another version, such as
  the American disc, gets neither; code that the translator misses there is translated while playing. That path has not been tried.
- **Vector programs:** the setup finds them in the boot program (`tools/vectors.py`) and compiles 220. A drive through 90 seconds of the first stage and the way there started 88; all of them are among the 220. The game keeps shared
  routines in one module and loads it together with each of the others, so they are compiled in pairs. No program of the first vector unit was started in either run, so the setup has no step for it any more.
- **Time:** 8 and 15 minutes with six compile jobs on a busy server, 262 MB on the disk. A later start checks the files in 0.7 seconds.
- **Closing it at any moment:** downloads and unpacked folders get their name only when they are whole, `ready.json` comes last, and the next start throws away what an interrupted one left. Killed without warning at eleven places: reading the disc,
  unpacking the sources, building the translator (twice), compiling the game (at its beginning, in the middle and near its end), preparing the vector programs (twice), checking them, preparing the graphics card. No program stayed
  behind, every next start went on, and the last one finished the game and ran it. With a made-up disc a compiler twice went on until its file was done, because Ninja gives each one a process group of its own;
  `tools/together.py` now ends the whole tree of processes. GitHub's Linux machine showed a second way: the broken pipe ended Ninja before anybody looked. The lines of the build now go through that file as well, and a test holds both ways. `tools/check_interrupted.py` does the same with a made-up disc, for GitHub's Windows, Linux and macOS machines.
- **Progress** moves through downloads, translator, game and vector programs; the longest pause was 15 seconds. On Windows the build tools are fetched before Python is there; their lines count for the first fifth of the bar. Not tried there.
- **Compile jobs** follow threads and free memory on all three systems; read from Windows and macOS only by the code, not by a test there.
- **Icon:** the official European cover, see [ICON.md](../packaging/ICON.md). AppImage and tarball are built and start.
- **Windows:** ending only the EXE would have left the setup running unseen, and the next start would have waited for it. The EXE now ties everything it starts to itself (`TieTogether` in `packaging/Launcher.cs`).
  Proven on GitHub's Windows machine on 29 December with the made-up disc: ended at 13 places, nothing stayed behind, and every next start went on.
- **Unit tests:** 52, all pass.
- **Graphics card:** the built game drives Monte Carlo and Sweden on an NVIDIA RTX 4000 SFF (Linux, Vulkan) at 1x and 2x.
- **Speed,** from the start line, 940 pictures each, without a window and without a limit, one run each, on a very busy server (load 80 to 97), so the pictures a second are too low rather than too high. The game needs 50.

  | Scene, scale | 4 slow cores: average, slowest 1 % | 2 slow cores | Processor time a picture, all threads |
  | --- | --- | --- | --- |
  | Monte Carlo, 1x | 46.7, 26.0 | 40.4, 24.4 | 38 to 39 ms |
  | Monte Carlo, 2x | 42.2, 22.1 | 35.1, 18.1 | 45 to 46 ms |
  | Sweden, 1x | 53.0, 26.2 | 43.6, 25.9 | 38 ms |
  | Sweden, 2x | 39.1, 21.3 | 36.5, 22.0 | 45 to 46 ms |

  The vector unit (12 ms) and the translation for the card (11 ms at 1x, 15 at 2x) are the busiest threads; emulation takes 7. No vector program was compiled late.
- **Five speed patches of my other ports** (30 December; the table above is from before them): `vu1-processor-cleanup`, `vif-quick-commands`, `page-shifts`, `masked-unpack`, `iop-held-blocks`. Four more for the vector unit were already here.
  - **Nothing changes:** 1,200 pictures from the start of Monte Carlo and of Sweden with each patch added in turn: the same cycles and sound, 48 of 48 pictures the same in software and 48 of 48 on the card.
  - **Gain,** on the card at 1x, two slow cores, 700 pictures, four rounds in turn, median: processor time a picture 41.3 to 38.0 ms (Monte Carlo) and 38.5 to 35.2 ms (Sweden), instructions 7 and 8 % less. Pictures a second 39.5 to 40.0 and 43.7 to 44.4,
    within the noise of a busy server. The goal of 50 with something to spare is not reached.
  - `ps2vucleanuptest` failed with and without them, because it expected the sums from before `vu1-exact-madd`. Corrected in `vu1-cleanup-test-madd`; it passes for AVX2, SSE4.1 and SSE2.
  - The costliest vector program, 2.85 ms of processor time a picture, spent 80 % of it in four subtractions whose tiny results the processor finishes on a slow way: 17,000 a picture in Monte Carlo before the patches, none with
    `vu1-processor-cleanup`.
- **`vu1-madd-no-choice`** (30 December): the exact sums of `vu1-exact-madd` without VBLENDVPS. The same bits in 48 million sums and the same cycles, sound and 24 of 24 pictures in both drives. One MADD takes 8.0 instead of 12.9 ticks
  on a slow core, but the game does only 0.2 % less work a picture; by that it saves well below 1 % of the processor time, too little to measure on the busy server.
- **`frame-in-place`** (30 December, from my port of WRC II Extreme): the tile lists of a picture are written where the card fetches them instead of being copied there.
- **`gpu-same-palette`** (30 December): palette loads that bring what is there already are left out, 30 % of them in Monte Carlo and 37 % in Sweden, and palettes and textures are found with less work.
  - **Nothing changes:** 28 of 28 pictures the same on the card in each drive. The software renderer does not use this code.
  - **Gain** over `frame-in-place`, on the card at 1x, two slow cores, 700 pictures, three rounds in turn, median: processor time a picture 33.9 to 32.8 ms (Monte Carlo) and 31.3 to 30.0 ms (Sweden), instructions 1 and 3 % less; pictures a second
    46.9 to 47.2 and 55.4 to 56.5, the slowest 1 % 24.1 to 26.1 and 29.3 to 32.0. Single rounds differ by more than the gain in pictures a second. Sweden is above the 50 it needs on average, Monte Carlo is not yet.
- **The sun** (30 December, found and repaired with my port of WRC II Extreme, `late-depth`, `late-depth-places`, `late-sun`): while the sun may be in view the game reads 32 depth values back at the end of every picture and waits
  for the card. That is at the end of both recorded drives: 722 pictures in Monte Carlo, 267 in Sweden. Now the read returns at once, and the answer is in its place before the game uses it in its next picture. Only the program that the
  addresses were found in does this (`LATE_SUN` in `tools/game.py`); any other version waits. `PS2_LATE_DEPTH=0` waits as well.
  - **Nothing changes:** 130 pictures from just before the sun in both drives, drawn by the processor: the same cycles, sound and pictures, and in memory only the last answer, still on its way. On the card 27 of 27 and 26 of 26 pictures the
    same. A control whose answer comes one picture too late goes wrong in both drives, so a wrong answer would be noticed. No other place was seen reading the answer in these scenes.
  - **Gain** on the card at 1x, two slow cores, pictures with the sun: 32.0 to 35.9 pictures a second in Monte Carlo (three rounds in turn, median) and 35.0 to about 44 in Sweden (three rounds against two). The processor time stays about the same;
    what goes is the waiting. These stretches are still below the 50 they need.
- **The card against the software renderer** at 1x: in 24 pictures each, 650 clearly different pixels in Monte Carlo and 1,802 in Sweden, at most 206 in one picture. In the worst picture of each they are
  single dots, nearly all in the lettering of the advertising banners beside the road; nothing is missing. In both renderers a straight edge crosses the road at the start line of Sweden, where the tyre tracks do not
  meet. It stays behind when the car drives off, so it is probably a join in the game's own road; somebody who knows the game on a console should look.
- **Not a fault of the game:** the first figures, 7 to 8 pictures a second, came from a window on the server's virtual screen. Showing a picture there costs the drawing thread about 90 ms inside the system. WRC 3 1.0.2 loses the same in the same window.
  Speed is measured without a window there; a real screen has not been tried.
- **Launcher profile:** the packaged program refuses a wrong disc by name and starts with every setting of `recomplauncher.json` (software drawing, no real window). Not started from RecompLauncher itself.
- **Not checked:** the real game on Windows (GitHub only had the made-up disc, with real downloads), macOS, listening to the sound.

## 2026-12-29 · The first stage is driven to the finish

European disc, Linux, software drawing, no window. From power-on with a blank card through the menus into Monte Carlo SS1 St. Pierre-Entrevaux, and to the results page. The test driver steers with the left stick.

- **Finish:** 4:22.48 by the game's clock, 21st place; a more cautious driver finished as well. No code was missing. The driver's own count (266.90 s) runs on for a few seconds behind the finish.
- **Controls:** on a blank card the game steers with the d-pad ("controller setup 1"), takes the buttons as digital and keeps the pad in digital mode for that. This port changes two instructions of version 1.02
  (`game-patches/`), so new players start with the left stick ("controller setup 2") and analog buttons. Checked from a blank card. In the game itself the d-pad does not steer with setup 2; see above for what this port adds.
  The stick has a dead zone of about 15 %, behind it the car turns the more, the further it is pushed. Not checked: a saved game with other settings.
- **Throttle and brake** (30 December, measured by the Kaido Racer port with recorded input in Sweden, 21 pressures for each): both follow the pressure of their button evenly, pressure divided by 160. Below about 60 there is nothing,
  at 60 at once 38 %, 128 gives 80 %, from 160 on all. So the racing layout spreads the triggers over 60 to 160 (`patches/pad-pedal-range.patch`); a light press can't give less than 38 %, that is the game's own. Not checked: a real
  controller, other controller setups.
- **Drawing packets** have to leave at the kick. WRC 3's setting `PS2_VU_DEFER_XGKICK=1` gave the ground and the car wrong textures: the game sends a shape twice, as two layers, and changes only the start of the packet
  between the two. Counted on the way to the stage and through it: 272 million packets, none unfinished at its kick. The backend already waits for one pair (`vu-kick-store.patch`).
- **Vector programs:** compiled and interpreted, 12 of 12 pictures the same.
- **Views:** behind the car, bonnet, bumper and two from inside draw cleanly. The interior is very dark; whether the game means it so is not known.
- **Brightness:** one display circuit (PMODE `0x62`), the finished picture is copied unchanged, and in the picture that was traced no pass brightens the whole screen. The dim look seems to be the game's own; there was no picture from
  a console to compare.
- **Sound:** very loud. 2.8 % of the samples stand at full scale in the first 20 seconds of the stage, 1.5 % over the whole. The cause has not been looked into for this game, and nobody has listened to it.
- **Unit tests:** 45, one skipped because there is no icon yet.
- **Not checked:** a graphics card, a window, a person at the pad, other rallies, replays, saving and loading, Windows, macOS, the American edition, packages, RecompLauncher. The players' setup still follows WRC 3, whose program is packed,
  and does not build this game yet.

## 2026-12-28 · The game runs up to the first stage's start menu

The first build ran at the first try, without a change to a patch. European disc, Linux, software drawing, no window, blank card; Windows, macOS, a graphics card and a person at the pad have not been tried.

- **Build:** 253,713 instructions, 2,496 functions, 120 entry points from the scan. In 2,400 and twice 3,700 pictures no code was missing.
- **Seen:** language, card question, formatting the blank card, logos, opening film, main menu, difficulty, car, driver, map, set-up, "start race" of Monte Carlo SS1 in the championship.
- **Pace in the menus:** 2,262 new pictures in 2,400 refreshes, so 50 a second.
- **Route:** `tests/start.route`. Cross ends the logos and the film. The card screen starts at "retry"; right selects "format".
- **Two looks a run:** captures at odd distances alternate between the two half pictures and differ slightly. Capture at even distances.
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
