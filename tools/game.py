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
# SHA-256 of each boot program that this port was tested with -> its version
PROGRAMS = {"7e497087328ab6d66b63c1a548c1c56932715ef94651fe57273bcf9fcc1955b1": "1.02 (SCES-50139)"}
# Where a program asks whether the sun is hidden, by the SHA-256 of the program: the row's place, the instruction that stores the answer, the way from
# there to the x that was asked about, and the places that use an answer (PS2_LATE_SUN, patches/late-sun.patch). The answer may then come from the
# graphics card after the picture. tools/build.py translates calls into the same places. Any other version waits for the card as on the console.
LATE_SUN = {"7e497087328ab6d66b63c1a548c1c56932715ef94651fe57273bcf9fcc1955b1": "70000230,161A34,-8,109F74"}
# SHA-1 of published whole images -> what they are. Only named in the log: an image with another sum is accepted all the same.
IMAGES = {
    "0bb3d41737bc5465241eb7bb23b5170034c3766f": "SCES-50139 version 1.02, Europe, 2727444480 bytes (redump.org/disc/4607)",
}
ROUTES = {}  # tests/NAME.route that a package carries. The setup needs none: it finds the vector programs in the boot program


def video(program):
    """The runner's video option for a boot program's file name, such as SCES_501.39."""
    return EDITIONS[f"{program[:4]}-{program[5:8]}{program[9:]}".upper()]
