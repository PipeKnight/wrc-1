"""Windows only: the start window of the package, used by messages as a player would with the mouse. No game data.

The real packaging/Launcher.cs and StartWindow.cs are compiled with a stand-in for the tool installer, which brings a made-up python.exe. That writes down what it was
given. The data folder has another name than the game's own, so an installation on this computer is left alone. From tests/windows_folder.py of my WRC II Extreme port (e14a55c)."""
import ctypes
from ctypes import wintypes
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import time
import zipfile

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "tests"), str(ROOT / "tools")]
from test_tools import sectors  # noqa: E402

CSC = Path(os.environ["SystemRoot"]) / "Microsoft.NET/Framework64/v4.0.30319/csc.exe"
NAME = "WRC1StartTest"
REPORT = r"""using System; using System.IO;
class Report {
    static void Main(string[] args) {
        File.WriteAllLines(Environment.GetEnvironmentVariable("TEST_REPORT"), new[] {Environment.GetEnvironmentVariable("WRC1_DATA"), String.Join("|", args)});
    }
}"""
INSTALLER = """param($Dir)
New-Item -ItemType Directory -Force "$Dir/python", "$Dir/cmake/bin" | Out-Null
Copy-Item -LiteralPath $env:TEST_PYTHON "$Dir/python/python.exe"
exit 0
"""
user = ctypes.WinDLL("user32", use_last_error=True)
EACH = ctypes.WINFUNCTYPE(wintypes.BOOL, wintypes.HWND, wintypes.LPARAM)
user.SendMessageTimeoutW.argtypes = [wintypes.HWND, wintypes.UINT, wintypes.WPARAM, ctypes.c_void_p, wintypes.UINT, wintypes.UINT, ctypes.c_void_p]
user.PostMessageW.argtypes = [wintypes.HWND, wintypes.UINT, wintypes.WPARAM, wintypes.LPARAM]
user.GetParent.restype, user.GetParent.argtypes = wintypes.HWND, [wintypes.HWND]
results, started, begin = [], [], time.monotonic()


def check(name, good, seen=""):
    results.append(bool(good))
    print(f"{time.monotonic() - begin:4.0f} s  " + ("ok      " if good else "FAILED  ") + name + ("" if good else f": {seen}"), flush=True)


def text(window):
    value = ctypes.create_unicode_buffer(4000)
    user.SendMessageTimeoutW(window, 0x0D, 4000, value, 2, 5000, None)  # WM_GETTEXT
    return value.value


def kind(window):
    value = ctypes.create_unicode_buffer(200)
    user.GetClassNameW(wintypes.HWND(window), value, 200)
    return value.value


def windows(pid):
    found = []

    def each(window, _):
        owner = wintypes.DWORD()
        user.GetWindowThreadProcessId(wintypes.HWND(window), ctypes.byref(owner))
        if owner.value == pid and user.IsWindowVisible(wintypes.HWND(window)) and ("WindowsForms" in kind(window) or kind(window) == "#32770"):
            found.append(window)
        return True
    user.EnumWindows(EACH(each), 0)
    return found


def parts(window):
    found = []
    user.EnumChildWindows(wintypes.HWND(window), EACH(lambda part, _: found.append(part) or True), 0)
    return found


