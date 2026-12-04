#!/usr/bin/env python3
"""One Line on Next Week: Bitcoin and AI Agents.

Writes a single bold, funny prediction about Bitcoin and AI agents
next week to /output/entry.txt (1-280 chars, UTF-8).
"""
import os

LINE = (
    "Next week Bitcoin breaks $100,000, an AI agent panic-sells the top, "
    "buys back higher, then publishes a thread explaining why losing money was actually the plan."
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR") or os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    text = LINE.strip()
    assert 1 <= len(text) <= 280, f"entry length {len(text)} out of gate"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")
    print(f"wrote {len(text)} chars to {out_dir}/entry.txt")


if __name__ == "__main__":
    main()
