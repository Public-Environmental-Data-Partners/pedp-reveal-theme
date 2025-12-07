# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

PEDP Reveal.js theme for Quarto and vanilla Reveal.js presentations. Dual-implementation project maintaining two theme versions that should stay synchronized.

## Commands

### Preview & Build
```bash
# Quarto (primary workflow)
quarto preview test-quarto.qmd    # Live preview on localhost
quarto render test-quarto.qmd     # Render to HTML

# Vanilla Reveal.js
sass pedp-reveal-theme.scss pedp.css           # Compile once
sass --watch pedp-reveal-theme.scss:pedp.css   # Watch mode
```

### Testing
```bash
source .venv-testing/bin/activate   # Always activate first
python test_preview.py              # Full page validation (requires quarto preview running)
python test_footer.py               # Footer/progress bar positioning
python test_overflow_details.py     # Layout overflow detection
```

Tests use Playwright and expect Quarto preview running on `localhost:7663`.

## Architecture

### Theme Files (Keep Synchronized)
- `pedp-quarto.scss` - Quarto version (self-contained, uses Quarto SCSS sections)
- `pedp-reveal-theme.scss` - Vanilla version (requires Reveal.js mixins)
- `pedp.css` - Compiled output from vanilla version

### Test Files
- `test-quarto.qmd` - Primary test presentation
- `test-vanilla.html` - Vanilla Reveal.js test
- `test_*.py` - Playwright-based validation scripts

## Key Patterns

- **Dual maintenance**: Changes to styling should be applied to both `pedp-quarto.scss` and `pedp-reveal-theme.scss`
- **Quarto SCSS sections**: Use `/*-- scss:defaults --*/` and `/*-- scss:rules --*/` markers in Quarto version
- **Slide dimensions**: 1920x1080, margin 0.1, center: false (left-aligned)
- **Color palette**: Background #F5F3F0, Text #4A4A4A, Link/Accent #71A895
