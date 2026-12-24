import json, os, html, shutil
exec(open("mapping.py").read())
OUT = ".."
# Writes the site files into the repository root (run from tools/)
NEW = "https://myzhar.tech"
slugs = sorted({s for s in open("old_slugs.txt").read().split() if s})

def target(key):
    """Longest mapped prefix of key; None if nothing matches."""
    parts = key.strip("/").split("/") if key.strip("/") else []
    while True:
        k = "/".join(parts)
        if k in M and (k or not key.strip("/")): return M[k]
        if not parts: return None
        parts = parts[:-1]

# Same lookup in the browser, so attachment, tag and unknown URLs (404.html) work too.
JS = """(function () {
  var M = %s;
  var ROOT = %s;
  var old = location.pathname;
  var key = old.replace(/^\\/blog\\/?/, '').replace(/\\/+$/, '');
  if (old === '/' || old === '/index.html') key = '';
  else if (!/^\\/blog(\\/|$)/.test(old)) key = null;
  var top = old.replace(/^\\/+|\\/+$/g, '');
  var to = null;
  if (key !== null) {
    var parts = key ? key.split('/') : [];
    for (;;) {
      var k = parts.join('/');
      if (Object.prototype.hasOwnProperty.call(M, k) && (k || !key)) { to = M[k]; break; }
      if (!parts.length) break;
      parts.pop();
    }
  }
  if (key === null && Object.prototype.hasOwnProperty.call(ROOT, top)) to = ROOT[top];
  // No related page: keep the old path, so the myzhar.tech 404 page searches for its words
  // Same path on myzhar.tech: add the trailing slash, so Google doesn't see one more redirect
  var same = old;
  if (!/\\/$/.test(same) && !/\\.[A-Za-z0-9]+$/.test(same)) same += '/';
  var dest = 'https://myzhar.tech' + (to !== null ? to : same);
  var done = false;
  function go() { if (!done) { done = true; location.replace(dest); } }
  // Count the old address in GoatCounter (as an event), with the original referrer
  window.goatcounter = { no_onload: true };
  var s = document.createElement('script');
  s.async = true;
  s.src = 'https://myzhar.tech/assets/js/stats.js';
  s.setAttribute('data-goatcounter', 'https://myzhar.goatcounter.com/count');
  s.onload = function () {
    try {
      window.goatcounter.count({
        path: 'myzhar.com' + old,
        title: 'Old myzhar.com URL -> ' + (to !== null ? to : (key === null ? 'same path' : 'not found')),
        referrer: document.referrer,
        event: true
      });
    } catch (e) {}
    setTimeout(go, 150);
  };
  s.onerror = go;
  document.head.appendChild(s);
  setTimeout(go, 1500);
})();
""" % (json.dumps(M, sort_keys=True), json.dumps(ROOT, sort_keys=True))
open(os.path.join(OUT, "redirect.js"), "w").write(JS)

def page(dest, noindex=True):
    d = html.escape(dest, quote=True)
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Moved to myzhar.tech</title>
<meta name="robots" content="noindex">
<link rel="canonical" href="{d}">
<noscript><meta http-equiv="refresh" content="0; url={d}"></noscript>
<script src="/redirect.js"></script>
</head>
<body>
<p>This page has moved to <a href="{d}">{d}</a>.</p>
</body>
</html>
"""

rows = []
for s in [""] + slugs:
    t = target(s)
    dest = NEW + (t if t is not None else "/blog/" + s + "/")
    path = os.path.join(OUT, "blog", s) if s else os.path.join(OUT, "blog")
    os.makedirs(path, exist_ok=True)
    open(os.path.join(path, "index.html"), "w").write(page(dest))
    rows.append(("/blog/" + s + ("/" if s else ""), t))
open(os.path.join(OUT, "index.html"), "w").write(page(NEW + "/"))
open(os.path.join(OUT, "404.html"), "w").write(page(NEW + "/"))
open(os.path.join(OUT, "CNAME"), "w").write("myzhar.com\n")
open(os.path.join(OUT, ".nojekyll"), "w").write("")
open(os.path.join(OUT, "robots.txt"), "w").write("User-agent: *\nAllow: /\n")

mapped = [r for r in rows if r[1] is not None]
un = [r for r in rows if r[1] is None]
with open("../MAPPING.md", "w") as f:
    f.write("| Old myzhar.com URL | New myzhar.tech page |\n|---|---|\n")
    for o, t in sorted(rows):
        f.write(f"| `{o}` | {('`'+t+'`') if t else 'none: 404 search on myzhar.tech'} |\n")
print(len(rows), "pages,", len(mapped), "mapped,", len(un), "unmapped")
