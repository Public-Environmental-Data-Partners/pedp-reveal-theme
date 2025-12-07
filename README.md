# PEDP Reveal.js Theme for Quarto

A Quarto RevealJS presentation theme based on the PEDP (Public Environmental Data Partners) brand identity. Designed to help users transition from PowerPoint to code-based presentations.

## Quick Start

1. Copy these files to your project:
   - `pedp-quarto.scss` - Theme styles
   - `_brand.yml` - Brand colors/fonts
   - `pedp_viz.py` - Python chart styling (optional)

2. Create your presentation (`my-presentation.qmd`):
   ```yaml
   ---
   title: "My Presentation"
   format:
     revealjs:
       theme: [default, brand, pedp-quarto.scss]
       logo: "https://public-environmental-data-partners.github.io/pedp-assets/logos/PEDP%20Icon/PEPD_icon_Beige.svg"
       slide-number: c/t
       width: 1920
       height: 1080
       margin: 0.1
       center: false
   ---

   ## First Slide

   Your content here.
   ```

3. Preview: `quarto preview my-presentation.qmd`
4. Render: `quarto render my-presentation.qmd`
5. Export PDF: `npm run pdf` (see PDF Export section)

## Logo Assets

Logos are loaded from the PEDP assets CDN. Available logos:

| Logo | URL |
|------|-----|
| Icon (Beige) | `https://public-environmental-data-partners.github.io/pedp-assets/logos/PEDP%20Icon/PEPD_icon_Beige.svg` |
| Icon (Offblack) | `https://public-environmental-data-partners.github.io/pedp-assets/logos/PEDP%20Icon/PEPD_icon_Offblack.svg` |
| Full Logo (Offwhite) | `https://public-environmental-data-partners.github.io/pedp-assets/logos/PEDP%20Logo/PEDP_logo_Offwhite.svg` |
| Full Logo (Offblack) | `https://public-environmental-data-partners.github.io/pedp-assets/logos/PEDP%20Logo/PEDP_logo_Offblack.svg` |

Browse all assets: https://public-environmental-data-partners.github.io/pedp-assets/

## Creating Your Presentation

Use `test-quarto.qmd` as a template.

### Slide Basics
```markdown
## Slide Title {.smaller}

Content with reduced font size.

## Centered Slide {.center background-color="#324A3D"}

Centered content on dark green background.
```

### Use Quarto Markdown (NOT HTML)

| Instead of HTML... | Use Quarto markdown... |
|-------------------|------------------------|
| `<div class="card">` | `::: {.card}` |
| `</div>` | `:::` |
| `<span class="number">01.</span>` | `[01.]{.number}` |
| `<img src="...">` | `![](...)` |
| `<strong>bold</strong>` | `**bold**` |

### Available Components

**Accent boxes:**
```markdown
::: {.accent-box .green}
Highlighted content
:::
```

**Cards:**
```markdown
::: {.card}
**Card Title**

Card content here.
:::
```

**Multi-column layout:**
```markdown
::: {.columns}
::: {.column width="50%"}
Left column
:::
::: {.column width="50%"}
Right column
:::
:::
```

**Numbered items:**
```markdown
::: {.numbered-item}
[01.]{.number}

### Item Title

Item description.
:::
```

### Adding Charts

**Python (Plotly):**
```markdown
```{python}
#| echo: false
import plotly.express as px
from pedp_viz import COLORS, get_plotly_template

fig = px.bar(data, x="month", y="count")
fig.update_layout(template=get_plotly_template())
fig.show()
```
```

**JavaScript (Observable Plot):**
```markdown
```{ojs}
//| echo: false
Plot.plot({
  marks: [Plot.barY(data, {x: "month", y: "count"})]
})
```
```

## PDF Export

Export presentations to PDF using [decktape](https://github.com/astefanutti/decktape):

```bash
# Install dependencies (one-time)
npm install

# Export test presentation to PDF
npm run pdf

# Export any presentation
quarto render my-presentation.qmd
npx decktape reveal my-presentation.html my-presentation.pdf --size 1920x1080
```

## Transitioning from PowerPoint

| PowerPoint | Quarto Equivalent |
|------------|-------------------|
| Slide master | `pedp-quarto.scss` theme |
| Text box | Markdown paragraph |
| Bullet list | `- item` or `1. item` |
| Shape/callout | `::: {.accent-box}` |
| Chart | `{python}` or `{ojs}` code block |
| Animation | `.fragment` class |
| Speaker notes | `::: {.notes}` block |

## Development

```bash
# Install Python dependencies
uv pip install -e .

# Preview with hot reload
quarto preview test-quarto.qmd

# Run tests (requires preview running on port 7663)
source .venv/bin/activate
python test_preview.py
```

## Project Structure

```
pedp-reveal-theme/
├── pedp-quarto.scss      # Main Quarto theme
├── pedp-reveal-theme.scss # Vanilla Reveal.js theme
├── _brand.yml            # Brand colors/fonts
├── pedp_viz.py           # Python Plotly styling
├── pedp-viz.js           # JavaScript chart styling
├── test-quarto.qmd       # Example presentation
├── pyproject.toml        # Python dependencies
├── package.json          # npm scripts (PDF export)
└── test_*.py             # Playwright tests
```

## Brand Colors

| Name | Hex | Usage |
|------|-----|-------|
| Offwhite | `#FFFCF8` | Background |
| Offblack | `#42413D` | Text, headings |
| Medium Green | `#7AC473` | Links, accents |
| Light Green | `#C4EDAC` | Highlight boxes |
| Dark Green | `#324A3D` | Dark backgrounds |
| Muted Brown | `#6D6659` | Subtle text |
| Beige | `#EBE4DB` | Cards |

## License

MIT
