from playwright.sync_api import sync_playwright
import json

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page()

    page.goto('http://localhost:7663')
    page.wait_for_load_state('networkidle')

    # Get detailed information about .columns and .accent-box elements
    columns_info = page.evaluate('''() => {
        const elements = document.querySelectorAll('.columns, .accent-box, .numbered-item');
        return Array.from(elements).map(el => {
            const rect = el.getBoundingClientRect();
            const style = window.getComputedStyle(el);
            return {
                selector: el.className,
                rect: {
                    top: rect.top,
                    left: rect.left,
                    bottom: rect.bottom,
                    right: rect.right,
                    width: rect.width,
                    height: rect.height
                },
                computedStyle: {
                    display: style.display,
                    position: style.position,
                    overflow: style.overflow,
                    maxHeight: style.maxHeight,
                    height: style.height,
                    paddingTop: style.paddingTop,
                    paddingBottom: style.paddingBottom,
                    marginTop: style.marginTop,
                    marginBottom: style.marginBottom,
                    gap: style.gap,
                    alignItems: style.alignItems
                },
                parentElement: el.parentElement?.className || 'none',
                viewportHeight: window.innerHeight,
                overflowsViewport: rect.bottom > window.innerHeight
            };
        });
    }''')

    print("=== .columns, .accent-box, .numbered-item Elements ===\n")
    for idx, el in enumerate(columns_info):
        if el['overflowsViewport']:
            print(f"Element {idx + 1}:")
            print(f"  Class: {el['selector']}")
            print(f"  Parent: {el['parentElement']}")
            print(f"  Position: top={el['rect']['top']:.1f}, bottom={el['rect']['bottom']:.1f}")
            print(f"  Height: {el['rect']['height']:.1f}px")
            print(f"  Viewport Height: {el['viewportHeight']}px")
            print(f"  Overflow Amount: {el['rect']['bottom'] - el['viewportHeight']:.1f}px")
            print(f"  Display: {el['computedStyle']['display']}")
            print(f"  Position: {el['computedStyle']['position']}")
            print(f"  Align Items: {el['computedStyle']['alignItems']}")
            print()

    # Check slide dimensions and positioning
    slide_info = page.evaluate('''() => {
        const slides = document.querySelectorAll('section.slide');
        const viewport = document.querySelector('.reveal-viewport');
        const revealDiv = document.querySelector('.reveal .slides');

        return {
            viewport: {
                width: viewport.offsetWidth,
                height: viewport.offsetHeight,
                scrollWidth: viewport.scrollWidth,
                scrollHeight: viewport.scrollHeight
            },
            slides: {
                width: revealDiv.offsetWidth,
                height: revealDiv.offsetHeight,
                transform: window.getComputedStyle(revealDiv).transform
            },
            slideCount: slides.length,
            slidePositions: Array.from(slides).slice(0, 3).map(slide => {
                const rect = slide.getBoundingClientRect();
                const style = window.getComputedStyle(slide);
                return {
                    id: slide.id,
                    className: slide.className,
                    left: rect.left,
                    top: rect.top,
                    width: rect.width,
                    height: rect.height,
                    position: style.position,
                    transform: style.transform
                };
            })
        };
    }''')

    print("\n=== Reveal.js Slide Configuration ===")
    print(f"Viewport: {slide_info['viewport']['width']}x{slide_info['viewport']['height']}px")
    print(f"Slides container: {slide_info['slides']['width']}x{slide_info['slides']['height']}px")
    print(f"Total slides: {slide_info['slideCount']}")
    print(f"\nFirst 3 slide positions:")
    for slide in slide_info['slidePositions']:
        print(f"  {slide['id'] or 'no-id'}: left={slide['left']:.0f}, top={slide['top']:.0f}, size={slide['width']:.0f}x{slide['height']:.0f}")

    # Check Quarto config
    quarto_config = page.evaluate('''() => {
        const reveal = window.Reveal;
        if (reveal) {
            const config = reveal.getConfig();
            return {
                width: config.width,
                height: config.height,
                margin: config.margin,
                minScale: config.minScale,
                maxScale: config.maxScale,
                center: config.center
            };
        }
        return null;
    }''')

    if quarto_config:
        print("\n=== Reveal.js Configuration ===")
        print(f"Configured Size: {quarto_config['width']}x{quarto_config['height']}px")
        print(f"Margin: {quarto_config['margin']}")
        print(f"Center: {quarto_config['center']}")
        print(f"Scale Range: {quarto_config['minScale']} - {quarto_config['maxScale']}")

    browser.close()
