#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
# Copyright (c) 2026 git404x (https://github.com/git404x)
"""
Study Forge State Manager (Zero-Dependency CLI)
Persists compact chunk/unit study context under .study-forge/<subject-slug>/
so CLI and sandbox agents can resume sessions, run targeted rapid-fire drills,
and compile Rapid or Full notes without blowing up the token window.
"""

import argparse
import datetime
import hashlib
import json
import re
import sys
from pathlib import Path


def slugify(text: str) -> str:
    slug = re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")
    if slug:
        return slug
    digest = hashlib.sha1(text.encode("utf-8")).hexdigest()[:8]
    return f"subject-{digest}"


def get_subject_dir(base_dir: Path, subject: str) -> Path:
    return base_dir / ".study-forge" / slugify(subject)


def load_state(state_path: Path) -> dict:
    if not state_path.exists():
        print(f"Error: State file not found at {state_path}. Run 'init' first.", file=sys.stderr)
        sys.exit(1)
    return json.loads(state_path.read_text(encoding="utf-8"))


def save_state(state_path: Path, state: dict) -> None:
    state["updated_at"] = datetime.datetime.now(datetime.timezone.utc).isoformat()
    state_path.parent.mkdir(parents=True, exist_ok=True)
    state_path.write_text(json.dumps(state, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def parse_pipe_items(raw: str) -> list[str]:
    if not raw:
        return []
    return [item.strip() for item in raw.split("|") if item.strip()]


def cmd_init(args: argparse.Namespace) -> None:
    subject_dir = get_subject_dir(Path(args.base_dir), args.subject)
    chunks_dir = subject_dir / "chunks"
    chunks_dir.mkdir(parents=True, exist_ok=True)
    state_path = subject_dir / "state.json"

    if state_path.exists() and not args.force:
        state = load_state(state_path)
        print(f"Loaded existing session for '{state['subject']}' ({len(state['chunks'])} chunks saved).")
        return

    state = {
        "subject": args.subject,
        "course_code": args.code or "",
        "total_units": args.units,
        "mode": args.mode,
        "gamification_theme": args.theme or "",
        "created_at": datetime.datetime.now(datetime.timezone.utc).isoformat(),
        "updated_at": "",
        "chunks": [],
        "acronyms": {},
        "pyqs": [],
        "weak_spots": [],
    }
    save_state(state_path, state)
    print(f"Initialized study-forge session at {state_path}")


def cmd_save_chunk(args: argparse.Namespace) -> None:
    subject_dir = get_subject_dir(Path(args.base_dir), args.subject)
    state_path = subject_dir / "state.json"
    state = load_state(state_path)

    chunk_id = f"U{args.unit}.C{args.chunk}"
    chunk_filename = f"u{args.unit:02d}_c{args.chunk:02d}_{slugify(args.title)[:40]}.md"
    chunk_path = subject_dir / "chunks" / chunk_filename

    content = ""
    if args.file:
        src = Path(args.file)
        if not src.exists():
            print(f"Error: Source markdown file not found: {src}", file=sys.stderr)
            sys.exit(1)
        content = src.read_text(encoding="utf-8")
    elif args.content:
        content = args.content

    if content:
        chunk_path.write_text(content, encoding="utf-8")

    # Update acronyms dictionary (format: "TCP=Transmission Control Protocol|UDP=User Datagram Protocol")
    for pair in parse_pipe_items(args.acronyms):
        if "=" in pair:
            k, v = pair.split("=", 1)
            state["acronyms"][k.strip()] = v.strip()

    # Append unique PYQs
    for pyq in parse_pipe_items(args.pyqs):
        if pyq not in state["pyqs"]:
            state["pyqs"].append(pyq)

    # Append unique weak spots
    for ws in parse_pipe_items(args.weak_spots):
        entry = f"[{chunk_id}] {ws}"
        if entry not in state["weak_spots"]:
            state["weak_spots"].append(entry)

    # Upsert chunk metadata
    chunk_record = {
        "id": chunk_id,
        "unit": args.unit,
        "chunk": args.chunk,
        "title": args.title,
        "summary": args.summary or "",
        "file": str(chunk_path.relative_to(subject_dir)) if content else "",
        "saved_at": datetime.datetime.now(datetime.timezone.utc).isoformat(),
    }
    state["chunks"] = [c for c in state["chunks"] if c["id"] != chunk_id]
    state["chunks"].append(chunk_record)
    state["chunks"].sort(key=lambda c: (c["unit"], c["chunk"]))

    save_state(state_path, state)
    print(f"Saved {chunk_id} ({args.title}). Total chunks: {len(state['chunks'])}, PYQs: {len(state['pyqs'])}, Weak spots: {len(state['weak_spots'])}.")


def cmd_status(args: argparse.Namespace) -> None:
    subject_dir = get_subject_dir(Path(args.base_dir), args.subject)
    state = load_state(subject_dir / "state.json")

    header = f"SUBJECT: {state['subject']}"
    if state.get("course_code"):
        header += f" ({state['course_code']})"
    print(header)
    print(f"MODE: {state['mode']} | UNITS: {state['total_units']} | CHUNKS SAVED: {len(state['chunks'])}")
    if state.get("gamification_theme"):
        print(f"BUILD THEME: {state['gamification_theme']}")

    if state["chunks"]:
        print("\nCOMPLETED CHUNKS:")
        for c in state["chunks"]:
            line = f"  [x] {c['id']}: {c['title']}"
            if c.get("summary"):
                line += f" -- {c['summary']}"
            print(line)

    if state["acronyms"]:
        acr_list = ", ".join(f"{k} ({v})" for k, v in sorted(state["acronyms"].items()))
        print(f"\nACRONYMS ({len(state['acronyms'])}): {acr_list}")

    if state["pyqs"]:
        print(f"\nPYQs COVERED ({len(state['pyqs'])}):")
        for p in state["pyqs"]:
            print(f"  * {p}")

    if state["weak_spots"]:
        print(f"\nWEAK SPOTS FOR RAPID FIRE ({len(state['weak_spots'])}):")
        for w in state["weak_spots"]:
            print(f"  ! {w}")


def cmd_compile_md(args: argparse.Namespace) -> None:
    subject_dir = get_subject_dir(Path(args.base_dir), args.subject)
    state = load_state(subject_dir / "state.json")

    out_path = Path(args.output) if args.output else subject_dir / f"{slugify(state['subject'])}_compiled.md"
    lines = [f"# {state['subject']} Study Notes"]
    if state.get("course_code"):
        lines.append(f"\nCourse Code: `{state['course_code']}`")
    lines.append("")

    subject_root = subject_dir.resolve()
    current_unit = None
    for c in state["chunks"]:
        if c["unit"] != current_unit:
            current_unit = c["unit"]
            lines.append(f"\n## Unit {current_unit}\n")
        if c.get("file"):
            chunk_file = (subject_dir / c["file"]).resolve()
            if chunk_file.is_relative_to(subject_root) and chunk_file.exists():
                lines.append(chunk_file.read_text(encoding="utf-8").strip())
                lines.append("")
        else:
            lines.append(f"### {c['id']}: {c['title']}\n")
            if c.get("summary"):
                lines.append(c["summary"] + "\n")

    if state["acronyms"] or state["pyqs"]:
        lines.append("\n## Rapid Revision Appendix\n")
        if state["acronyms"]:
            lines.append("### Acronym Reference\n")
            lines.append("| Acronym | Full Form |")
            lines.append("| :--- | :--- |")
            for k, v in sorted(state["acronyms"].items()):
                lines.append(f"| **{k}** | {v} |")
            lines.append("")
        if state["pyqs"]:
            lines.append("### PYQ Hitlist\n")
            for p in state["pyqs"]:
                lines.append(f"- [★ PYQ] {p}")
            lines.append("")

    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text("\n".join(lines).strip() + "\n", encoding="utf-8")
    print(f"Compiled markdown notes to {out_path} ({len(state['chunks'])} chunks).")


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Study Forge compact state manager.")
    parser.add_argument("--base-dir", default=".", help="Workspace root directory (default: current directory)")
    sub = parser.add_subparsers(dest="command", required=True)

    p_init = sub.add_parser("init", help="Initialize a study session")
    p_init.add_argument("--subject", required=True, help="Subject name")
    p_init.add_argument("--code", default="", help="Optional course code")
    p_init.add_argument("--units", type=int, default=4, help="Number of syllabus units")
    p_init.add_argument("--mode", default="interactive", choices=["interactive", "gamified", "rapid-notes", "full-notes"])
    p_init.add_argument("--theme", default="", help="Optional dynamic gamification build theme")
    p_init.add_argument("--force", action="store_true", help="Overwrite existing state")
    p_init.set_defaults(func=cmd_init)

    p_save = sub.add_parser("save-chunk", help="Save a completed chunk and metadata")
    p_save.add_argument("--subject", required=True)
    p_save.add_argument("--unit", type=int, required=True)
    p_save.add_argument("--chunk", type=int, required=True)
    p_save.add_argument("--title", required=True)
    p_save.add_argument("--summary", default="", help="1-line summary of the chunk")
    p_save.add_argument("--file", default="", help="Path to markdown file for chunk notes")
    p_save.add_argument("--content", default="", help="Inline markdown content for chunk notes")
    p_save.add_argument("--pyqs", default="", help="Pipe-separated PYQ tags (e.g. 'DSDV (14M)|MANET (14M)')")
    p_save.add_argument("--acronyms", default="", help="Pipe-separated ACR=Full Form pairs")
    p_save.add_argument("--weak-spots", default="", help="Pipe-separated weak spots from retention check")
    p_save.set_defaults(func=cmd_save_chunk)

    p_status = sub.add_parser("status", help="Print token-compact session status")
    p_status.add_argument("--subject", required=True)
    p_status.set_defaults(func=cmd_status)

    p_comp = sub.add_parser("compile-md", help="Compile all saved chunks into a single Markdown file")
    p_comp.add_argument("--subject", required=True)
    p_comp.add_argument("--output", default="", help="Optional output markdown file path")
    p_comp.set_defaults(func=cmd_compile_md)

    return parser


def main() -> None:
    parser = build_parser()
    args = parser.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
