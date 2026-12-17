# Setup

1. Unzip. Upload everything, including the hidden `.github` folder, to the root of `Vasundharaaaa/Vasundharaaaa`, replacing `README.md` and `assets/`.
   The GitHub website can miss hidden folders, so the safest way is git: clone the repository, copy the files in, `git add -A`, commit, push.
2. In the repository, open Settings, Actions, General, Workflow permissions and choose "Read and write permissions".
3. Open Actions, "Refresh profile graphics", "Run workflow". It then runs daily.
4. To add email, edit the comment at the bottom of `README.md`.

**Editing text or projects:** change `scripts/build_art.py`, then run `npm i simple-icons@11` in a sibling folder named `b` and run `python scripts/build_art.py` (the banner has its own `scripts/build_banner.py`).

**Limits:** GitHub allows no scripts or hover effects. Animation is CSS inside SVG; the GitHub mobile app may show a still frame. Counts include private contributions only if you enable them on your profile.

Fonts: Cormorant Garamond and Jost (SIL Open Font License), converted to outlines. Icons: Simple Icons.
