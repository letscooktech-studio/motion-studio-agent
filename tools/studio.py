"""Validate an editorial timeline and render an original title-card animatic."""
import argparse
import json
import os
from fractions import Fraction
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile

FORMATS = {"landscape": (960, 540), "vertical": (540, 960), "square": (720, 720)}


def integer(value, low, high):
    return type(value) is int and low <= value <= high


def identifier(value):
    return isinstance(value, str) and re.fullmatch(r"[a-z][a-z0-9-]{0,47}", value)


def timeline(path):
    data = json.loads(path.read_text(encoding="utf-8-sig"))
    rate = data["fps"]
    if not integer(rate["num"], 1, 120000) or not integer(rate["den"], 1, 10000):
        raise ValueError("fps requires a positive integer numerator and denominator")
    fps = Fraction(rate["num"], rate["den"])
    if not 1 <= fps <= 120:
        raise ValueError("fps must be between 1 and 120")
    shots = data["shots"]
    if not isinstance(shots, list) or not 1 <= len(shots) <= 120:
        raise ValueError("expected 1–120 shots")
    end = 0
    ids = set()
    for shot in shots:
        key, start, stop, copy = (shot[k] for k in ("id", "start", "end", "copy"))
        if not identifier(key) or key in ids:
            raise ValueError("shot IDs must be unique lowercase slugs")
        if not integer(start, end, end) or not integer(stop, end + 1, 72000):
            raise ValueError(f"{key} must start at frame {end} and have positive duration")
        if not isinstance(copy, str) or not copy.strip() or len(copy) > 240 or "\x00" in copy:
            raise ValueError(f"{key} needs 1–240 characters of visible copy")
        end = stop
        ids.add(key)
    if end / fps > 600:
        raise ValueError("maximum timeline length is ten minutes")
    cue_ids = set()
    cues = data.get("cues", [])
    if not isinstance(cues, list):
        raise ValueError("cues must be a list")
    for cue in cues:
        if not identifier(cue["id"]) or cue["id"] in cue_ids or not integer(cue["frame"], 0, end - 1):
            raise ValueError("cues need unique lowercase slugs and in-range integer frames")
        cue_ids.add(cue["id"])
    return fps, shots, end


def render_preview(fps, shots, end, output, profile, font):
    from textwrap import fill

    ffmpeg = shutil.which("ffmpeg")
    if not ffmpeg:
        raise ValueError("FFmpeg is required to render a preview")
    if output.suffix.lower() != ".mp4" or not output.parent.is_dir():
        raise ValueError("choose a new .mp4 file in an existing directory")
    output = output.parent.resolve() / output.name
    width, height = FORMATS[profile]
    with tempfile.TemporaryDirectory(prefix="motion-animatic-") as scratch:
        folder = Path(scratch)
        if font is None and os.name == "nt":
            system_font = Path(os.environ.get("WINDIR", "C:/Windows")) / "Fonts/arial.ttf"
            if system_font.is_file():
                font = system_font
        font_filter = ""
        if font:
            shutil.copyfile(font, folder / "preview.ttf")
            font_filter = "fontfile=preview.ttf:"
        filters = []
        for index, shot in enumerate(shots):
            name = f"shot-{index}.txt"
            (folder / name).write_text(
                shot["id"].upper() + "\n\n" + fill(shot["copy"], width // 27), encoding="utf-8"
            )
            filters.append(
                f"drawtext={font_filter}textfile={name}:expansion=none:"
                f"fontsize={width // 24}:fontcolor=white:line_spacing=10:"
                "x=(w-tw)/2:y=(h-th)/2:"
                f"enable='between(n,{shot['start']},{shot['end'] - 1})'"
            )
        (folder / "filters.txt").write_text(",".join(filters), encoding="utf-8")
        subprocess.run(
            [ffmpeg, "-hide_banner", "-loglevel", "error", "-nostdin", "-n",
             "-f", "lavfi", "-i", f"color=c=0x172842:s={width}x{height}:r={fps}",
             "-filter_script:v", "filters.txt", "-frames:v", str(end),
             "-c:v", "libx264", "-pix_fmt", "yuv420p", "-movflags", "+faststart",
             "preview.mp4"],
            cwd=folder, check=True,
        )
        with (folder / "preview.mp4").open("rb") as source, output.open("xb") as target:
            shutil.copyfileobj(source, target)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("doctor")
    commands.add_parser("validate").add_argument("project", type=Path)
    preview = commands.add_parser("preview")
    preview.add_argument("project", type=Path)
    preview.add_argument("output", type=Path)
    preview.add_argument("--format", choices=FORMATS, default="landscape")
    preview.add_argument("--font", type=Path, help="TrueType font for FFmpeg")
    args = parser.parse_args()
    if args.command == "doctor":
        for command in ("ffmpeg", "ffprobe", "node", "blender", "forma", "codex", "claude", "gemini"):
            print(f"{command}: {shutil.which(command) or 'not found on PATH'}")
        return
    fps, shots, end = timeline(args.project)
    if args.command == "preview":
        render_preview(fps, shots, end, args.output, args.format, args.font)
    print(f"{len(shots)} shots, {end} frames at {fps} fps ({float(end / fps):.2f}s)")


if __name__ == "__main__":
    try:
        main()
    except (ValueError, KeyError, TypeError, OSError, subprocess.CalledProcessError) as error:
        print(f"Error: {error}", file=sys.stderr)
        sys.exit(1)
