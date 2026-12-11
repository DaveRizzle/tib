# Mobile responsiveness — 9 December 2026

## Design rationale

Keep one navigation disclosure per page: a compact brand/toggle row on mobile,
and inline links when desktop space permits. Preserve each page's existing
light/dark palette, content, booking destinations and analytics; centralize
responsive behavior rather than duplicating another header.

## Component breakdown

```text
Public page
├── Header
│   ├── Home/logo link
│   ├── Menu disclosure button
│   └── Main navigation → section links + booking CTA
├── Page-specific content (including locally scrolling article tables)
└── Footer / consent controls
```

## Issue register

| ID | Evidence / reproduction | Repair | Status |
| --- | --- | --- | --- |
| NAV-01 | Homepage at 390px: one `.nav-links` element, not two; closed panel measures 17px because max-height:0 retains 8px top/bottom padding and border. | Closed enhanced panel uses display:none, contributing zero height. | Fixed locally |
| NAV-02 | Closed mobile links remain rendered and focusable despite clipped content. | display:none and inert synchronize with disclosure state. | Fixed locally |
| NAV-03 | Homepage toggle always says Open menu, and lacks aria-controls; Escape has no close behavior. | Shared ARIA state, labelled main navigation, Escape restores toggle focus. | Fixed locally |
| NAV-04 | Independent page breakpoints and fixed 340/420px menu caps can clip links at large text/short viewport sizes. | Shared 1200px breakpoint, header-relative positioning, viewport-bounded scrollable disclosure. | Fixed locally |
| NAV-05 | Menu toggle has an undersized hit area; closed menu remains unusable when JavaScript fails. | 44px minimum control target; unenhanced links remain visible. | Fixed locally |
| NAV-06 | Open state can survive a desktop/mobile resize or focus movement outside the header. | Reset on breakpoint change; close on outside click/focus leave. | Fixed locally |
| NAV-07 | Blog templates use block-layout hamburger bars while the shared toggle uses flex; bars could appear side by side. | Shared column layout, existing 5px gap, reset legacy margins; regression assertions check all three bars. | Fixed locally |
| CONSENT-01 | At 320×480 with 200% root text size, the consent banner grows above the viewport and covers navigation. | Viewport-bounded scrollable banner, preserving header space and access to consent actions. No consent logic changed. | Fixed locally |

## State matrix

| Component | States and behavior |
| --- | --- |
| Mobile menu | Closed: no occupied space or keyboard stops. Open: links visible and scrollable. Escape: close and focus toggle. Outside click/focus leave: close. |
| Desktop menu | Links always visible, toggle hidden, inert removed. |
| Toggle | Open/Close accessible label, aria-expanded and aria-controls; visible focus outline. |
| Resize / large text | Close stale disclosure on breakpoint change; short screens scroll within the menu. |
| JavaScript unavailable/loading | Links remain visible in normal flow; unusable toggle is hidden until enhancement runs. |
| Missing header markup | Enhancer exits safely; content remains usable. |
| Empty/loading/error/success data | Not applicable: navigation is static, not a fetched collection. No spinners or invented disabled states. |

## Token mapping

| Token | Existing design source / requirement |
| --- | --- |
| --nav-height | Existing 74px header |
| --nav-space-sm / --nav-space-lg / --nav-gap | Existing 8px / 24px / 28px spacing |
| --nav-target | 44px minimum interactive target |
| --nav-focus-width | 3px focus ring, matching the maintained Google app pages |
| --nav-icon-gap | Existing 5px hamburger-bar gap |
| --tib-consent-inset / --tib-consent-header-space | Existing 16px/8px banner inset and shared 74px header reservation |
| currentColor / --line | Inherit page-specific foreground and border palette |
| 1200px breakpoint | Existing homepage breakpoint, shared with the disclosure controller |

## Implementation

- [Navigation CSS](../assets/tib-navigation.css): scoped layout/state adapter.
- [Navigation controller](../assets/tib-navigation.js): enhances the existing
  click handlers; does not add a second click toggler or duplicate navigation.
- [Release adapter](../tools/include-responsive-assets.mjs): loads shared assets
  in packaged home/blog/article/privacy routes, without editing legacy exports.
- [Responsive checks](test_responsive_navigation.py): six routes at 320, 390,
  768, 1024, 1200, 1280, 1440 and 1920 CSS pixels; keyboard, resize, no-JS and
  200% root text size on a 320×480 viewport.
- [Consent CSS](../assets/tib-consent.css): scrollable banner at large text sizes.

The site is static HTML/CSS/JavaScript. Introducing React solely for a header
repair would add a second rendering system without improving this interaction.

## Accessibility notes

- Native button and nav semantics; no application-menu roles or focus trap.
- Hidden links leave the focus order; Escape returns focus to the disclosure.
- Focus outline inherits the page's text color, preserving light/dark context.
- No max-height animation; reduced-motion disables header transitions and smooth scrolling.
- Article tables keep their existing labelled, focusable horizontal scroll regions.
- This is a targeted responsive/navigation check, not certification of every page against all WCAG criteria.

## Scope and review

## Verification results

- PASS: six maintained routes × eight viewport widths (48 combinations),
  document overflow, hidden-menu dimensions, hamburger geometry, keyboard
  focus, disclosure state and desktop/mobile resizing.
- PASS: four shared-header routes without JavaScript.
- PASS: 320×480 viewport with 200% root text, scrollable consent actions and menu.
- PASS: existing consent desktop/mobile/GPC/expiry/network/legacy-route matrix
  against the local Cloudflare runtime.
- PASS: article permanent redirects, canonical URL, internal links and sitemap
  against the local Cloudflare runtime.
- PASS: six JavaScript measurement regression tests, JavaScript/shell syntax,
  release packaging and whitespace checks.
- Visually inspected the article's closed/open mobile navigation at 390px.

Re-run with the QA Python environment (Playwright installed):

```sh
TIB_PREVIEW_URL=http://127.0.0.1:4175 python qa/test_responsive_navigation.py
TIB_PREVIEW_URL=http://127.0.0.1:4175 python qa/test_cookie_consent.py
TIB_PREVIEW_URL=http://127.0.0.1:4175 python qa/test_blog_publication.py
node --test qa/test_blog_measurement.mjs
```

## Review scope

Routes: home, blog index, published strength-planning article, website privacy,
Google app overview and Google-data privacy. The Google app pages retain their
short wrapping navigation. Archived WordPress routes are not hand-edited.
The article template remains unpublished; packaging applies the adapter only
to the explicitly published routes.

Preview: http://127.0.0.1:4174/ (packaged website, not the repository root).
Cloudflare runtime preview: http://127.0.0.1:4175/ (also executes legacy-route
consent injection and article redirect rules). The simple server on 4174 cannot
validate those server-side behaviors.
No production deployment is included in this change.
