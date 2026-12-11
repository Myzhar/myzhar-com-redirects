# myzhar.com redirects

The old WordPress website myzhar.com has moved to [myzhar.tech](https://myzhar.tech/).
This repository is served by GitHub Pages on myzhar.com and forwards every old address
to its related page on myzhar.tech.

- `blog/<old path>/index.html`: one page for each old post or page, with a canonical link
  and a redirect to the new page (JavaScript, plus an instant meta refresh without JavaScript).
- `404.html`: any other old address (photo attachments, tags, archives) is matched by its
  longest known prefix in `redirect.js`.
- Old addresses without a related page keep their path on myzhar.tech, where the 404 page
  searches the site for the words in the address.
- Each visit is counted in GoatCounter as an event with path `myzhar.com/<old path>`,
  the original referrer, and the destination in the title.

The full list is in [MAPPING.md](MAPPING.md). To change it, edit `tools/mapping.py`
and run `python3 build.py` from `tools/`.
