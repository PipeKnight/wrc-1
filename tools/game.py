"""What the shared scripts need to know about this game."""
TITLE = "WRC: World Rally Championship"
NAME = "WRC1"  # packages, folders and the memory card
PROJECT = "wrc-1"
DATA = "WRC1_DATA"
# Serial of each accepted edition -> video option for the runner. Both editions belong to the port's goal; which one was really tried stands in docs/STATUS.md.
EDITIONS = {"SCES-50139": "--pal", "SLUS-20419": "--ntsc"}
# Other discs of this game: serial -> what it is. The setup refuses them by name. A review build of 2002 carries the Japanese serial and has the
# same driver in the same place, so accepting the Japanese edition one day needs one more way to tell the two apart.
OTHERS = {
    "SLPS-25099": "the Japanese edition or its review build",
    "SLPM-74406": "the Japanese edition (reissue)",
}
# The studio's driver, in this place on both accepted editions. Two early builds carry the European serial too: a preview of August 2001 keeps it
# elsewhere, and a build of WRC II Extreme of July 2002 has other drivers.
NEEDED = "WRC/IRX/EVO_OPT4.IRX"
PROGRAMS = {}  # SHA-256 of each boot program that this port was tested with -> its version. Empty: nothing has been tested yet
# SHA-1 of published whole images -> what they are. Only named in the log: an image with another sum is accepted all the same.
IMAGES = {
    "0bb3d41737bc5465241eb7bb23b5170034c3766f": "SCES-50139 version 1.02, Europe, 2727444480 bytes (redump.org/disc/4607)",
}
# From power-on with a blank card into a race: tests/NAME.route and the frame it ends at. None recorded yet.
ROUTES = {}


def video(program):
    """The runner's video option for a boot program's file name, such as SCES_501.39."""
    return EDITIONS[f"{program[:4]}-{program[5:8]}{program[9:]}".upper()]
