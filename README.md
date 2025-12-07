# PEDP Reveal.js Theme

A custom Reveal.js theme based on the Public Environmental Data Partners slide template. This theme provides a clean, professional appearance with custom styling for environmental data presentations.

## Features

- **Color Palette**: Light beige/cream background with green and blue accent colors
- **Typography**: Clean sans-serif fonts (Inter, Open Sans) for optimal readability
- **Custom Components**:
  - Accent boxes (green and blue variants)
  - Numbered item layouts
  - Timeline/roadmap visualizations
  - Data grid displays
  - Two-column layouts
- **Quarto Integration**: Full support for Quarto scientific publishing platform
- **Logo Assets**: Included PEDP logo in both light and dark variants

## Design Colors

| Color | Hex | Usage |
|-------|-----|-------|
| Background | `#F5F3F0` | Main slide background |
| Text | `#4A4A4A` | Primary text and headings |
| Link | `#71A895` | Links and interactive elements |
| Accent Green (Light) | `#B8E6B8` | Highlight boxes |
| Accent Green (Medium) | `#71C5A0` | Footer bars, emphasis |
| Accent Blue | `#7CA9D8` | Alternative highlight color |
| Accent Purple | `#9B7FB8` | Additional accent |

## Installation

### Prerequisites

- Node.js and npm (for Reveal.js)
- Sass compiler (for compiling the SCSS file)
- Quarto (optional, for `.qmd` presentations)

### For Quarto Users (Recommended)

1. Clone or download this repository
2. Use the `pedp-quarto.scss` file in your Quarto presentations
3. No compilation needed - Quarto handles it automatically!

### For Vanilla Reveal.js Users

**Note:** The vanilla version (`pedp-reveal-theme.scss`) requires Reveal.js source files for compilation. For a simpler approach, consider using the Quarto version as a reference or creating a standalone CSS version.

1. Clone or download this repository
2. Ensure you have Reveal.js source files available
3. Compile the SCSS file to CSS:
   ```bash
   sass pedp-reveal-theme.scss pedp.css
   ```
4. Include the theme CSS in your HTML file:
   ```html
   <link rel="stylesheet" href="pedp.css" id="theme">
   ```
5. See `test-vanilla.html` for a complete example

### Using with Quarto

1. Create a Quarto presentation document (`.qmd`)
2. Add the theme to your YAML header (Quarto uses the SCSS file directly):
   ```yaml
   ---
   title: "Your Presentation Title"
   format:
     revealjs:
       theme: [default, pedp-quarto.scss]
   ---
   ```

3. See `test-quarto.qmd` for a complete example
4. Preview with: `quarto preview your-presentation.qmd`
5. Render to HTML: `quarto render your-presentation.qmd`

## Custom CSS Classes

### Accent Boxes

Create highlighted content boxes with different colors:

```html
<div class="accent-box green">
  <h3>Title</h3>
  <p>Content goes here</p>
</div>

<div class="accent-box blue">
  <h3>Title</h3>
  <p>Content goes here</p>
</div>
```

### Numbered Items

For numbered lists with large styled numbers:

```html
<div class="numbered-item">
  <span class="number">01.</span>
  <h3>Item Title</h3>
  <p>Item description</p>
</div>
```

### Timeline

Create timeline or roadmap visualizations:

```html
<div class="timeline">
  <div class="timeline-item">
    <h4>Q1 2025</h4>
    <p>Milestone description</p>
  </div>
  <div class="timeline-item">
    <h4>Q2 2025</h4>
    <p>Milestone description</p>
  </div>
</div>
```

### Two-Column Layout

```html
<div class="columns">
  <div class="column">
    <h3>Left Column</h3>
    <p>Content</p>
  </div>
  <div class="column">
    <h3>Right Column</h3>
    <p>Content</p>
  </div>
</div>
```

### Title Slide with Footer

```html
<section class="title-slide">
  <img src="assets/pedp-logo.svg" class="pedp-logo" alt="PEDP Logo">
  <h1>Your Presentation Title</h1>
  <p class="subtitle"><em>Subtitle or tagline</em></p>

  <div class="footer-bar">
    <div class="presentation-info">
      <h4>TITLE OF PRESENTATION</h4>
      <h4>DATE</h4>
    </div>
    <div class="presenter-info">
      <h4>NAME</h4>
      <h4>ORG</h4>
    </div>
  </div>
</section>
```

### Logo Corner

Add a small logo to the top-right corner of content slides:

```html
<img src="assets/pedp-logo.svg" class="logo-corner" alt="PEDP">
```

## File Structure

```
pedp-reveal-theme/
├── pedp-reveal-theme.scss    # Source SCSS file (for vanilla Reveal.js)
├── pedp-quarto.scss          # Quarto-specific SCSS file
├── pedp.css                  # Compiled CSS (generated, for vanilla use)
├── assets/
│   ├── pedp-logo.svg        # Standard logo
│   └── pedp-logo-light.svg  # Light version for dark backgrounds
├── README.md                 # This file
├── test-vanilla.html         # Vanilla Reveal.js example
└── test-quarto.qmd          # Quarto example
```

## Development

To modify the theme:

### For Vanilla Reveal.js
1. Edit `pedp-reveal-theme.scss`
2. Recompile: `sass pedp-reveal-theme.scss pedp.css`
3. Watch for changes: `sass --watch pedp-reveal-theme.scss:pedp.css`

### For Quarto
1. Edit `pedp-quarto.scss`
2. Quarto compiles SCSS automatically - no manual compilation needed
3. Preview changes: `quarto preview your-presentation.qmd`

## Customization

### Changing Colors

Edit the color variables at the top of `pedp-reveal-theme.scss`:

```scss
$backgroundColor: #F5F3F0;
$mainColor: #4A4A4A;
$linkColor: #71A895;
$accentGreenLight: #B8E6B8;
// ... etc
```

### Adjusting Typography

Modify font families and sizes:

```scss
$mainFont: 'Inter', 'Open Sans', sans-serif;
$heading1Size: 3.2em;
$heading2Size: 2.0em;
// ... etc
```

## Quarto-Specific Features

The theme includes special styling for Quarto callout blocks:

```markdown
::: {.callout-note}
## Note
This is a note callout
:::

::: {.callout-tip}
## Tip
This is a tip callout
:::
```

## Examples

See the included test files for complete examples:
- `test-vanilla.html` - Pure Reveal.js implementation
- `test-quarto.qmd` - Quarto presentation example

## License

This theme is provided as-is for use with PEDP presentations and related projects.

## Credits

Based on the Public Environmental Data Partners slide template. Theme developed for use with Reveal.js presentations.

## Support

For issues or questions about this theme, please refer to:
- [Reveal.js Documentation](https://revealjs.com/)
- [Quarto Documentation](https://quarto.org/docs/presentations/revealjs.html)
