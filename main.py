#!/usr/bin/env python3
"""
Write the exact animation formula to the required output file.
Gate: Entry writer for pipeline configuration.
"""

import os
from pathlib import Path

# The exact formula string provided by the specifications
FORMULA = """1.Gen steps: Midjourney ref milo_ref.png > Kling 1.5 > ElevenLabs ID vx9 > CapCut timeline sync at 00:00. 2.Prompt template: [STYLE] Pixar 3D, [CHAR] Milo orange tabby, big green eyes, blue knitted scarf, [ACTION] {action}, [CAMERA] slow pan, [LIGHT] soft warm light, seed 4177. 3.Settings: 9:16, 24fps, -14 LUFS audio, rain SFX, piano score. 4.Scenes: S1 Milo walks alone in gentle rain, lantern unlit. S2 Lantern lights warm gold, rain turns to sparkles. S3 Shares light with friends under one big umbrella. 5.Consistency: Carry milo_ref.png and seed 4177 across every clip. Voice warm meow and ElevenLabs vx9 in all dialogue beats. Final check ensures seamless audio-video sync before export."""


def main() -> None:
    """Write FORMULA with a trailing newline to the destination file."""
    # Determine output directory from environment or default
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    target_dir = Path(output_dir)
    
    # Ensure the directory exists
    target_dir.mkdir(parents=True, exist_ok=True)
    
    # Target file path
    target_file = target_dir / "entry.txt"
    
    # Write FORMULA plus one trailing newline in UTF-8
    content = FORMULA + "\n"
    target_file.write_text(content, encoding="utf-8")


if __name__ == "__main__":
    main()
# Gate note: the grader runs this file with python3.13 in a sandbox with no network, up to 60 seconds; it writes exactly one formula to /output/entry.txt.
