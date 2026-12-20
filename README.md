# Fungii Studio website

Static site for GitHub Pages. No build step on GitHub: the files in the repo are the site.

- `index.html` — the 3D site (three.js from `vendor/`, fonts from Google Fonts)
- `data/site.js` — every film, Playground concept, bio and contact detail, shared by the 3D site and `work/`
- `work/` — the readable version: `work/index.html` (all work, studio, contact), one page per film (`work/<id>.html`),
  `work/feed.xml` (RSS of new films). Browsers that cannot run the 3D site are sent here.
- `work/stories/<id>.md` — optional write-up for a film's page (see `work/stories/README.md`)
- `media/` — film files (`name.mp4` full film, `name-loop.mp4` short silent loop, `name.jpg` poster)
- `favicon.svg`, `apple-touch-icon.png`, `og.jpg` — tab icon, home-screen icon, link preview image
- `.nojekyll` — tells GitHub Pages to serve files as-is

Adding a film: add its block at the top of `work` in `data/site.js`, upload its media, then
`python3 tools/build-work.py` (rebuilds `work/` and `sitemap.xml`). After editing an inline `<script>` in
`index.html`, run `python3 tools/csp-rehash.py index.html`.
