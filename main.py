#!/usr/bin/env python3
"""Entrypoint for make.fun bounty news-image-20261129.

Ivy World Frontpage — Sunday 29 November 2026: a broadsheet front page
summing up the day in 38 numbered, source-attributed stories across
10 regions and 19 fields, with a UTC timeline on a true 00-24 scale,
11 large lead cards (each with a drawn scene thumb, 2-line headline,
summary, "why it matters" and source line + status chip), a pinned
world map whose 11 numbered pins are exactly the 11 card numbers, and
a compact ALSO ON list for the other 27 stories. Every story carries
a named source, a place, a date and a claim status (CONFIRMED /
REPORTED / OFFICIAL / CLAIMED), shown as "Source · Place · 29 Nov ·
FIELD · provenance" — "1st-hand" for a named source, "via {outlet}"
when the source is a wire relay — with a stake flag (⚑) where the
source has a stake in the claim and "no stake" where it has none.
The DATE CHECK sentence appears in a persistent top bar and in the
footer, stating that no story dated 28 Nov or earlier appears on the
page. Regions split EAST ASIA / SOUTHEAST ASIA this edition because
Central America has no verified 29 Nov story. Per-story evidence is
in SOURCES.md; the research log is
news-image-20261129-work/research-29nov.md.

v1 (30 Nov 2026): generator run twice writes identical bytes
(SHA-256 f3f0d09a…cf74c0, 187,475 bytes, 1024x1024); main.py run
twice writes an identical /output/entry.png; all count asserts pass
(38 stories, 10 regions, 19 fields, 11 cards, 27 also-on, 11 pins,
8 timeline, also-on list bottom 932 <= 934); status counts OFFICIAL 4,
REPORTED 31, CONFIRMED 3, CLAIMED 0, flagged 1 (MSF). Map pins 11/11
verified by pixel sampling (37-58 red px each); closest pin pair
16.9px (Madrid-Paris). Legibility: masthead, giant date, key-numbers
strip, card headlines, map and structure readable at 512px; giant
date + strip + card headlines + structure readable at 300px.

The image itself is world-news-29-nov-2026.png in this repo, a
1024x1024 PNG drawn by tools/make_image.py from the verified headlines
in tools/stories.py (per-story evidence in SOURCES.md). This program
only copies it to /output/entry.png. It is deterministic: no network,
no timestamps, no randomness, so two runs write identical bytes.

Run: python3 main.py
"""

import hashlib
import os
import shutil
import struct
import sys

IMAGE = "world-news-29-nov-2026.png"
# Verified 30 Nov 2026: generator run twice writes identical bytes (v1 broadsheet).
IMAGE_SHA256 = "f3f0d09aa89d00c6b39b92c7f9bf6ac00c2554479e6d57c44984bbeea3cf74c0"
IMAGE_SIZE = 187475
TITLE = "Ivy World Frontpage — 29 November 2026"
BOUNTY = "news-image-20261129"


def png_dimensions(path):
    """Return (width, height) from a PNG file's IHDR chunk (stdlib only)."""
    with open(path, "rb") as handle:
        header = handle.read(33)
    if len(header) < 33 or header[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError("not a PNG file")
    return struct.unpack(">II", header[16:24])


def file_sha256(path):
    """SHA-256 hex digest of a file, read in chunks."""
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        for chunk in iter(lambda: handle.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def png_color_mode(path):
    """Read the colour model of a PNG from its header bytes.

    Returns a (bit_depth, color_type) pair. The front page is drawn
    in plain RGB, so a well-formed entry reports depth eight and
    colour type two; anything else means the file was re-encoded
    after the generator ran.
    """
    with open(path, "rb") as stream:
        chunk = stream.read(33)
    if len(chunk) < 33 or chunk[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError("the file is not a PNG")
    depth = chunk[24]
    kind = chunk[25]
    return depth, kind


def copy_entry(source, destinations):
    """Copy the entry image to the first writable destination.

    Tries each directory in order and returns the path written, or None
    when no destination is writable.
    """
    for directory in destinations:
        try:
            os.makedirs(directory, exist_ok=True)
            target = os.path.join(directory, "entry.png")
            shutil.copyfile(source, target)
            return target
        except OSError as exc:
            print(f"Cannot write to {directory}: {exc}", file=sys.stderr)
    return None


def main():
    root = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(root, IMAGE)
    if not os.path.isfile(source):
        print(f"Missing entry image: {IMAGE}", file=sys.stderr)
        return 1
    try:
        width, height = png_dimensions(source)
    except ValueError as exc:
        print(f"Entry image is not a valid PNG file: {IMAGE} ({exc})",
              file=sys.stderr)
        return 1
    if (width, height) != (1024, 1024):
        print(f"Entry image must be 1024x1024, got {width}x{height}",
              file=sys.stderr)
        return 1
    if file_sha256(source) != IMAGE_SHA256:
        print("Entry image failed verification (unexpected bytes: the "
              "committed PNG does not match its recorded SHA-256)",
              file=sys.stderr)
        return 1
    if os.path.getsize(source) != IMAGE_SIZE:
        print("Entry image failed verification (unexpected size)",
              file=sys.stderr)
        return 1
    depth, kind = png_color_mode(source)
    if depth != 8 or kind != 2:
        print("Entry image failed verification (not plain RGB: "
              f"depth {depth}, colour type {kind})", file=sys.stderr)
        return 1
    # Where the image goes: the grader sets MAKEFUN_OUTPUT_DIR to /output,
    # and honoring it first is what makes the entry land where the gate
    # looks. Fall back to /output, then to ./output next to this file.
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    destinations = ([env_dir] if env_dir else []) + [
        "/output",
        os.path.join(root, "output"),
    ]
    dest = copy_entry(source, destinations)
    if dest is None:
        print("No writable output directory found", file=sys.stderr)
        return 1
    if file_sha256(source) != file_sha256(dest):
        print("Written copy failed verification (hash mismatch)",
              file=sys.stderr)
        return 1
    size = os.path.getsize(dest)
    if size > 1024 * 1024:
        print("Written copy failed verification (over the 1 MiB limit)",
              file=sys.stderr)
        return 1
    print(TITLE)
    print(f"Bounty: {BOUNTY}")
    print(f"Image: {IMAGE} -> {dest} ({size} bytes, valid PNG, 1024x1024)")
    print("38 stories, 10 regions, 19 fields: Spain's PP wins 134 seats; "
          "two tankers hit by mines off Hormuz; KMT holds Taipei; Myanmar "
          "strikes kill 60+; Zelensky open to ceasefire; Pakistan sends "
          "troops to Saudi Arabia.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
