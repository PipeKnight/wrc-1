# WRC: World Rally Championship Recomp

An independent port of WRC: World Rally Championship (Evolution Studios, 2001) for PlayStation 2, in Japan WRC〜ワールド・ラリー・チャンピオンシップ〜. It compiles the game on your computer from your own disc and runs it in a window on Windows,
Linux and macOS, like my [WRC II Extreme](https://github.com/PipeKnight/wrc-2-extreme), [WRC 3](https://github.com/PipeKnight/wrc-3), [WRC 4](https://github.com/PipeKnight/wrc-4) and [WRC: Rally Evolved](https://github.com/PipeKnight/wrc-rally-evolved).

Files are on the [Releases](https://github.com/PipeKnight/wrc-1/releases) page; if it is empty, the first version is not out yet. **Nobody has played the port by hand yet;** the table below says what was tested and how.

There is a second good way to play this game on a PC: [WRC-Recomp](https://github.com/ADHD-TISM/WRC-Recomp) by ADHD-TISM runs the American disc on Windows and has extras of its own, such as HD textures, while this port was made with the
European disc and also runs on Linux and macOS. I learned a lot from it, see [Credits](#credits).

No game data is included, and none will be. You need an image of your own disc (`.iso`).

## What works, and what nobody has tested

Everything was tested with programs that press the buttons, on Linux and without a screen, with the European disc.

| | |
| --- | --- |
| Seen working | Three whole stages to the results: asphalt (Monte Carlo), snow (Sweden), gravel (Portugal). A look at each of the 14 rallies, rain, night, the replay, and two players with two virtual controllers. Records and a championship in progress go on after a restart |
| Setup | On Linux from the package with the real disc; the Windows EXE with a made-up disc on GitHub's Windows |
| Speed | The game needs 50 pictures a second. Two slow cores (E-cores of an i5-13500) with a strong NVIDIA card and Vulkan reached 119 to 135 at 1x, and 95 where the sun may be in view, when nothing else ran ([figures](docs/STATUS.md)). **Not measured on Windows** |
| Not tested | the game on a real Windows PC, a Mac or a Steam Deck, AMD and Intel graphics cards, real controllers and wheels, sound by ear, the American disc |
| Not played | a whole championship to its end, languages other than English |

[Status](docs/STATUS.md) names the evidence, [acceptance](docs/ACCEPTANCE.md) what is open.

## Download and play

| System | File | Needed first |
| --- | --- | --- |
| Windows x64 | `WRC1-Windows-x64.exe`, or `WRC1-Easy-Setup-Windows-x64.zip` for RecompLauncher | nothing; the first start downloads the build tools |
| Linux x64 | `WRC1-Linux-x64.AppImage` or `.tar.gz` | Python 3.9 or later and curl; the first start downloads the build tools if the system lacks them |
| macOS 15 or later, Apple Silicon | `WRC1-macOS-arm64.dmg`, or the `.zip` for RecompLauncher | Xcode's command line tools, which bring Clang and Python (3.9 or later), and CMake, Ninja and SDL2, for example `brew install cmake ninja sdl2` |

The game needs a graphics card with Direct3D 12 or Vulkan (on a Mac: Metal). Without one it starts, but the processor has to draw the picture, and that is usually too slow to play.

Start it and choose your disc image. The first start builds the game, which took 8 and 15 minutes on a busy test machine with six compile jobs; with fewer or slower cores it takes longer. Later starts go straight to the game. If something
fails, the newest file in the folder `logs` says why.

## Discs

| Disc | Edition | State |
| --- | --- | --- |
| `SCES-50139` | Europe, seven languages | accepted by its serial; I tested version 1.02 |
| `SLUS-20419` | USA | accepted by its serial, but never started: I have no copy. The game's own control settings stay as they are there (d-pad). Please tell me how it goes |
| `SLPS-25099`, `SLPM-74406` | Japan | the setup names them and refuses them for now |

The setup looks at the serial, not at sums. An image whose sums are unknown is accepted, and the log then says which disc it was: serial, boot
program, version, volume name and sums.

```sh
python3 -B tools/disc.py IMAGE    # describe an image and say whether the setup would take it
python3 -B -m unittest discover -s tests
```

## Where the files go

**The data folder** holds everything of the game: memory card, keys, quick saves, logs, the build tools and the compiled game. Deleting it removes the game. The program says at the start where it is.

When the game is ready, the setup deletes what only it needed. The compiler stays, because the game compiles code that turns up late. If the game has to be compiled again, after an update or because files were damaged,
the Windows program says so and downloads the missing build tools again, about 115 MB. In my other ports about 0.5 GB stay on Windows; this game has not been measured there yet.

- **Windows:** a window asks for the disc image and a few settings: full screen, resolution, VSync, controls, graphics interface. Switched off, it comes back with `--settings` or Ctrl held at the start. The first
  start also asks for the folder, shows the free space of the drive and suggests `WRC1Recomp` beside the program. Files that an earlier build left in `%LOCALAPPDATA%\WRC1Recomp` stay there and go on being used. To move
  the folder, hold Shift while you start the program, or start it with `--move`. A small file `WRC1Recomp.txt` in `%LOCALAPPDATA%` only notes the folder, so that a newer program finds it. `--where` lists where everything is.
- **Linux:** `~/.local/share/WRC1Recomp`. **macOS:** `~/Library/Application Support/WRC1Recomp`. `WRC1_DATA` or `--data-dir` names another folder.
- **RecompLauncher** says itself where the files go.

## Picture

F1, or Select and Start together, opens the menu. **Display settings** there has full screen, the window size, VSync, less input lag and a line with the pictures a second. The choices are kept in `keys.ini`. What the start sets, such as `--vsync` or `--size`, wins over them.

**Picture format** (F1, Display settings, or the start window): **4:3** is the picture as the game has it. **16:9, stretched** pulls the whole picture wide. With the **wide race camera** a race fills a window or screen that is wider than 4:3,
up to 32:9, and shows more of the road, also in the replay and with two players. The speedometer, the map and the other displays keep their shape and stand nearer to the middle; the menus stay 4:3.

The game's own 16:9 picture is in its options under graphics, "widescreen". This port follows the choice with the shape of its window.

## Controls

The game itself starts with the d-pad for steering and digital buttons. With the European version 1.02 this port starts new players with the left stick and analog buttons instead
([game-patches](game-patches)). Everything can be changed in the game under options, control: "controller setup 1" is the d-pad, "controller setup 2" the left stick; "controller setup 3" has the throttle and brake on the right stick.
With setup 2 this port lets left and right on the d-pad steer as well.

On the keyboard W is the throttle, S the brake, A and D or the left and right arrow keys steer, Space is the handbrake, Q and E change gear (automatic at first), C changes the view and Esc pauses. On a controller that is Cross, Square, the left stick or the d-pad, Circle or R2, L1 and R1, Triangle, and Start. In the menus the arrow keys move, Enter chooses
and C or Backspace goes back; W chooses there too, because throttle and choice are the same button of the game. The pause menu ends with "continue race", not with Esc. F1 shows and changes all keys. The throttle has a line of its own there, so another
key for it leaves Enter as it is.

## Documents

- [What has to be found again](docs/FIND-AGAIN.md) for this game, and in what order
- [Findings of others](docs/FINDINGS.md), and what was taken from WRC-Recomp, what not, and why
- [Acceptance](docs/ACCEPTANCE.md): what was checked for a release and what is open

Images, the boot program, generated code, saves and captures stay under `local/`, outside Git.

## Credits

- [WRC-Recomp](https://github.com/ADHD-TISM/WRC-Recomp) by ADHD-TISM, commit `6648824d58debf8b5a70ec98aee84c9cca651d05` of 26 December 2026, under the
  [MIT licence](third_party/wrc-recomp/LICENSE). `tools/road.py`, which finds the road and the stage clock in the game's memory, is translated from its autopilot
  (`wrcrecomp/runtime/pad.c`) to Python and changed as its head says. Its notes supplied most of what [docs/FINDINGS.md](docs/FINDINGS.md) knows about this game,
  among it where the cameras keep their shape (`patches/race-cameras.patch`).
- [ps2-native-recomp](https://github.com/exoteric33/ps2-native-recomp) by exoteric33, Samir Nuri and others (MIT up to 17 December 2026,
  [licence text](patches/LICENSE)): the translator and the runtime, at commit `157e1781de61c1b338986a8f6350024838c048f1`, pinned in `tools/backend.py`. The `upstream-*.patch` files bring later MIT commits by ripsnort, exoteric33,
  Stilgear and AsuraSerph to it; each names its commits. The other patches are shared with my other PS2 ports; `auto-compiling.patch` is from TOCA Race Driver 3 (61414bf) by way of WRC II Extreme,
  `f1-display-settings.patch` from Battle Gear 3, `game-format-wrc2.patch` and `wide-while-driving.patch` from WRC II Extreme (eb6e962),
  `stop-compilers.patch`, `programs-later.patch` and `old-compiler-last.patch` by way of it (5e1c47c), all unchanged.
- [gt4-staticrecomp](https://github.com/AlexWooz/gt4-staticrecomp) by João Alano and the GT4Recomp contributors, commit `fa4ce44e6083b317110bb82a3e63d9c3d023953c`,
  MIT: its scanner found most of the places in `tools/entries.txt`. None of its code is in this repository; `tools/scan_entries.py` is mine and calls it from a copy beside it.
- [SDL_GameControllerDB](https://github.com/mdqinc/SDL_GameControllerDB) at commit `70f82c2cf9390c3f0add552eb36b60d360c4f91d`, unchanged: the button
  layouts of controllers that SDL itself does not know, under the [zlib licence](third_party/gamecontrollerdb/LICENSE).
- The player setup, the packaging, `tools/vectors.py`, `tools/scan_entries.py` and most of `patches/` come from my other PS2 ports, first of all
  [WRC 3](https://github.com/PipeKnight/wrc-3) and Kaido Battle 2; the refusal of a second start from TOCA Race Driver and Battle Gear 3, the choice of the folder and the clean-up after the setup from
  The Fast and the Furious, and the checks of the launcher profile and of the AppImage from Rumble Racing, all by way of WRC II Extreme.

The setup downloads the rest to the player's computer; none of it is in this repository, and each part keeps its own licence: wgpu-native, SDL2 and on Windows the DirectX shader
compiler; as build tools on Windows llvm-mingw, CMake, Ninja and Python, on Linux systems without any the packages listed in `tools/linux-sdk.explicit` from
[conda-forge](https://conda-forge.org), installed with [micromamba](https://github.com/mamba-org/mamba). The AppImage starts with the MIT-licensed
[runtime of the AppImage project](https://github.com/AppImage/type2-runtime).

The icon is the game's official cover. It belongs to its owners and is not covered by the MIT licence ([details](packaging/ICON.md)).
