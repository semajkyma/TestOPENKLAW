# Task Breakdown — PAP-39 Bulk Media Editor (BME)

## Task 1 — Create project scaffolding
**Assigned to:** Grunt

### Work
- Create `assets/`, `templates/`, `renders/`, and `config/` directories.
- Add any placeholder files only if needed to preserve structure.

### Acceptance Criteria
- All required directories exist.
- Structure matches the architecture plan.

## Task 2 — Add YAML template support artifacts
**Assigned to:** Grunt

### Work
- Add an example template file under `/templates`, such as `TikTok_Style.yaml`.
- Keep the schema aligned with the architecture plan.

### Acceptance Criteria
- Template file is valid YAML.
- Includes canvas, output, preview, csv_mapping, and layers.

## Task 3 — Create Python proof-of-concept entrypoint
**Assigned to:** Grunt

### Work
- Create `main.py` as a proof-of-concept.
- Implement CSV parsing setup.
- Implement basic template loading hookup.
- Generate inspectable FFmpeg command strings without requiring interactive input.

### Acceptance Criteria
- `main.py` can parse CSV input structure.
- Command generation is deterministic.
- Missing FFmpeg is handled with a clear message, not a crash loop.

## Task 4 — Add render history support
**Assigned to:** Grunt

### Work
- Define `renders/history.json` initialization behavior.
- Add logic to record preview/full render metadata.

### Acceptance Criteria
- History structure matches the documented contract.
- Preview/full mode is distinguishable in history entries.

## Task 5 — Implement preview mode planning
**Assigned to:** Grunt

### Work
- Add a preview-mode path that targets a 2-second low-resolution render.
- Ensure preview outputs are named distinctly.

### Acceptance Criteria
- Preview mode adjusts duration and output settings.
- Preview output naming is deterministic.

## Task 6 — Handle CSV reuse and row overrides
**Assigned to:** Grunt

### Work
- Implement CSV-to-template field binding.
- Ignore extra CSV columns safely.
- Apply row-level overrides over template defaults.

### Acceptance Criteria
- Multiple rows can reuse the same template.
- Unmapped columns do not break execution.
- Row-level values win where explicitly mapped.
