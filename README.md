# Cao Thong Thai's Portfolio

A personal GitHub Pages site for my background, technical projects, and security write-ups. Built from scratch with HTML, CSS, a little JavaScript, and a Python static build with no third-party dependencies.

| What to edit | Where |
| --- | --- |
| Bio, education, skills, projects, and featured articles | `content/portfolio.toml` |
| Write-ups and their image captions | `content/writeups/`, one TOML file per article |
| Write-up images | `assets/writeups/` |
| Page layout | `templates/` |
| Light and dark themes | `assets/css/site.css` |
| Site generation and GitHub Pages workflow | `scripts/build.py` and `.github/workflows/pages.yml` |

Build with Python 3.11 or newer using `python scripts/build.py`. Preview the generated `dist/` folder with `python -m http.server 8000 --directory dist`. GitHub Pages uses the **GitHub Actions** publishing source.

To add an image to a write-up, place it in `assets/writeups/` and set `image` and `image_alt` in that article?s TOML file.
