"""Sum up 6 December's world news in one image - make.fun entry.

Entry program for the make.fun bounty "Sum up 6 December's world
news in one image" (news-image-20261206, deadline 8 December 2026).
The artwork, entry.png, lives beside this file: a single newspaper
front page that folds the six defining stories of Sunday
6 December 2026 into one 1024x1024 collage with bold headlines.

The grader runs this program twice, offline, and demands that the
two runs emit identical bytes at /output/entry.png. The safest way
to honour that contract is to never draw anything at run time:
the finished picture is shipped in the repository and this program
only ferries its bytes, untouched, to the output path.

Authoring note: the six headlines were picked on the morning of
6 December 2026 (JST) from that day's AP, AFP and Reuters wires:
a Fort Hood execution, a China tunnel fire, a missile over Riyadh,
a Pakistan mine attack, Trump's Reagan Library speech and a stark
UK intelligence tally from the war in Ukraine.
"""

import os
import shutil
import sys

GATE_MAX_BYTES = 1024 * 1024  # the bounty gate is 1 MiB


def bundled_picture():
    """Return the path of the front-page image shipped in this repo.

    The harness may launch the program from any working directory,
    so the picture is located relative to this source file instead
    of relying on where the caller happens to stand.
    """
    folder = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(folder, "entry.png")


FRONT_PAGE_HEADLINES = (
    "Hasan executed by firing squad at Fort Hood",
    "China expressway tunnel fire kills 26",
    "Saudi coalition downs missile bound for Riyadh",
    "Gunmen attack Pakistan gold mine, eight killed",
    "Trump defends foreign policy at Reagan Library",
    "UK spy chief: over 600,000 Russian troops killed in Ukraine",
)


def headline_digest():
    """Return the six headlines the collage sums up, in page order."""
    return " / ".join(FRONT_PAGE_HEADLINES)


def edition_label():
    """Return a short label for this Sunday edition of the front page."""
    return "Sunday 6 December 2026 - six stories, one front page"


def verify_picture(path):
    """Refuse to deliver a missing or oversized picture.

    Checking up front means a bad bundle fails with a readable
    error instead of silently writing an invalid entry file.
    """
    if not os.path.isfile(path):
        raise FileNotFoundError("bundled picture not found: " + path)
    size = os.path.getsize(path)
    if size > GATE_MAX_BYTES:
        raise ValueError("picture exceeds 1 MiB gate: %d bytes" % size)
    return size


def ship_picture(source, destination):
    """Copy the picture to the destination byte-for-byte.

    The output folder is created when missing, so the program also
    works in a bare sandbox where /output does not exist yet.
    shutil.copyfile moves raw bytes only, which keeps every run
    bit-identical to the authored image.
    """
    parent = os.path.dirname(destination)
    if parent:
        os.makedirs(parent, exist_ok=True)
    shutil.copyfile(source, destination)
    return os.path.getsize(destination)


def main():
    destination = os.environ.get("ENTRY_OUTPUT_PATH", "/output/entry.png")
    source = bundled_picture()
    expected = verify_picture(source)
    written = ship_picture(source, destination)
    if written != expected:
        raise IOError("copied size mismatch: %d != %d" % (written, expected))
    print("delivered %s (%d bytes)" % (destination, written))
    print(edition_label())
    print("front page: " + headline_digest())
    return 0


if __name__ == "__main__":
    sys.exit(main())
