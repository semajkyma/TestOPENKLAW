#!/usr/bin/env python3
"""Proof-of-concept Bulk Media Editor entrypoint.

This implementation focuses on deterministic CSV parsing and FFmpeg command
planning. It does not require interactive input and degrades gracefully when
FFmpeg is missing from the environment.
"""

from __future__ import annotations

import argparse
import csv
import json
import shutil
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Any


DEFAULT_RUNTIME = {
    "template_dir": "templates",
    "render_dir": "renders",
    "history_file": "renders/history.json",
    "preview_suffix": "_preview",
    "full_suffix": "_full",
}


@dataclass
class RuntimeConfig:
    template_dir: Path
    render_dir: Path
    history_file: Path
    preview_suffix: str
    full_suffix: str


@dataclass
class RenderJob:
    source_path: str
    output_path: str
    template_name: str
    mode: str
    overlays: list[dict[str, Any]]


def load_runtime_config(config_path: Path) -> RuntimeConfig:
    if config_path.exists():
        loaded = json.loads(config_path.read_text())
    else:
        loaded = {}
    merged = {**DEFAULT_RUNTIME, **loaded}
    return RuntimeConfig(
        template_dir=Path(merged["template_dir"]),
        render_dir=Path(merged["render_dir"]),
        history_file=Path(merged["history_file"]),
        preview_suffix=merged["preview_suffix"],
        full_suffix=merged["full_suffix"],
    )


def parse_simple_yaml(path: Path) -> dict[str, Any]:
    """Minimal parser for top-level `key: value` pairs used as a fallback.

    This is intentionally limited. For richer YAML support, add PyYAML in a
    future implementation phase.
    """

    data: dict[str, Any] = {}
    for raw_line in path.read_text().splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#") or ":" not in line:
            continue
        key, value = line.split(":", 1)
        data[key.strip()] = value.strip().strip('"')
    return data


def load_template(template_path: Path) -> dict[str, Any]:
    raw = template_path.read_text()
    template = parse_simple_yaml(template_path)
    template["_raw"] = raw
    template["_path"] = str(template_path)
    return template


def load_csv_rows(csv_path: Path) -> list[dict[str, str]]:
    with csv_path.open(newline="", encoding="utf-8") as handle:
        reader = csv.DictReader(handle)
        return [dict(row) for row in reader]


def build_output_name(row: dict[str, str], template_name: str, mode: str, cfg: RuntimeConfig) -> str:
    base = row.get("output_name") or Path(row.get("source_video", "output")).stem or "output"
    suffix = cfg.preview_suffix if mode == "preview" else cfg.full_suffix
    return f"{base}{suffix}.mp4"


def normalize_layers(row: dict[str, str]) -> list[dict[str, Any]]:
    overlays: list[dict[str, Any]] = []
    if row.get("title"):
        overlays.append(
            {
                "type": "text",
                "text": row["title"],
                "x": "(w-text_w)/2",
                "y": "h*0.12",
                "start_time": float(row.get("title_start", 0) or 0),
                "end_time": float(row.get("title_end", 2) or 2),
            }
        )
    if row.get("logo_png"):
        overlays.append(
            {
                "type": "image",
                "source": row["logo_png"],
                "x": "w-overlay_w-40",
                "y": 40,
                "start_time": float(row.get("logo_start", 0) or 0),
                "end_time": float(row.get("logo_end", 2) or 2),
            }
        )
    if row.get("watermark_png"):
        overlays.append(
            {
                "type": "watermark",
                "source": row["watermark_png"],
                "x": 30,
                "y": "h-overlay_h-30",
                "start_time": float(row.get("watermark_start", 0) or 0),
                "end_time": float(row.get("watermark_end", 2) or 2),
            }
        )
    return overlays


def build_render_jobs(rows: list[dict[str, str]], template_name: str, mode: str, cfg: RuntimeConfig) -> list[RenderJob]:
    jobs: list[RenderJob] = []
    for row in rows:
        source_path = row.get("source_video", "")
        output_name = build_output_name(row, template_name, mode, cfg)
        jobs.append(
            RenderJob(
                source_path=source_path,
                output_path=str(cfg.render_dir / output_name),
                template_name=template_name,
                mode=mode,
                overlays=normalize_layers(row),
            )
        )
    return jobs


def build_ffmpeg_command(job: RenderJob, ffmpeg_bin: str | None) -> list[str]:
    binary = ffmpeg_bin or "ffmpeg"
    command = [binary, "-y", "-i", job.source_path]
    if job.mode == "preview":
        command.extend(["-t", "2", "-vf", "scale=540:960"])
    command.append(job.output_path)
    return command


def ensure_history_file(history_path: Path) -> None:
    history_path.parent.mkdir(parents=True, exist_ok=True)
    if not history_path.exists():
        history_path.write_text("[]\n")


def append_history(history_path: Path, job: RenderJob, command: list[str], status: str, error: str | None = None) -> None:
    ensure_history_file(history_path)
    existing = json.loads(history_path.read_text())
    existing.append(
        {
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "template": job.template_name,
            "input": job.source_path,
            "output": job.output_path,
            "mode": job.mode,
            "status": status,
            "command": command,
            "error": error,
        }
    )
    history_path.write_text(json.dumps(existing, indent=2) + "\n")


def main() -> int:
    parser = argparse.ArgumentParser(description="Bulk Media Editor proof of concept")
    parser.add_argument("csv_path", help="Path to CSV input")
    parser.add_argument("--template", default="TikTok_Style.yaml", help="Template filename under templates/")
    parser.add_argument("--mode", choices=["preview", "full"], default="preview")
    parser.add_argument("--config", default="config/runtime.json")
    args = parser.parse_args()

    cfg = load_runtime_config(Path(args.config))
    ffmpeg_bin = shutil.which("ffmpeg")
    if not ffmpeg_bin:
        print("WARN: ffmpeg not found; command generation only mode is active")

    template_path = cfg.template_dir / args.template
    template = load_template(template_path)
    rows = load_csv_rows(Path(args.csv_path))
    jobs = build_render_jobs(rows, template.get("name", args.template), args.mode, cfg)

    for job in jobs:
        command = build_ffmpeg_command(job, ffmpeg_bin)
        print(json.dumps({
            "input": job.source_path,
            "output": job.output_path,
            "mode": job.mode,
            "command": command,
        }, ensure_ascii=False))
        append_history(cfg.history_file, job, command, status="planned")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
