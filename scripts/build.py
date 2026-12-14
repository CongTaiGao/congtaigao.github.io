"""Build the portfolio from local TOML content and HTML templates."""

from datetime import date
from html import escape
from pathlib import Path
import re
import shutil
from string import Template
from tempfile import TemporaryDirectory
import tomllib


ROOT = Path(__file__).resolve().parents[1]
BUILD_MARKER = ".portfolio-build"
NAVIGATION = (("Home", ""), ("About", "about/"), ("Write-ups", "writeups/"))


def load_toml(path):
    with path.open("rb") as source:
        return tomllib.load(source)


def render(template, **values):
    source = (ROOT / "templates" / f"{template}.html").read_text(encoding="utf-8")
    return Template(source).substitute(values)


def write_html(output, path, html):
    destination = output / path
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(html, encoding="utf-8")


def date_label(value):
    return f"{value:%b} {value.day}, {value.year}"


def read_writeups(collections):
    posts = {}
    for path in sorted((ROOT / "content" / "writeups").glob("*.toml")):
        post = load_toml(path)
        if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", path.stem):
            raise ValueError(f"{path.name}: use a lowercase filename with hyphens.")
        if type(post["date"]) is not date or post["collection"] not in collections:
            raise ValueError(f"{path.name}: use a TOML date and a known collection.")
        posts[path.stem] = {**post, "slug": path.stem}
    return dict(sorted(posts.items(), key=lambda item: (-item[1]["date"].toordinal(), item[0])))


def render_sections(sections):
    markup = []
    for section in sections:
        paragraphs = "".join(
            f"<p>{escape(paragraph.strip())}</p>"
            for paragraph in section["text"].split("\n\n")
            if paragraph.strip()
        )
        figures = []
        for figure in section.get("images", []):
            image_path = Path(figure["src"])
            resolved_image = (ROOT / image_path).resolve()
            writeup_root = (ROOT / "assets" / "writeups").resolve()
            if not resolved_image.is_relative_to(writeup_root) or not resolved_image.is_file():
                raise ValueError(f"Section image must exist in assets/writeups: {figure['src']}")
            alt = escape(figure["alt"], quote=True)
            caption = escape(figure.get("caption", figure["alt"]))
            figures.append(
                f'<figure class="article-figure"><img src="../../{escape(image_path.as_posix(), quote=True)}" '
                f'alt="{alt}" loading="lazy"><figcaption>{caption}</figcaption></figure>'
            )
        markup.append(
            f"<section><h2>{escape(section['heading'])}</h2>{paragraphs}{''.join(figures)}</section>"
        )
    return "\n".join(markup)


def render_entry(post, base="", label=""):
    return render(
        "entry",
        href=f"{base}{post['slug']}/",
        context=f'<p class="meta">{escape(label)}</p>' if label else "",
        title=escape(post["title"]),
        summary=escape(post["summary"]),
        date=date_label(post["date"]),
        iso_date=post["date"].isoformat(),
    )


def render_page(output, profile, path, body, title, active=None, description=None, root=None):
    if root is None:
        root = "../" * len(Path(path).parent.parts) or "./"
    navigation = []
    for label, route in NAVIGATION:
        current = ""
        if route == active:
            mode = "page" if path == f"{route}index.html" else "location"
            current = f' aria-current="{mode}"'
        navigation.append(f'<a href="{root}{route}"{current}>{label}</a>')

    site_name = escape(profile["name"])
    site_title = escape(profile["site_title"])
    html = render(
        "base",
        title=f"{escape(title)} | {site_title}" if title else site_title,
        description=escape(description or profile["site_description"]),
        root=root,
        name=site_name,
        site_title=site_title,
        github=escape(profile["github_url"]),
        navigation="\n        ".join(navigation),
        body=body,
    )
    write_html(output, path, html)


def render_home(output, profile, posts):
    projects = "".join(
        render(
            "project",
            name=escape(project["name"]),
            context=escape(project["context"]),
            description=escape(project["description"]),
            tools=escape(" · ".join(project["tools"])),
            url=escape(project["url"]),
        )
        for project in profile["projects"]
    )
    featured = "".join(
        render_entry(posts[slug], "writeups/", profile["collections"][posts[slug]["collection"]])
        for slug in profile["featured_writeups"]
    )
    fields = ("headline", "name", "intro", "university", "degree")
    home = render(
        "home",
        **{field: escape(profile[field]) for field in fields},
        projects=projects,
        featured=featured,
        github=escape(profile["github_url"]),
    )
    render_page(output, profile, "index.html", home, title="", active="")


