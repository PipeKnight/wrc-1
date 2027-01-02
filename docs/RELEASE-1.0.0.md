**Happy New Year!**

This is the first public version of my independent port of WRC: World Rally Championship (Evolution Studios, 2001) for Windows, Linux and macOS. It builds the game on your computer from your own PlayStation 2 disc. With it, all the WRC games of the PlayStation 2 stand side by side: [WRC II Extreme](https://github.com/PipeKnight/wrc-2-extreme), [WRC 3](https://github.com/PipeKnight/wrc-3), [WRC 4](https://github.com/PipeKnight/wrc-4) and [WRC: Rally Evolved](https://github.com/PipeKnight/wrc-rally-evolved).

### Start here

You need an image of your own disc as an `.iso` file: the European disc `SCES-50139`. I tested version 1.02. The setup also takes the American disc `SLUS-20419`, but I have no copy and have never started it; if you have one, please tell me how it goes. The Japanese discs are refused for now.

- **Windows x64:** [download the portable EXE](https://github.com/PipeKnight/wrc-1/releases/download/v1.0.0/WRC1-Windows-x64.exe), run it, choose the disc image and then a folder for the game. The Easy Setup ZIP contains the same EXE and the RecompLauncher profile.
- **Linux x64:** run the [AppImage](https://github.com/PipeKnight/wrc-1/releases/download/v1.0.0/WRC1-Linux-x64.AppImage), or extract the tarball and run `WRC1/AppRun`.
- **Apple Silicon, macOS 15+:** open the DMG and copy WRC1 to Applications. The app is signed ad hoc, without Apple's notarization.

Windows downloads its build tools on first use, about 320 MB, and so does Linux if the system lacks them; Linux needs Python 3.9 or later and curl. macOS needs [build tools](https://github.com/PipeKnight/wrc-1/blob/v1.0.0/README.md#download-and-play). The first start builds the game on your computer. That took 8 and 15 minutes on a busy test machine with six compile jobs; with fewer or slower cores it takes longer. Later starts go straight to the game.

### What you get

- **Picture format:** 4:3, 16:9 stretched, or a **wide race camera** that shows more of the road at the sides, up to 32:9, while the speedometer, the map and the other displays keep their shape. It also works in the replay and with two players. Choose it in F1 or in the start window on Windows.
- **Resolution** up to 4x, full screen, VSync and less input lag.
- **Quick saves,** keys you can change, and a layout with the throttle and brake on analog triggers.
- **The left stick steers from the start** with the European version 1.02. The game itself begins with the d-pad; here both work.
- **Everything in one folder.** On Windows you choose it. Deleting the folder removes the game.

### Driving

| | Keyboard | Controller |
| --- | --- | --- |
| Throttle, brake | W and S | Cross and Square |
| Steer | Left and Right, or A and D | Left stick or D-pad |
| Handbrake | Space | Circle or R2 |
| Gear down, gear up (automatic at first: options, control) | Q, E | L1, R1 |
| Change view | C | Triangle |
| Pause | Esc | Start |
| Menu of this program: picture, quick saves, keys, quit | F1 | Hold Select, then press Start |

In the menus the arrow keys move, Enter chooses and C or Backspace goes back. The pause menu ends with "continue race". Under options, control, "controller setup 3" puts the throttle and brake on the right stick. `--controls racing-triggers` puts throttle and brake on the analog triggers, `--controls wheel` is for a wheel with pedals. If the game is slow, choose 1x under F1, or start with `--scale low-spec`.

**Saving:** the game asks what to do with a new memory card, and "retry" is chosen first. Press right for "format", otherwise nothing is saved.

### What I tested

I tested with programs that press the buttons, on Linux, with the European disc. **Nobody has played it by hand yet.**

- **Driving:** three whole stages from the start to the results: Monte Carlo on asphalt, Sweden on snow and Portugal on gravel. In each of the 14 rallies at least one stage was driven for about 30 seconds, also in rain and at night.
- **Two players:** races in split screen with two virtual controllers, as a stage and as a super special, for up to 40 seconds.
- **Saving:** records and a championship after its first stage, loaded again after a restart.
- **Speed:** the game needs 50 pictures a second. On Linux, two slow processor cores and a strong NVIDIA card reached 119 to 135 at 1x, and 95 where the sun may be in view.
- **Windows:** only GitHub's check ran: start window, folder, download of the build tools, the whole setup with a made-up disc and a made-up program. **The game itself has not run on Windows yet.**

### Known limits

- Speed on Windows, on older processors and on weaker graphics cards is not measured.
- Not tried: the game on a Mac or a Steam Deck, AMD and Intel graphics cards, real controllers and wheels, sound and films by ear and eye.
- Not played: a whole championship to its end, languages other than English.
- The game mixes its sound very loudly at the start of a stage. If it is distorted, set "Mix headroom" in F1 to 6 dB.
- With the wide race camera, the blurred road behind the pause menu looks narrower than before.

If something is wrong, please [open an issue](https://github.com/PipeKnight/wrc-1/issues) with your system, your graphics card and the newest file from the `logs` folder whose name starts with the date. Please check it for personal paths first, and do not post disc data.

### Credits

The port is built on [ps2-native-recomp](https://github.com/exoteric33/ps2-native-recomp) by exoteric33, Samir Nuri and others (MIT). [WRC-Recomp](https://github.com/ADHD-TISM/WRC-Recomp) by ADHD-TISM (MIT) is another port of this game, for the American disc on Windows; its notes helped me to understand the game, and my test driver finds the road the way its autopilot does. Thank you! The button layouts come from [SDL_GameControllerDB](https://github.com/mdqinc/SDL_GameControllerDB) (zlib). [All credits and licences](https://github.com/PipeKnight/wrc-1/blob/v1.0.0/README.md#credits).
