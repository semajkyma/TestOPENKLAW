# Architecture Plan — PAP-39 Bulk Media Editor (BME)

## Goal
Design a scalable bulk media processing system that uses Python orchestration and FFmpeg command generation to apply timed overlays, logos, and watermarks across many media files using reusable templates and CSV-driven input.

## System / Module Design and Boundaries

### 1. Environment & Dependency Module
**Responsibilities**
- Validate presence of `python3` and `ffmpeg`
- Surface missing dependency install commands in docs

**Boundaries**
- Checks environment only
- Does not perform installation automatically

### 2. Configuration Module
**Responsibilities**
- Load runtime config from `/config`
- Resolve default paths and global settings
- Normalize CSV delimiter/encoding settings if needed

**Boundaries**
- Owns runtime settings only
- Does not parse templates or render media directly

### 3. Template Module
**Responsibilities**
- Load YAML template definitions from `/templates`
- Validate overlay definitions and defaults
- Expose resolved template data to render planning

**Boundaries**
- Template parsing/validation only
- No direct FFmpeg execution

### 4. CSV Mapping Module
**Responsibilities**
- Parse CSV rows into structured render jobs
- Map CSV columns into template variables and overlay fields
- Ignore unused columns safely
- Apply row-level overrides over template defaults

**Boundaries**
- Data translation only
- No media rendering

### 5. Overlay Planning Module
**Responsibilities**
- Convert template + row data into a normalized overlay timeline
- Support text (UTF-8/emoji), logos, and watermarks
- Apply start/end timestamps and positioning rules

**Boundaries**
- Planning only
- No direct shell execution

### 6. FFmpeg Command Builder Module
**Responsibilities**
- Convert a render job into deterministic FFmpeg arguments
- Build preview-mode and full-render commands
- Keep generated commands inspectable/debuggable

**Boundaries**
- Command construction only
- No direct process management outside wrapper interface

### 7. Render Executor Module
**Responsibilities**
- Invoke FFmpeg non-interactively
- Capture stdout/stderr and exit status
- Isolate failures per job when possible

**Boundaries**
- Execution only
- Should not redefine template or mapping logic

### 8. Render History Module
**Responsibilities**
- Persist render metadata to `history.json`
- Track preview vs full render, status, timestamps, and output path

**Boundaries**
- Audit trail only
- No command planning or retry logic ownership

## Folder Structure
- `/assets` — PNG logos, watermark images, fonts, static media assets
- `/templates` — YAML saved templates such as `TikTok_Style.yaml`
- `/renders` — preview and final rendered outputs
- `/config` — app config, CSV mapping defaults, runtime settings

## File-Level Implementation Map

### `main.py`
- CLI entrypoint
- Dependency warnings
- CSV loading kickoff
- Template load + job planning + command generation orchestration

### `BME_REQUIREMENTS.md`
- Product and system requirements
- Dependency notes
- feature and workflow expectations

### `templates/*.yaml`
- Saved template definitions
- overlay layer configuration
- timing and positioning rules

### `config/*.yaml|json`
- runtime defaults
- path settings
- CSV behavior settings

### `renders/history.json`
- append-only or safely rewritten render history metadata

## Interface / API Contracts

### Render Job Contract
Suggested normalized job shape:
- `source_path: str`
- `output_path: str`
- `template_name: str`
- `mode: str` (`preview` or `full`)
- `overlays: list`

### Overlay Contract
Suggested overlay shape:
- `type: text | image | watermark`
- `source`: string or null
- `text`: string or null
- `x`: expression or integer
- `y`: expression or integer
- `start_time`: float
- `end_time`: float
- `opacity`: float (optional)

### History Contract (`history.json`)
Each entry should include:
- `timestamp`
- `template`
- `input`
- `output`
- `mode`
- `status`
- `command`
- `error` (optional)

## YAML Template Schema Proposal
```yaml
name: TikTok_Style
version: 1
canvas:
  width: 1080
  height: 1920
output:
  video_codec: libx264
  audio_codec: aac
  format: mp4
preview:
  duration_seconds: 2
  scale: "540:960"
defaults:
  font_file: assets/fonts/Inter-Bold.ttf
  text_color: "#FFFFFF"
  watermark_opacity: 0.35
csv_mapping:
  source_path: source_video
  output_name: output_name
layers:
  - id: headline
    type: text
    text_from: title
    x: "(w-text_w)/2"
    y: "h*0.12"
    start_time: 0
    end_time: 2
  - id: logo
    type: image
    source_from: logo_png
    x: "w-overlay_w-40"
    y: 40
    start_time: 0
    end_time: 2
  - id: watermark
    type: watermark
    source_from: watermark_png
    x: 30
    y: "h-overlay_h-30"
    start_time: 0
    end_time: 2
```

## Execution Flow
1. Check dependencies (`python3`, `ffmpeg`)
2. Load runtime config
3. Load selected YAML template
4. Parse CSV input rows
5. Map CSV columns into normalized render jobs
6. Expand overlay layers with row-level values
7. Build FFmpeg command for each job
8. Run preview mode or full render
9. Record result in `history.json`

## Special Features

### CSV Reuse Logic
- A single CSV can drive multiple templates
- Templates declare `csv_mapping` to bind columns to semantic fields
- Extra CSV columns are ignored unless referenced
- Row data overrides template defaults when explicitly mapped

### Preview Mode
- Preview mode renders a short low-resolution sample (target 2 seconds)
- Preview jobs should emit clearly named files such as `*_preview.mp4`
- Preview mode should be selectable without changing source CSV

## Risks and Edge Cases
- Missing FFmpeg blocks real renders; docs must include install commands
- UTF-8/emoji text rendering may require explicit font coverage
- Overlay asset paths may be missing or invalid
- FFmpeg filtergraph complexity can grow quickly with many overlays
- CSV rows may contain empty fields, bad timestamps, or invalid file paths
- History writes must avoid corruption during repeated runs
