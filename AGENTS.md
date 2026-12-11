# AGENTS.md

Static marketing site for The Infinite Body (strength coaching). Live hosting is **Cloudflare Pages** (project `tib-marketing`, wrangler account `David.robertson67@gmail.com's Account`) — the README's "GitHub Pages" claim is stale.

## Two homepages (critical)
- `index.html` — old static WordPress (Avada) export. This was the previous live version; now replaced by V2.
- `index-v2.html` — new hand-coded homepage (embedded CSS, fonts via Google, local `assets/` favicon/logos). Now live as the main site; promoted from branch `feat/new-homepage`.

## Booking link status
All live pages use Google Appointment Schedules: `https://calendar.app.google/ZyW4qWin1iDgaxhX6` (bound to the admin@theinfinitebody.com Workspace calendar; swapped from Calendly in commit `6364e2b`). The correct booking link is now implemented throughout the site.

## Don't hand-edit scraped WordPress directories
`wp-content/`, `wp-includes/`, `wp-json/`, `work-with-me/`, `privacy-policy/`, `404_not_found/`, `feed/`, `author/` are raw exports of the site at `www.theinfinitebody.com` (absolute URLs to it, ~15 MB). Content changes belong in the WordPress CMS; edits here are re-scrapes, not hand-maintained.

## Other conventions
- GA tag `G-NSJ5MNTZNF` (gtag) is present on every page.
- Changes ship as feature/chore branches merged to `main` via PRs (see `chore/swap-booking-link`, `chore/cloudflare-pages-migration`).
- Deploy only through `sh tools/deploy-site.sh --branch=main`. It assembles the
  public release with `tools/package-site.sh`, which promotes `index-v2.html`
  to the required root `index.html`, then uploads that release to Cloudflare
  Pages project `tib-marketing`. Never deploy the repository root directly.

## Neutral training branding — explicit user preference

- Use neutral descriptive terminology, not third-party training-system branding,
  unless David explicitly requests that reference for the current task.
- The only standing exception is original exercise-library videos and their
  necessary source/creator identification. Do not extend this exception to
  programme, circuit or calculation labels or general marketing copy.
- Apply this rule to new website copy, identifiers, comments, documentation,
  generated assets, commits and public GitHub PR/issue text. Do not add the
  excluded brand name to a public policy file merely to describe this rule.
- Review public-source and release-asset text before publication. Do not imply
  TIB authored third-party material or remove required licence/copyright notices;
  flag any attribution conflict for David before publishing.
- Do not rewrite history or erase historical provenance without authorization.

## Release reconciliation — persistent instruction

- Never report that GitHub, testing and production are aligned without checking
  remote commit IDs, each environment's deployed version and smoke-test results.
  A local commit, successful push or successful upload alone is not proof.
- Preserve unrelated working-copy changes. Commit scoped changes to a review
  branch, push it to GitHub and open a PR; report anything still local-only.
- Testing may intentionally be ahead of production during review. Record the
  candidate commit, tested URL, deployment ID (if hosted), results and pending
  differences. Distinguish local previews from hosted staging.
- Production promotion requires user approval. Promote the reviewed release
  from a clean, GitHub-backed checkout using the documented packaging workflow;
  never deploy an uncommitted working directory or mix unrelated app changes.
- After promotion, verify the production and testing release provenance and
  smoke-test navigation, mobile layout, consent, article/booking links and direct
  route reloads. Account for intended environment-specific configuration; do not
  overwrite credentials, account settings or database data to make them match.
- Record deployed commit IDs, deployment URLs/IDs and verification outcomes in
  the PR/release handoff. If there is drift or a failed check, state it explicitly
  and reconcile it within the authorized scope before claiming completion.
- These instructions require verification; they are not automated deployment
  enforcement. Do not promise that environments can never drift.
