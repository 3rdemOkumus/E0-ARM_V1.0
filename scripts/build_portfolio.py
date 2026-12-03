#!/usr/bin/env python3
"""Rebuild STEP exports and PNG previews from the untouched SolidCraft sources."""

from concurrent.futures import ThreadPoolExecutor, as_completed
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
ASSEMBLY = ROOT / "E0-ARM_V1.0_Montaj.sc"
PARTS = sorted(p for p in ROOT.glob("*.sc") if p != ASSEMBLY)


def cli_prefix():
    custom = os.environ.get("SOLIDCRAFT_CLI")
    if custom:
        return [custom]
    extracted = Path("/tmp/squashfs-root/AppRun")
    if extracted.exists():
        return [str(extracted)]
    appimage = os.environ.get("SOLIDCRAFT_APPIMAGE")
    if not appimage:
        matches = sorted((Path.home() / "Applications").glob("solidcraft-*.AppImage"))
        if matches:
            appimage = str(matches[-1])
    if appimage:
        return [appimage, "--appimage-extract-and-run"]
    found = shutil.which("solidcraft-cli")
    if found:
        return [found]
    raise RuntimeError("SolidCraft CLI or AppImage is required")


CLI = cli_prefix()
ENV = dict(os.environ, SOLIDCRAFT_APPIMAGE_CLI="1")


def run(args):
    completed = subprocess.run(
        CLI + args, cwd=ROOT, env=ENV, text=True, capture_output=True
    )
    if completed.returncode:
        raise RuntimeError(f"{' '.join(args)}\n{completed.stderr}\n{completed.stdout}")
    return completed.stdout


def snapshot(source, destination, view=None, camera=None):
    destination.parent.mkdir(parents=True, exist_ok=True)
    args = ["snapshot"]
    if source == "exploded":
        args += ["scripts/exploded_view.json", "--in", ASSEMBLY.name]
    else:
        args += ["--in", source.name]
    args += ["--out", str(destination.relative_to(ROOT)), "--width", "1600",
             "--height", "1200", "--no-grid", "--no-axes"]
    if view:
        args += ["--view", view]
    if camera:
        args += ["--camera", json.dumps(camera)]
    run(args)
    return destination


def main():
    step_parts = ROOT / "exports/step/parts"
    step_assembly = ROOT / "exports/step/assemblies"
    preview_parts = ROOT / "previews/parts"
    preview_assembly = ROOT / "previews/assembly"
    for directory in (step_parts, step_assembly, preview_parts, preview_assembly, ROOT / "docs"):
        directory.mkdir(parents=True, exist_ok=True)

    for source in PARTS + [ASSEMBLY]:
        destination = (step_assembly if source == ASSEMBLY else step_parts) / (source.stem + ".step")
        run(["run", "--in", source.name, "--out", str(destination.relative_to(ROOT)), "--quiet"])
        print("STEP", destination.relative_to(ROOT), flush=True)

    jobs = [(ASSEMBLY, preview_assembly / f"{view}.png", view, None)
            for view in ("iso", "front", "left", "right", "top")]
    jobs.append(("exploded", preview_assembly / "exploded.png", "iso", None))
    jobs += [
        (ASSEMBLY, preview_assembly / "base_mechanism.png", None,
         {"target": [0, 0, 52], "yaw": 0.75, "pitch": 0.5, "distance": 185, "fov": 0.65}),
        (ASSEMBLY, preview_assembly / "elbow_mechanism.png", None,
         {"target": [0, 0, 255], "yaw": 0.75, "pitch": 0.35, "distance": 155, "fov": 0.65}),
        (ASSEMBLY, preview_assembly / "gripper_mechanism.png", None,
         {"target": [140, 0, 205], "yaw": 0.75, "pitch": 0.45, "distance": 150, "fov": 0.65}),
    ]
    jobs += [(source, preview_parts / (source.stem + ".png"), "iso", None)
             for source in PARTS]
    with ThreadPoolExecutor(max_workers=3) as pool:
        futures = [pool.submit(snapshot, *job) for job in jobs]
        for future in as_completed(futures):
            print("PNG", future.result().relative_to(ROOT), flush=True)

    lines = [f"{hashlib.sha256(p.read_bytes()).hexdigest()}  {p.name}"
             for p in sorted(ROOT.glob("*.sc*")) if p.is_file()]
    (ROOT / "docs/source_sha256.txt").write_text("\n".join(lines) + "\n")
    print(f"Done: {len(PARTS)} part STEP files, 1 assembly STEP file, {len(jobs)} PNG previews")


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        sys.exit(1)