class Program:
    """The launcher, started as by a double-click, and what it does until it ends."""
    def __init__(self, program, report, *options):
        self.report = report
        report.unlink(missing_ok=True)
        self.out = report.with_suffix(".out")
        with self.out.open("wb") as stream:
            self.process = subprocess.Popen([str(program), *options], cwd=program.parent, stdin=subprocess.DEVNULL, stdout=stream, stderr=subprocess.STDOUT,
                                            env=dict(os.environ, TEST_REPORT=str(report)))
        started.append(self.process)

    def shown(self):
        return [[kind(w), text(w), *(text(p) for p in parts(w))] for w in windows(self.process.pid)]

    def controls(self):
        """The start window's field for the image, its boxes, its buttons by their texts, and its labels."""
        end = time.monotonic() + 60
        while time.monotonic() < end and self.process.poll() is None:
            for window in windows(self.process.pid):
                if "Start the game" in map(text, parts(window)):
                    time.sleep(0.5)
                    every = parts(window)
                    return window, next(p for p in every if "EDIT" in kind(p).upper() and "COMBO" not in kind(user.GetParent(p)).upper()), [p for p in every if "COMBOBOX" in kind(p).upper()], \
                        {text(p): p for p in every if "BUTTON" in kind(p).upper()}, lambda: "\n".join(text(p) for p in every if "STATIC" in kind(p).upper())
            time.sleep(0.1)
        raise SystemExit(f"No start window; exit {self.process.poll()}, windows {self.shown()}\n{self.out.read_text(errors='replace')}")

    def write(self, field, value):
        user.SendMessageTimeoutW(field, 0x0C, 0, ctypes.create_unicode_buffer(str(value)), 2, 5000, None)  # WM_SETTEXT
        time.sleep(0.3)

    def press(self, button):
        user.PostMessageW(button, 0xF5, 0, 0)  # BM_CLICK
        time.sleep(0.3)

    def end(self):
        try:
            code = self.process.wait(60)
        except subprocess.TimeoutExpired:
            raise SystemExit(f"The program waits. Its windows: {self.shown()}\n{self.out.read_text(errors='replace')}")
        data, options = self.report.read_text(encoding="utf-8").splitlines() if self.report.is_file() else ("", "")
        return code, data, options, self.out.read_text(errors="replace")


def picture(window):
    """TEST_WINDOW=FILE.png keeps what the window looks like."""
    if not os.environ.get("TEST_WINDOW"):
        return
    script = ("Add-Type -AssemblyName System.Drawing; Add-Type 'using System; using System.Runtime.InteropServices; public class W { [DllImport(\"user32.dll\")] public static extern bool PrintWindow(IntPtr w, IntPtr d, uint f);"
              " [DllImport(\"user32.dll\")] public static extern bool GetWindowRect(IntPtr w, int[] r); }'; $r = New-Object int[] 4; [void][W]::GetWindowRect([IntPtr]" + str(window) + ", $r);"
              " $b = New-Object Drawing.Bitmap ($r[2]-$r[0]), ($r[3]-$r[1]); $g = [Drawing.Graphics]::FromImage($b); $d = $g.GetHdc(); [void][W]::PrintWindow([IntPtr]" + str(window) + ", $d, 2);"
              " $g.ReleaseHdc($d); $b.Save($env:TEST_WINDOW)")
    subprocess.run(["powershell.exe", "-NoProfile", "-NonInteractive", "-Command", script], stdin=subprocess.DEVNULL, check=False)


