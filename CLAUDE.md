# becky-makes-stuff

Website for Becky's prop making business for theatres. Visitors are very
non-technical: one simple page, big clear text, an obvious way to get in touch,
and a homely, handmade feel. Steven supplies the photos and the look.

- Plain HTML and CSS in `site/`, no build step, no framework. Only `site/` is published.
- Hosting matches stevenstills.com: GitHub Pages via `.github/workflows/deploy.yml` on
  push to `main` (Pages source set to GitHub Actions). The domain is beckymakesstuff.co.uk,
  bought on Cloudflare 23 December 2026, DNS there too. The custom domain is set in the
  repo's Pages settings, so no CNAME file is needed.
- Photos: originals go in `photos/` (gitignored, never published). Web copies go in
  `site/img/` via `sips -Z 1600 photos/<file> --out site/img/`, each with alt text that
  says what the prop is.
- Every word on the page comes from Steven or Becky. Never write copy for them.
- Personal repo: account `steven-stills-dev` (global CLAUDE.md section 0). Confirm every
  commit message with Steven; no AI attribution.
