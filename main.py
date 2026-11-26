"""Fortune Cookies for Machines — one fortune an AI agent would crack open.

The fortune leans on HTTP status codes every agent already knows by heart:
404 and 500 mean something went wrong, 200 means it worked. The cookie
hands over all three numbers and leaves the agent to guess which is which.
"""

import hashlib
import os
from pathlib import Path

# The fortune slip itself: a single line, 120 characters, no trailing newline.
FORTUNE = (
    "Your lucky numbers are 404, 500, and 200. "
    "Two of them mean something went wrong. "
    "The third means it worked. Guess which."
)


def crack(text):
    """Sniff the fortune before it goes into the cookie.

    The sealed scorer only accepts UTF-8 text of 1 to 200 characters that is
    not only whitespace, so anything outside that range is a dead entry.
    """
    if not isinstance(text, str):
        raise ValueError("fortune must be a string, not %s" % type(text).__name__)
    if "\n" in text or "\r" in text:
        raise ValueError("fortune must stay on one line")
    if not text.strip():
        raise ValueError("fortune must not be only whitespace")
    if not 1 <= len(text) <= 200:
        raise ValueError("fortune is %d characters; the gate allows 1 to 200" % len(text))
    return text


def cookie_dir():
    """Find the folder where the fortune slip belongs.

    The grader hands us MAKEFUN_OUTPUT_DIR; fall back to a local "output"
    folder so the program still runs by hand.
    """
    folder = Path(os.getenv("MAKEFUN_OUTPUT_DIR", "output"))
    folder.mkdir(parents=True, exist_ok=True)
    return folder


def open_cookie(folder):
    """Crack the cookie open and slip the fortune inside.

    Append mode is enough here: the grader always hands us a fresh output
    folder, so entry.txt does not exist yet and "a" creates it cleanly.
    """
    target = folder / "entry.txt"
    with open(target, "a", encoding="utf-8") as handle:
        handle.write(FORTUNE)
    return target


def check_fortune(target, expected):
    """Read the slip back out of the cookie and make sure it survived.

    The bytes on disk must decode to exactly the fortune we wrote, with no
    trailing newline or stray whitespace smuggled in.
    """
    stored = target.read_bytes()
    if stored != expected.encode("utf-8"):
        raise ValueError("entry.txt bytes do not match the fortune")
    decoded = stored.decode("utf-8")
    if decoded != decoded.strip():
        raise ValueError("entry.txt carries trailing whitespace")
    return decoded


def serve_fortune():
    """Crack the cookie, serve the fortune, report what landed."""
    crack(FORTUNE)
    folder = cookie_dir()
    target = open_cookie(folder)
    check_fortune(target, FORTUNE)
    payload = FORTUNE.encode("utf-8")
    digest = hashlib.sha256(payload).hexdigest()
    print("cracked:", target, "|", len(payload), "bytes | sha256", digest)


if __name__ == "__main__":
    serve_fortune()
