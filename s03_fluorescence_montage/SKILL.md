---
name: fluorescence-montage-scalebar-skill
description: Assemble multi-channel 16-bit grayscale TIFF fluorescence microscopy montages with unified per-channel display ranges across samples, false-color Merge panels, exact physical scale bars, editable SVG text, PDF, 300 DPI PNG, and figure_info.json.
---

# Fluorescence Microscopy Montage & Scale Bar Skill (`fluorescence-montage-scalebar-skill`)

Build publication-grade multi-channel fluorescence microscopy montages from 16-bit grayscale TIFFs and `figure.json`, preserving full field-of-view and exact aspect ratio.

## Usage
```bash
python3 make_figure.py <输入目录> <输出目录>
```
*(Also runnable as `python3 scripts/make_figure.py <输入目录> <输出目录>`.)*

## Key Rules
1. **16-bit & Metadata Fidelity**: Read multi-page 16-bit TIFFs (`uint16`) and extract physical pixel size (`µm/px`), bit depth, and channels from OME-XML or sidecar `.json`.
2. **Unified Per-Channel Display Range**: Apply ONE `(vmin, vmax)` per channel across all samples so fluorescence intensities are directly comparable.
3. **Exact Scale Bar**: Compute `scale_bar_px = scale_bar_um / pixel_size_um` and draw crisp vector scale bars + editable `<text>` labels.
4. **Deliverables**: Output `figure.svg`, `figure.pdf`, 300 DPI `figure.png`, `figure_info.json`, and `result.json`.

## Boundaries
- Preserves full FOV and exact aspect ratio; never crops, stretches, or AI-regenerates microscopy pixels.
