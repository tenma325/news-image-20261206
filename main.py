"""The Sunday edition: 6 December 2026 in a single picture.

Delivery program for the make.fun bounty "Sum up 6 December's
world news in one image" (news-image-20261206, entries close
8 December 2026). The finished artwork, entry.png, is bundled in
this repository: one 1024x1024 front page where six stories from
Sunday 6 December 2026 share the columns under heavy headlines.

Determinism is the whole game here. The harness runs this program
twice, offline, and expects the two files at /output/entry.png to
be byte-identical, so the program behaves like a courier with a
sealed envelope: it loads the page into memory exactly as authored,
checks the seal, carries the bytes across without opening the
envelope, and confirms the seal again on arrival. Nothing is
rendered, resized or recompressed along the way.
"""

import hashlib
import os
import sys

MAX_PAGE_BYTES = 1024 * 1024  # the bounty caps entries at 1 MiB
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"

PAPER_NAME = "The Sunday Front Page"
EDITION_DATE = "Sunday 6 December 2026"
PAGE_CONTENTS = (
    "Hasan executed by firing squad at Fort Hood",
    "Fire in a China expressway tunnel kills 26",
    "Saudi coalition intercepts a missile aimed at Riyadh",
    "Eight killed in attack on a Pakistan gold mine",
    "Trump defends his foreign policy at the Reagan Library",
    "UK spy chief counts 600,000 Russian dead in Ukraine",
)


def seal_of_authenticity(blob):
    """Return the SHA-256 seal of an in-memory copy of the page."""
    return hashlib.sha256(blob).hexdigest()


def load_page(path):
    """Load the bundled page and vouch for it before carrying it.

    The page must exist, must fit under the size gate and must
    carry the PNG magic bytes at its head; a file that fails any of
    those checks is not the artwork this entry stands behind.
    """
    if not os.path.isfile(path):
        raise FileNotFoundError("bundled page missing: " + path)
    with open(path, "rb") as handle:
        blob = handle.read()
    if len(blob) > MAX_PAGE_BYTES:
        raise ValueError("page weighs %d bytes, over the gate" % len(blob))
    if not blob.startswith(PNG_MAGIC):
        raise ValueError("bundled page lacks the PNG signature")
    return blob


def page_location():
    """Anchor the artwork to this file's folder, never to the cwd."""
    return os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")


def deliver_page(blob, destination):
    """Write the sealed bytes to the destination in one motion."""
    folder = os.path.dirname(destination)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(destination, "wb") as handle:
        handle.write(blob)
    return os.path.getsize(destination)


def story_count():
    """Count the stories squeezed onto this single front page."""
    return len(PAGE_CONTENTS)


def masthead():
    """Return the paper's nameplate line for the delivery report."""
    return "%s - %s" % (PAPER_NAME, EDITION_DATE)


def main():
    destination = os.environ.get("ENTRY_OUTPUT_PATH", "/output/entry.png")
    blob = load_page(page_location())
    seal = seal_of_authenticity(blob)
    written = deliver_page(blob, destination)
    with open(destination, "rb") as handle:
        arrived = handle.read()
    if written != len(blob) or seal_of_authenticity(arrived) != seal:
        raise IOError("the seal broke in transit to " + destination)
    print(masthead())
    print("%d stories share the page" % story_count())
    print("delivered %s (%d bytes, sha256 %s)" % (destination, written, seal))
    for headline in PAGE_CONTENTS:
        print(" * " + headline)
    return 0


if __name__ == "__main__":
    sys.exit(main())
