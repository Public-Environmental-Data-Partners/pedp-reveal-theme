from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page()
    page.goto('http://localhost:7663')
    page.wait_for_load_state('networkidle')

    # Check footer and progress bar
    footer_info = page.evaluate('''() => {
        const footer = document.querySelector('.footer');
        const progress = document.querySelector('.progress');

        if (!footer || !progress) return null;

        const footerRect = footer.getBoundingClientRect();
        const progressRect = progress.getBoundingClientRect();
        const footerStyle = window.getComputedStyle(footer);
        const progressStyle = window.getComputedStyle(progress);

        return {
            footer: {
                bottom: footerRect.bottom,
                height: footerRect.height,
                left: footerRect.left,
                zIndex: footerStyle.zIndex,
                position: footerStyle.position
            },
            progress: {
                bottom: progressRect.bottom,
                height: progressRect.height,
                left: progressRect.left,
                width: progressRect.width,
                zIndex: progressStyle.zIndex,
                position: progressStyle.position
            },
            viewportHeight: window.innerHeight
        };
    }''')

    if footer_info:
        print('Footer info:')
        print(f"  Position: bottom={footer_info['footer']['bottom']:.1f}, height={footer_info['footer']['height']:.1f}")
        print(f"  Z-index: {footer_info['footer']['zIndex']}, position: {footer_info['footer']['position']}")
        print()
        print('Progress bar info:')
        print(f"  Position: bottom={footer_info['progress']['bottom']:.1f}, height={footer_info['progress']['height']:.1f}")
        print(f"  Width: {footer_info['progress']['width']:.1f}, left: {footer_info['progress']['left']:.1f}")
        print(f"  Z-index: {footer_info['progress']['zIndex']}, position: {footer_info['progress']['position']}")
        print()
        print(f"Viewport height: {footer_info['viewportHeight']}px")

        overlap = footer_info['footer']['bottom'] > footer_info['progress']['bottom']
        print(f"\nOverlap detected: {overlap}")

    browser.close()
