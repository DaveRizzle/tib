"""Run against the packaged marketing preview, never a repository-root server."""
import os

from playwright.sync_api import sync_playwright, expect

BASE = os.environ.get("TIB_PREVIEW_URL", "http://127.0.0.1:4174")
BROWSER = os.environ.get("TIB_BROWSER_EXECUTABLE")
ROUTES = ["/", "/blog/", "/blog/plan-your-strength-training-week/",
          "/privacy-policy/", "/google-workspace-app/", "/google-workspace-app/privacy/"]
WIDTHS = [320, 390, 768, 1024, 1200, 1280, 1440, 1920]


def test_responsive_navigation():
    with sync_playwright() as p:
        browser = p.chromium.launch(executable_path=BROWSER)
        page = browser.new_page(reduced_motion="reduce")
        for route in ROUTES:
            for width in WIDTHS:
                page.set_viewport_size({"width": width, "height": 844})
                page.goto(BASE + route, wait_until="domcontentloaded")
                page.evaluate("document.fonts.ready")
                assert page.evaluate("document.documentElement.scrollWidth <= innerWidth"), (route, width, "page overflow")
                nav = page.locator("#navLinks")
                if not nav.count():
                    continue
                assert nav.count() == 1
                toggle = page.locator("#navToggle")
                if width > 1200:
                    expect(nav).to_be_visible()
                    expect(toggle).to_be_hidden()
                    continue
                expect(nav).to_be_hidden()
                assert nav.evaluate("e => e.getBoundingClientRect().height") == 0
                assert toggle.bounding_box()["height"] >= 44
                bars = toggle.locator('span')
                assert bars.count() == 3
                boxes = [bar.bounding_box() for bar in bars.all()]
                assert boxes[0]['x'] == boxes[1]['x'] == boxes[2]['x']
                assert boxes[0]['y'] < boxes[1]['y'] < boxes[2]['y']
                toggle.click()
                expect(toggle).to_have_attribute("aria-expanded", "true")
                expect(toggle).to_have_attribute("aria-label", "Close menu")
                expect(nav).to_be_visible()
                last = nav.locator("a").last
                last.scroll_into_view_if_needed()
                assert last.bounding_box()["y"] + last.bounding_box()["height"] <= 844
                nav.locator("a").first.focus()
                page.keyboard.press("Escape")
                expect(nav).to_be_hidden()
                expect(toggle).to_be_focused()
                page.keyboard.press("Tab")
                assert not nav.evaluate("e => e.contains(document.activeElement)")
                toggle.click()
                page.set_viewport_size({"width": 1440, "height": 844})
                expect(nav).to_be_visible()
                assert not nav.evaluate("e => e.inert")
                page.set_viewport_size({"width": width, "height": 844})
                expect(nav).to_be_hidden()
        # At large text sizes on a short phone, menu contents scroll, not clip.
        page.set_viewport_size({"width": 320, "height": 480})
        page.goto(BASE)
        page.evaluate("document.documentElement.style.fontSize='200%'")
        banner = page.locator('.tib-consent-banner')
        expect(banner).to_be_visible()
        assert banner.bounding_box()['y'] >= page.locator('header').bounding_box()['height']
        essential = banner.get_by_role('button', name='Essential only', exact=True)
        essential.scroll_into_view_if_needed()
        assert essential.bounding_box()['y'] + essential.bounding_box()['height'] <= 480
        essential.click()
        expect(banner).to_be_hidden()
        page.locator("#navToggle").click()
        last = page.locator("#navLinks a").last
        last.scroll_into_view_if_needed()
        assert last.bounding_box()["y"] + last.bounding_box()["height"] <= 480
        browser.close()


def test_without_javascript_navigation_is_available():
    with sync_playwright() as p:
        browser = p.chromium.launch(executable_path=BROWSER)
        page = browser.new_page(java_script_enabled=False, viewport={"width": 320, "height": 844})
        for route in ROUTES[:4]:
            page.goto(BASE + route)
            expect(page.locator("#navLinks")).to_be_visible()
            expect(page.locator("#navToggle")).to_be_hidden()
        browser.close()


if __name__ == '__main__':
    test_responsive_navigation()
    test_without_javascript_navigation_is_available()
    print('PASS: responsive navigation, keyboard, large-text consent and no-JS checks')
