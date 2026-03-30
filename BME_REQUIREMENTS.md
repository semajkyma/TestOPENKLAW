# Bulk Media Editor (BME) Requirements

## 1. Purpose
The Bulk Media Editor (BME) is a high-volume media rendering system designed to automate FFmpeg-based edits across many source videos using reusable templates and CSV-driven data.

## 2. Environment Check
- `python3`: detected at `/usr/bin/python3`
- `ffmpeg`: **not detected** in the current environment

### Required install commands if missing
Ubuntu/Debian:
```bash
sudo apt update && sudo apt install -y ffmpeg python3
```

macOS (Homebrew):
```bash
brew install ffmpeg python
```

## 3. Core Functional Requirements

### Overlay Engine
The system must support:
- Text overlays, including UTF-8 and emoji content
- Logo overlays using PNG assets
- Watermark overlays using image layers

### Dynamic Logic
The system must support per-overlay timing controls:
- `start_time`
- `end_time`
- overlays active only within defined windows

### Bulk Processing
The system must map CSV columns into template overlay fields, including:
- source media path
- output filename
- text overlay values
- optional logo/watermark asset selection
- timing and positioning overrides

### Render History
The system must write render metadata to `history.json`, including:
- input file
- output file
- template used
- render timestamp
- render status
- command or command hash
- preview/full render mode

## 4. Folder Structure Requirements
The system architecture must use:
- `/assets` — logos, watermark files, fonts, static image assets
- `/templates` — saved YAML template definitions
- `/renders` — generated preview/full outputs
- `/config` — runtime settings, defaults, and CSV mappings

## 5. Execution Model
- Python-based orchestration layer
- FFmpeg command generation via wrappers/helpers
- Deterministic non-interactive execution
- Batch processing over CSV rows
- Preview mode for low-cost validation before full render

## 6. Template System Requirements
Saved templates must be YAML-based and support:
- output canvas/resolution
- input/output settings
- overlay definitions
- timing windows
- positions/sizing
- reusable defaults

### Example template name
- `TikTok_Style`

## 7. Special Features

### CSV Reuse Logic
- CSV schema should be reusable across multiple templates
- unmapped columns should be ignored safely
- template field names should explicitly declare CSV bindings
- row-level overrides should take precedence over template defaults

### Preview Mode
- Preview mode must generate short low-resolution renders
- target output: approximately 2 seconds in duration
- lower bitrate / lower resolution output preferred for speed
- preview outputs must be labeled distinctly in render history

## 8. Non-Functional Requirements
- No interactive prompts during batch runs
- Logs should be structured and human-readable
- Failures should be isolated per row when possible
- Invalid rows should be reported without collapsing the entire batch
- Generated FFmpeg commands should be inspectable for debugging
