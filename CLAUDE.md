# becky-makes-stuff

Website for Becky's prop making business for theatres. Visitors are very
non-technical: a few simple pages, big clear text, an obvious way to get in touch,
and a homely, handmade feel. Steven supplies the photos and the look.

- Plain HTML and CSS in `site/`, no build step, no framework. Only `site/` is published.
  Pages: `index.html` (home), `gallery.html`, `about.html`, `contact.html`, one
  `style.css`. The head and menu are repeated in each page, so change all four together.
- The look is a theatre props table: painted top, boxes marked out in white tape, prop
  names handwritten on cream tape. The background is Becky's favourite warm orange,
  #c34528 (matched to a book Steven sent), with white text. Bracketed text (class `gap`)
  marks missing content.
- The whole site is in the first person, as Becky (Steven, 23 December 2026), alt text
  included. `gallery.html` is titled "What I made recently".
- The home and about text is sample copy written from Steven's facts on 23 December 2026,
  for him and Becky to refine.
- Hosting matches stevenstills.com: GitHub Pages via `.github/workflows/deploy.yml` on
  push to `main` (Pages source set to GitHub Actions). The domain is beckymakesstuff.co.uk,
  bought on Cloudflare 23 December 2026, DNS there too. The custom domain is set in the
  repo's Pages settings, so no CNAME file is needed.
- HTTPS comes from Cloudflare, not GitHub (23 December 2026): the four A records and the
  `www` CNAME are Proxied, SSL/TLS mode is Full and Always Use HTTPS is on. Setting the
  records back to DNS only brings the browser security warning back.
- Photos: originals go in `photos/` (gitignored, never published). `uv run
  shrink_photos.py` makes web copies in `site/img/` and strips hidden data such as GPS
  location. Never publish an original. Crop out bystanders, children above all, with `CROPS`
  in that script. Never blur or retouch a photo: Steven had the blur taken off the pickaxe
  windows on 23 December 2026. Ask him before any crop. Steven's file names
  set the order: `prop-<n>` is one gallery section, `wip` means work in progress. Each photo needs alt text that says what it shows.
- Every word on the page comes from Steven or Becky. Never write copy for them.
- Personal repo: account `steven-stills-dev` (global CLAUDE.md section 0). Confirm every
  commit message with Steven; no AI attribution.
