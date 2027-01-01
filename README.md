# DriveZone Nexus: GitHub Pages site

Every file sits at the top level, so uploading them all together through GitHub's "Upload files" works.

## Pages
- index.html: home (drivezone.nexus/)
- about.html, contact.html, privacy.html, terms.html, affiliate-disclosure.html (served at /about, /contact, etc.)
- 404.html: page-not-found

## Before launch
- Social links: search `drivezonenexus` in the .html files and replace with your real Facebook, Instagram, X and YouTube URLs.

## After each upload
- Cloudflare > Caching > Purge Everything.

## Look and pages (Dec 2026)
- `assets/look.css` and `tools/apply_look.py` give every page the same header, font and colors. New pages get them from the Product carousel workflow.
- When you change `look.css`, raise the `?v=` number in `tools/apply_look.py` and in the pages, so Cloudflare serves the new file.
- `tools/apply_look.py` also keeps posts that are not about cars off the blog list. Their pages still work.
- `gear.html` (/gear) lists every partner product except stereos.