def steps(temp, program, report, disc, data):
    run = Program(program, report)
    run.press(run.controls()[3]["Quit"])
    check("closed at the first start, nothing is made", run.process.wait(60) == 0 and not data.exists() and not report.exists())
    run = Program(program, report)
    window, field, boxes, buttons, said = run.controls()
    check("the first start knows no disc image", text(field) == "", text(field))
    check("it has the five settings", len(boxes) == 5 and all(name in said() for name in ("Display", "Resolution", "VSync", "Controls", "Graphics")), (len(boxes), said()))
    check("at first every setting is the one without an option", [text(box) for box in boxes] == ["Window", "As set in the F1 menu", "As set in the F1 menu", "Controller or keyboard", "Automatic"], [text(box) for box in boxes])
    for name, image, answer in (("no image", "", "choose your disc image"), ("an image that is not there", temp / "nothing.iso", "no such file"), ("a file that is no disc image", temp / "support.zip", "not a PlayStation 2 disc image")):
        run.write(field, image)
        run.press(buttons["Start the game"])
        check(f"{name}: the window says so and stays", answer in said() and run.process.poll() is None, said())
    run.write(field, f'"{disc}"')  # as Explorer copies a path
    run.press(buttons["Start the game"])
    code, where, options, out = run.end()
    check("with the disc the setup starts, without other options", code == 0 and where == str(data) and options.endswith(f"--disc|{disc}"), (code, where, options, out))

    run = Program(program, report)
    window, field, boxes, buttons, said = run.controls()
    check("the next start knows the disc image", text(field) == str(disc), text(field))
    for box, entry in zip(boxes, (1, 3, 2, 1, 2)):
        user.SendMessageTimeoutW(box, 0x14E, entry, None, 2, 5000, None)  # CB_SETCURSEL
    picture(window)
    run.press(buttons["Show this window at every start"])
    run.press(buttons["Start the game"])
    chosen = f"--disc|{disc}|--fullscreen|--scale|2|--vsync|off|--controls|racing-triggers|--api|vulkan"
    code, where, options, out = run.end()
    check("the chosen settings reach the game", code == 0 and options.endswith(chosen), (code, options, out))
    check("the program says how the window comes back", "hold Ctrl" in out and "--settings" in out, out)
    code, where, options, out = Program(program, report).end()
    check("switched off, the window stays away and the settings stay", code == 0 and options.endswith(chosen), (code, options, out))

    run = Program(program, report, "--settings")
    window, field, boxes, buttons, said = run.controls()
    check("--settings shows it with the chosen settings", [text(box) for box in boxes] == ["Full screen", "2x", "Off: less delay", "Controller with the triggers as pedals", "Vulkan"], [text(box) for box in boxes])
    before = (data / "start.txt").read_bytes()
    run.press(buttons["Quit"])
    check("closed without a start, nothing changes", run.process.wait(60) == 0 and (data / "start.txt").read_bytes() == before)
    (data / "start.txt").write_text("window = on\nresolution = --scale 64\nnothing known\nsounds = loud\n")
    run = Program(program, report)
    run.press(run.controls()[3]["Start the game"])
    code, where, options, out = run.end()
    check("what a file of another version says and this one does not know is left out", code == 0 and options.endswith(f"--disc|{disc}"), (code, options, out))


def main():
    data = Path(os.environ["LOCALAPPDATA"]) / NAME
    if data.exists():
        raise SystemExit(f"{data} is there already")
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as temp:
        temp = Path(temp).resolve()
        sources = [temp / "Launcher.cs", temp / "StartWindow.cs"]
        for file in sources:
            source = (ROOT / "packaging" / file.name).read_text(encoding="utf-8").replace("@NUMBER@", "1.0.0").replace("@VERSION@", "1.0.0")
            file.write_text(source.replace('"WRC1Recomp"', f'"{NAME}"'), encoding="utf-8")
        if f'"{NAME}"' not in sources[0].read_text(encoding="utf-8"):
            raise SystemExit("The name of the data folder was not replaced")
        (temp / "Report.cs").write_text(REPORT)
        os.environ["TEST_PYTHON"] = str(temp / "made-up.exe")
        with zipfile.ZipFile(temp / "support.zip", "w") as archive:
            archive.writestr("portable.ps1", INSTALLER)
        disc = temp / "my disc [EU].iso"
        disc.write_bytes(b"".join(sectors()))
        subprocess.run([CSC, "/nologo", f"/out:{temp / 'made-up.exe'}", temp / "Report.cs"], check=True)
        subprocess.run([CSC, "/nologo", "/platform:x64", "/r:System.Windows.Forms.dll", "/r:System.Drawing.dll", "/r:System.IO.Compression.dll",
                        "/r:System.IO.Compression.FileSystem.dll", f"/resource:{temp / 'support.zip'},Support", f"/out:{temp / 'Game.exe'}", *sources], check=True)
        try:
            steps(temp, temp / "Game.exe", temp / "report.txt", disc, data)
        finally:
            for process in started:  # one that still waits for an answer
                if process.poll() is None:
                    process.kill()
                    process.wait()
            shutil.rmtree(data, ignore_errors=True)
    if not results or not all(results):
        sys.exit("The start window does not work as it should")


if __name__ == "__main__":
    main()
