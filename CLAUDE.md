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
source .venv/bin/activate           # Always activate first
python test_preview.py              # Full page validation (requires quarto preview running)
python test_footer.py               # Footer/progress bar positioning
python test_overflow_details.py     # Layout overflow detection
```

Tests use Playwright and expect Quarto preview running on `localhost:7663`.

## Architecture

### Brand Identity
- `_brand.yml` - Quarto brand definition (colors, typography, logos)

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
- **Theme layering**: Quarto uses `theme: [default, brand, pedp-quarto.scss]` - custom SCSS has highest priority
- **Slide dimensions**: 1920x1080, margin 0.1, center: false (left-aligned)

## Quarto Markdown Guidelines

**Always use Quarto-flavored markdown in `.qmd` files. Avoid raw HTML.**

### Preferred Patterns

```markdown
<!-- Use span classes instead of <span> tags -->
[01.]{.number}

<!-- Use div classes via fenced divs -->
::: {.card}
Content here
:::

<!-- Use image syntax instead of <img> tags -->
![Alt text](path/to/image.png){width="100%" .my-class}

<!-- Headings inside divs (requires blank line after :::) -->
::: {.challenges-panel}
### _Heading_

- List item 1

- List item 2
:::

<!-- Style attributes on spans/divs -->
::: {style="color: #FFFCF8;"}
# Heading
:::
```

### List Spacing

Quarto requires blank lines between list items for proper rendering:

```markdown
<!-- Correct -->
- Item 1

- Item 2

- Item 3

<!-- Incorrect - will render as single paragraph -->
- Item 1
- Item 2
- Item 3
```

### Avoid Headers Inside Divs

In RevealJS presentations, headers (h1-h6) inside fenced divs create unwanted nested slides. Use bold text instead:

```markdown
<!-- WRONG - creates extra slides -->
::: {.card}
### Card Title
Content here
:::

<!-- CORRECT - no extra slides -->
::: {.card}
**Card Title**

Content here
:::
```

## Brand Identity

### Color Palette
| Name | Hex | Usage |
|------|-----|-------|
| offblack | #42413D | Headings, primary text |
| muted-brown | #6D6659 | Secondary text, numbers (Source Serif 4) |
| dark-green | #324A3D | Content text on green backgrounds |
| light-green | #C4EDAC | Accent boxes, card backgrounds |
| medium-green | #7AC473 | Links, accents, highlights |
| beige | #EBE4DB | Card/tile backgrounds |
| offwhite | #FFFCF8 | Slide backgrounds |
| warm-beige | #DFD7CB | Dividers, subtle elements |

### Typography
- **Figtree** (Google Fonts): Headings (600 weight), Body (500 weight)
- **Source Serif 4** (Google Fonts): Numbers, subtitles, emphasis (italic)

### Layout Classes
- `.accent-box` - Colored background boxes (`.green`, `.blue`, `.green-medium` modifiers)
- `.numbered-item` - Numbered content blocks with Source Serif 4 numbers
- `.numbered-grid` - 4-column grid of numbered items
- `.numbered-grid-2` - 2-column grid variant
- `.card` - Beige background content cards
- `.timeline` - Horizontal timeline with dots
- `.timeline-horizontal` - Timeline with arrow and vertical markers
- `.challenges-panel` - Green panel with bullet list
- `.legend` - Color key for data visualizations
- `.contact-info` - Contact information block
- `.section-divider` - Full-slide section heading
- `.footer-bar` - Title slide footer with presenter info
- `.logo-corner-beige` - Positioned beige icon in top-right

## Visualizations

### Observable Plot (Quarto)
The `test-quarto.qmd` file demonstrates using Observable Plot with PEDP colors:

```javascript
pedpColors = ({
  offblack: '#42413D',
  mutedBrown: '#6D6659',
  darkGreen: '#324A3D',
  lightGreen: '#C4EDAC',
  mediumGreen: '#7AC473',
  beige: '#EBE4DB',
  offwhite: '#FFFCF8',
  accentBlue: '#7CA9D8'
})

Plot.plot({
  style: {
    fontFamily: "Figtree, -apple-system, sans-serif",
    background: pedpColors.offwhite
  },
  marks: [
    Plot.barY(data, {fill: pedpColors.mediumGreen})
  ]
})
```

### Chart.js Library (Vanilla)
`pedp-viz.js` provides PEDP-styled defaults for Chart.js:

```javascript
// Apply PEDP theme globally
PEDP.applyChartJsTheme();

// Create styled charts
PEDP.createBarChart(container, data);
PEDP.createLineChart(container, data);
PEDP.createDoughnutChart(container, data);

// Access colors
PEDP.colors.categorical  // Array of 8 chart colors
PEDP.colors.sequentialGreen  // Gradient scale
```