def render_about(output, profile):
    skills = []
    for group in profile["skills"]:
        items = "".join(f"<li>{escape(item)}</li>" for item in group["items"])
        skills.append(f'<h3>{escape(group["heading"])}</h3><ul class="skills-list">{items}</ul>')
    html = render("about", about_sections=render_sections(profile["about"]), skills="\n".join(skills))
    render_page(output, profile, "about/index.html", html, title="About", active="about/")


def render_writeups(output, profile, posts):
    collection_links = []
    collection_sections = []
    for collection, name in profile["collections"].items():
        group = [post for post in posts.values() if post["collection"] == collection]
        if not group:
            continue
        collection_links.append(f'<li><a href="#{collection}">{escape(name)}</a></li>')
        collection_sections.append(
            render(
                "collection",
                id=collection,
                label=escape(name),
                count=f"{len(group)} " + ("article" if len(group) == 1 else "articles"),
                entries="".join(render_entry(post) for post in group),
            )
        )

    html = render("writeups", collection_links="".join(collection_links), collections="\n".join(collection_sections))
    render_page(output, profile, "writeups/index.html", html, title="Write-ups", active="writeups/")
    write_redirect(output, "archive/index.html", "../writeups/")

    for slug, post in posts.items():
        image = ""
        if post.get("image"):
            image_path = Path(post["image"])
            resolved_image = (ROOT / image_path).resolve()
            if not resolved_image.is_relative_to(ROOT / "assets" / "writeups") or not resolved_image.is_file():
                raise ValueError(f"{slug}: image must exist in assets/writeups.")
            caption = escape(post["image_alt"])
            image = (
                f'<figure class="article-figure"><img src="../../{escape(image_path.as_posix(), quote=True)}" '
                f'alt="{caption}" loading="lazy"><figcaption>{caption}</figcaption></figure>'
            )
        article = render(
            "writeup",
            image=image,
            title=escape(post["title"]),
            summary=escape(post["summary"]),
            collection=escape(profile["collections"][post["collection"]]),
            collection_id=post["collection"],
            date=date_label(post["date"]),
            iso_date=post["date"].isoformat(),
            sections=render_sections(post["sections"]),
        )
        render_page(
            output, profile, f"writeups/{slug}/index.html", article,
            title=post["title"], active="writeups/", description=post["summary"],
        )
        write_redirect(output, f"posts/{slug}/index.html", f"../../writeups/{slug}/")


def write_redirect(output, old_path, new_url):
    write_html(
        output,
        old_path,
        '<!doctype html><html lang="en"><meta charset="utf-8">\n'
        f'<meta http-equiv="refresh" content="0; url={new_url}">\n'
        f'<title>Page moved</title><p><a href="{new_url}">Go to the new page</a></p></html>\n',
    )


def main():
    profile = load_toml(ROOT / "content" / "portfolio.toml")
    posts = read_writeups(profile["collections"])
    destination = ROOT / "dist"
    if destination.resolve() != destination or destination.is_symlink():
        raise SystemExit("The build destination must be inside the repository.")
    if destination.exists() and not (destination / BUILD_MARKER).is_file():
        raise SystemExit("dist already exists and was not created by this build.")

    with TemporaryDirectory(prefix=".portfolio-", dir=ROOT) as temp:
        output = Path(temp) / "dist"
        shutil.copytree(ROOT / "assets", output / "assets")
        render_home(output, profile, posts)
        render_about(output, profile)
        render_writeups(output, profile, posts)
        render_page(output, profile, "404.html", render("404"), title="Page not found", root="/")
        (output / BUILD_MARKER).touch()
        (output / ".nojekyll").touch()
        if destination.exists():
            shutil.rmtree(destination)
        output.rename(destination)

    print(f"Built Home, About, Write-ups, and {len(posts)} articles in {destination}")


if __name__ == "__main__":
    main()
