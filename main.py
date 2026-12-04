#!/usr/bin/env python3
# Es Krim Rasa Kemarin — cerita pendek untuk animasi (<=1000 karakter)
"""Cerita Pendek Terbaik untuk Animasi AI — make.fun bounty entry.

Program (harness program/v1): writes one original Indonesian short story
to /output/entry.txt. The sealed gate requires UTF-8 text of 1 to 1000
characters, not only white space; this program validates that before
writing and exits non-zero if the story ever breaks the gate.

Run:  python3 main.py            (writes /output/entry.txt)
       OUTPUT_PATH=out.txt python3 main.py   (local test override)
"""

import os
import sys

STORY = """Es Krim Rasa Kemarin

Setiap sore, gerobak Kakek Darman berhenti di ujung Gang Melati. Es krimnya aneh: tak ada cokelat, tak ada stroberi. Yang ada hanya rasa-rasa kemarin—rasa hujan pertama, rasa pulang sekolah, rasa tawa ibu.

Nara, delapan tahun, menabung tiga minggu untuk satu sendok. "Aku mau rasa ibu," katanya pelan. Ibunya pergi setahun lalu, dan Nara hampir lupa suara tawanya.

Kakek Darman mengaduk es di dalam gerobak, lama sekali. Tangannya bergetar. "Rasa itu habis, Nak."

Nara menunduk, mengembalikan recehnya.

Lalu kakek itu membuka laci kecil di bawah gerobak—laci yang tak pernah dibuka siapa pun—dan mengeluarkan satu sendok es berwarna biru pucat.

"Yang ini simpanan terakhir. Untukmu."

Nara menjilatnya. Dingin. Manis. Dan tiba-tiba ia mendengar ibunya tertawa dari dapur, memanggil namanya.

"Jangan menangis," kata kakek itu. "Aku sudah menunggumu tiga minggu, Cucuku."

Malam itu, untuk pertama kalinya, gerobak Kakek Darman pulang dalam keadaan kosong."""

MAX_CHARS = 1000


def main() -> int:
    # Gate checks, mirroring the sealed scorer: UTF-8, 1-1000 chars, not blank.
    try:
        STORY.encode("utf-8")
    except UnicodeEncodeError as exc:
        print(f"FAIL: story is not valid UTF-8: {exc}", file=sys.stderr)
        return 1
    if not STORY.strip():
        print("FAIL: story is only white space", file=sys.stderr)
        return 1
    if len(STORY) > MAX_CHARS:
        print(f"FAIL: story is {len(STORY)} chars, over the {MAX_CHARS} limit",
              file=sys.stderr)
        return 1

    out_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(out_path) or ".", exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(STORY)

    print(f"OK: wrote {len(STORY)} characters to {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
