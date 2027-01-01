"""Gives every page the shared DriveZone look: the stylesheet link and the site header.
Also keeps posts that are not about cars off the blog list (their pages still work).
Safe to run again. Runs in .github/workflows/product-carousel.yml, so new blog posts get it too.
Help: https://docs.github.com/actions"""
import pathlib, re
CSS = '<link rel="stylesheet" href="/assets/look.css?v=1">'
OFF_TOPIC = re.compile(r"dehumidifier|phone-case")
L = [("/#fit", "Find your fit"), ("/#fix", "Fix a problem"), ("/gear", "All gear"), ("/blog/", "Guides"), ("/uae/", "UAE"), ("/saudi/", "Saudi Arabia"), ("/about", "About")]
links = "".join(f'<a href="{h}">{t}</a>' for h, t in L)
HEADER = ('<header class="dz"><a class="logo" href="/"><img src="/icon-192.png" width="32" height="32" alt="DriveZone logo">DriveZone</a>'
          f'<nav aria-label="Main">{links}</nav><details><summary>Menu</summary><div>{links}</div></details></header>')
if __name__ == "__main__":
    n = 0
    for p in sorted(pathlib.Path(".").rglob("*.html")):
        if any(x.startswith(".") for x in p.parts) or p.name.startswith("google"):
            continue
        s0 = s = p.read_text(encoding="utf-8")
        if 'http-equiv="refresh"' in s or "<body" not in s:
            continue
        if "look.css" not in s:
            s = s.replace("</head>", CSS + "\n</head>", 1)
            s, k = re.subn(r'<header class="(?:header|site-header|bb-header)".*?</header>', lambda m: HEADER, s, count=1, flags=re.S)
            if not k:
                s = re.sub(r"(<body[^>]*>)", lambda m: m[1] + HEADER, s, count=1)
        if p.as_posix() == "blog/index.html":
            s = re.sub(r"<li><a href=\"([^\"]+)\">.*?</li>\n?", lambda m: "" if OFF_TOPIC.search(m[1]) else m[0], s, flags=re.S)
            i = s.find("<h2>All guides</h2>")
            s = re.sub(r"<p>\d+ guides, newest first:</p>", f'<p>{s[i:s.find("</ul>", i)].count("<li>")} guides, newest first:</p>', s)
        if s != s0:
            p.write_text(s, encoding="utf-8")
            n += 1
    print("pages updated:", n)
