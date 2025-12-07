from playwright.sync_api import sync_playwright
import json

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page()

    # Navigate to the Quarto preview
    page.goto('http://localhost:7663')
    page.wait_for_load_state('networkidle')

    # Take a full page screenshot
    page.screenshot(path='/tmp/quarto_preview.png', full_page=True)
    print("Screenshot saved to /tmp/quarto_preview.png")

    # Get viewport and document dimensions
    dimensions = page.evaluate('''() => {
        return {
            viewportWidth: window.innerWidth,
            viewportHeight: window.innerHeight,
            documentWidth: document.documentElement.scrollWidth,
            documentHeight: document.documentElement.scrollHeight,
            bodyHeight: document.body.scrollHeight
        }
    }''')
    print(f"\nPage dimensions: {json.dumps(dimensions, indent=2)}")

    # Check for elements that overflow the viewport horizontally
    overflow_check = page.evaluate('''() => {
        const elements = document.querySelectorAll('*');
        const viewportWidth = window.innerWidth;
        const overflowing = [];

        elements.forEach(el => {
            const rect = el.getBoundingClientRect();
            if (rect.right > viewportWidth || rect.left < 0) {
                overflowing.push({
                    tag: el.tagName,
                    id: el.id || null,
                    class: el.className || null,
                    right: rect.right,
                    left: rect.left,
                    width: rect.width
                });
            }
        });

        return overflowing.slice(0, 20); // Limit to first 20
    }''')

    if overflow_check:
        print(f"\nFound {len(overflow_check)} elements overflowing viewport:")
        for el in overflow_check[:10]:
            print(f"  - {el['tag']} (id={el['id']}, class={el['class']}): left={el['left']}, right={el['right']}, width={el['width']}")

    # Check for overlapping elements
    overlap_check = page.evaluate('''() => {
        const elements = Array.from(document.querySelectorAll('*')).filter(el => {
            const style = window.getComputedStyle(el);
            return style.position === 'absolute' || style.position === 'fixed';
        });

        const overlaps = [];

        for (let i = 0; i < elements.length; i++) {
            for (let j = i + 1; j < elements.length; j++) {
                const rect1 = elements[i].getBoundingClientRect();
                const rect2 = elements[j].getBoundingClientRect();

                // Check if rectangles overlap
                if (!(rect1.right < rect2.left ||
                      rect1.left > rect2.right ||
                      rect1.bottom < rect2.top ||
                      rect1.top > rect2.bottom)) {
                    overlaps.push({
                        element1: {
                            tag: elements[i].tagName,
                            id: elements[i].id || null,
                            class: elements[i].className || null,
                            position: {
                                top: rect1.top,
                                left: rect1.left,
                                bottom: rect1.bottom,
                                right: rect1.right
                            }
                        },
                        element2: {
                            tag: elements[j].tagName,
                            id: elements[j].id || null,
                            class: elements[j].className || null,
                            position: {
                                top: rect2.top,
                                left: rect2.left,
                                bottom: rect2.bottom,
                                right: rect2.right
                            }
                        }
                    });
                }
            }
        }

        return overlaps.slice(0, 10); // Limit to first 10
    }''')

    if overlap_check:
        print(f"\nFound {len(overlap_check)} overlapping positioned elements:")
        for overlap in overlap_check:
            print(f"\n  Overlap detected:")
            print(f"    Element 1: {overlap['element1']['tag']} (id={overlap['element1']['id']}, class={overlap['element1']['class']})")
            print(f"    Element 2: {overlap['element2']['tag']} (id={overlap['element2']['id']}, class={overlap['element2']['class']})")
    else:
        print("\nNo overlapping positioned elements found")

    # Check for elements that extend below the fold
    below_fold = page.evaluate('''() => {
        const viewportHeight = window.innerHeight;
        const elements = document.querySelectorAll('*');
        const belowFold = [];

        elements.forEach(el => {
            const rect = el.getBoundingClientRect();
            if (rect.bottom > viewportHeight && rect.top < viewportHeight) {
                belowFold.push({
                    tag: el.tagName,
                    id: el.id || null,
                    class: el.className || null,
                    top: rect.top,
                    bottom: rect.bottom,
                    height: rect.height
                });
            }
        });

        return belowFold.slice(0, 10);
    }''')

    if below_fold:
        print(f"\nFound {len(below_fold)} elements extending below the fold:")
        for el in below_fold[:5]:
            print(f"  - {el['tag']} (id={el['id']}, class={el['class']}): top={el['top']}, bottom={el['bottom']}, height={el['height']}")

    # Get z-index information for positioned elements
    zindex_info = page.evaluate('''() => {
        const elements = Array.from(document.querySelectorAll('*')).filter(el => {
            const style = window.getComputedStyle(el);
            return (style.position === 'absolute' || style.position === 'fixed') &&
                   el.getBoundingClientRect().width > 0 &&
                   el.getBoundingClientRect().height > 0;
        });

        return elements.map(el => {
            const style = window.getComputedStyle(el);
            const rect = el.getBoundingClientRect();
            return {
                tag: el.tagName,
                id: el.id || null,
                class: el.className || null,
                position: style.position,
                zIndex: style.zIndex,
                bounds: {
                    top: rect.top,
                    left: rect.left,
                    width: rect.width,
                    height: rect.height
                }
            };
        }).slice(0, 20);
    }''')

    if zindex_info:
        print(f"\nPositioned elements (with z-index):")
        for el in zindex_info:
            print(f"  - {el['tag']} (id={el['id']}, class={el['class']}): position={el['position']}, z-index={el['zIndex']}")

    browser.close()
