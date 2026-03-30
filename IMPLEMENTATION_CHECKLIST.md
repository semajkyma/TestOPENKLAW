# Implementation Checklist — PAP-39 Bulk Media Editor (BME)

## Planning
- [x] Environment checked
- [x] Requirements documented
- [x] Architecture plan created
- [x] Task breakdown created
- [x] Implementation checklist created

## Dependencies
- [ ] Ensure `ffmpeg` is installed
- [x] Confirm `python3` availability
- [ ] Document install commands for missing dependencies

## Project Structure
- [ ] Create `assets/`
- [ ] Create `templates/`
- [ ] Create `renders/`
- [ ] Create `config/`

## Templates
- [ ] Add saved YAML template example
- [ ] Support text/image/watermark layers
- [ ] Support start/end timestamps
- [ ] Define CSV column mappings

## Python Proof of Concept
- [ ] Create `main.py`
- [ ] Parse CSV input
- [ ] Load YAML template
- [ ] Generate FFmpeg command
- [ ] Add preview mode handling

## History Tracking
- [ ] Initialize `renders/history.json`
- [ ] Record input/output/template/status/mode/command

## Robustness
- [ ] Handle missing FFmpeg clearly
- [ ] Handle bad CSV rows safely
- [ ] Handle missing overlay assets safely
- [ ] Keep execution non-interactive
