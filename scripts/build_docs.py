#!/usr/bin/env python3
"""Documentation pipeline (MA-A-006).

Publishes the specification, the model and the catalog as a static site in
site/. The site is a build artefact: it is gitignored, it is reproduced from
the repository, and `scripts/validate.py` rebuilds it and checks its
invariants rather than committing it.

What this tool does:

  * renders README.md as index.html;
  * renders every docs/specification/*.md as specification/<stem>.html;
  * renders docs/machine-assets-task-register.md as register.html;
  * renders every model/**/*.yaml as model/<path>.html, as source with its
    heading comment, because the model is data and a data page should show the
    data;
  * renders catalog entities and every derived table as catalog pages, the
    derived tables as HTML tables;
  * copies assets/figures/ so the figure references resolve;
  * rewrites links between repository files to links between site pages.

The renderer is a deliberate subset: headings, paragraphs, emphasis, inline
code, code fences, blockquotes, lists and Markdown tables. A construct outside
the subset renders as text. The alternative, a dependency on a full Markdown
library, would make the published documentation depend on a package the
repository does not otherwise need.

Usage:
    python3 scripts/build_docs.py            # build into site/
    python3 scripts/build_docs.py --check    # build into a temp dir and verify
"""
from __future__ import annotations

import argparse
import html
import pathlib
import re
import shutil
import sys
import tempfile

try:
    import yaml
except ImportError:  # pragma: no cover
    sys.exit("PyYAML is required: pip install pyyaml")

ROOT = pathlib.Path(__file__).resolve().parent.parent
SITE = ROOT / "site"
FIGURES = ROOT / "assets" / "figures"

# Links to repository files that are not published pages point back to the
# repository, so a reader of the site can still reach scripts, governance and
# research material that the site does not render.
REPO_BLOB = "https://github.com/Digital-AI-Employee/digital-employee/blob/main/"
REPO_TREE = "https://github.com/Digital-AI-Employee/digital-employee/tree/main/"

INLINE_CODE = re.compile(r"`([^`]+)`")
BOLD = re.compile(r"\*\*([^*]+)\*\*")
ITALIC = re.compile(r"\*([^*\n]+)\*")
LINK = re.compile(r"\[([^\]]+)\]\(([^)]+)\)")
IMAGE = re.compile(r"!\[([^\]]*)\]\(([^)]+)\)")

STYLE = """
body { font-family: Georgia, serif; max-width: 60rem; margin: 2rem auto; padding: 0 1rem;
       line-height: 1.5; color: #1a1a1a; }
h1 { border-bottom: 2px solid #1a3a5c; padding-bottom: 0.2rem; }
h2 { border-bottom: 1px solid #ccc; padding-bottom: 0.15rem; margin-top: 2rem; }
code, pre { font-family: ui-monospace, Menlo, monospace; background: #f4f4f4; }
pre { padding: 0.8rem; overflow-x: auto; font-size: 0.85rem; }
table { border-collapse: collapse; width: 100%; font-size: 0.9rem; }
th, td { border: 1px solid #bbb; padding: 0.35rem 0.5rem; vertical-align: top; text-align: left; }
th { background: #eef2f6; }
nav { margin: 1rem 0 2rem; padding: 0.8rem; background: #f4f4f4; }
nav a { margin-right: 1rem; }
img { max-width: 100%; }
blockquote { border-left: 3px solid #ccc; margin-left: 0; padding-left: 1rem; color: #444; }
"""


def split_row(line: str) -> list[str]:
    return [c.strip() for c in line.strip().strip("|").split("|")]


def is_separator(line: str) -> bool:
    cells = split_row(line)
    return bool(cells) and all(re.fullmatch(r":?-{2,}:?", c) for c in cells)


def inline(text: str, link_map: dict[str, str]) -> str:
    out = html.escape(text, quote=False)
    def img_sub(m: re.Match) -> str:
        target = link_map.get(m.group(2), m.group(2))
        return f'<img src="{html.escape(target)}" alt="{html.escape(m.group(1))}">'
    def link_sub(m: re.Match) -> str:
        target = link_map.get(m.group(2), m.group(2))
        return f'<a href="{html.escape(target)}">{m.group(1)}</a>'
    out = IMAGE.sub(img_sub, out)
    out = LINK.sub(link_sub, out)
    out = BOLD.sub(r"<strong>\1</strong>", out)
    out = ITALIC.sub(r"<em>\1</em>", out)
    out = INLINE_CODE.sub(r"<code>\1</code>", out)
    return out


def render_markdown(text: str, link_map: dict[str, str]) -> str:
    lines = text.splitlines()
    out: list[str] = []
    i = 0
    while i < len(lines):
        line = lines[i]
        stripped = line.strip()
        if stripped.startswith("```"):
            buf: list[str] = []
            i += 1
            while i < len(lines) and not lines[i].strip().startswith("```"):
                buf.append(lines[i])
                i += 1
            i += 1
            out.append("<pre><code>" + html.escape("\n".join(buf)) + "</code></pre>")
            continue
        if stripped.startswith("|") and i + 1 < len(lines) and is_separator(lines[i + 1]):
            header = split_row(line)
            rows: list[list[str]] = []
            i += 2
            while i < len(lines) and lines[i].strip().startswith("|"):
                rows.append(split_row(lines[i]))
                i += 1
            parts = ["<table><thead><tr>"]
            parts += [f"<th>{inline(c, link_map)}</th>" for c in header]
            parts.append("</tr></thead><tbody>")
            for row in rows:
                parts.append("<tr>" + "".join(f"<td>{inline(c, link_map)}</td>" for c in row) + "</tr>")
            parts.append("</tbody></table>")
            out.append("".join(parts))
            continue
        if stripped.startswith("#"):
            level = len(stripped) - len(stripped.lstrip("#"))
            level = min(level, 6)
            out.append(f"<h{level}>{inline(stripped.lstrip('#').strip(), link_map)}</h{level}>")
            i += 1
            continue
        if stripped.startswith(">"):
            buf = []
            while i < len(lines) and lines[i].strip().startswith(">"):
                buf.append(lines[i].strip().lstrip(">").strip())
                i += 1
            out.append(f"<blockquote><p>{inline(' '.join(buf), link_map)}</p></blockquote>")
            continue
        if re.match(r"^\s*(?:[-*+]|\d+\.)\s+", line):
            ordered = bool(re.match(r"^\s*\d+\.", line))
            tag = "ol" if ordered else "ul"
            items = []
            while i < len(lines) and re.match(r"^\s*(?:[-*+]|\d+\.)\s+", lines[i]):
                items.append(re.sub(r"^\s*(?:[-*+]|\d+\.)\s+", "", lines[i]))
                i += 1
            out.append(f"<{tag}>" + "".join(f"<li>{inline(c, link_map)}</li>" for c in items) + f"</{tag}>")
            continue
        if stripped:
            buf = [stripped]
            i += 1
            while i < len(lines) and lines[i].strip() and not re.match(
                r"^\s*(?:#{1,6}\s|\|>|(?:[-*+]|\d+\.)\s|```)", lines[i]):
                buf.append(lines[i].strip())
                i += 1
            out.append(f"<p>{inline(' '.join(buf), link_map)}</p>")
            continue
        i += 1
    return "\n".join(out)


def page(title: str, body: str, depth: int, nav: str) -> str:
    prefix = "../" * depth
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)} - digital-employee</title>
<style>{STYLE}</style>
</head>
<body>
{nav.replace("NAVPREFIX", prefix)}
{body}
</body>
</html>
"""


def rel_href(from_page: str, to_page: str) -> str:
    import posixpath
    from_dir = str(pathlib.PurePosixPath(from_page).parent)
    return posixpath.relpath(to_page, from_dir if from_dir != "." else ".")


def build(out_dir: pathlib.Path) -> dict[str, pathlib.Path]:
    """Build the site; return {site-relative path: file}."""
    if out_dir.exists():
        shutil.rmtree(out_dir)
    out_dir.mkdir(parents=True)

    # Site page inventory: site-relative path -> (source, kind)
    spec_pages = {
        f"specification/{p.stem}.html": p
        for p in sorted((ROOT / "docs" / "specification").glob("*.md"))
    }
    model_pages = {
        f"model/{p.relative_to(ROOT / 'model').with_suffix('.html')}": p
        for p in sorted((ROOT / "model").rglob("*.yaml"))
    }
    model_pages.update({
        f"model/{p.relative_to(ROOT / 'model').with_suffix('.html')}": p
        for p in sorted((ROOT / "model").rglob("*.json"))
    })
    catalog_pages = {
        f"entities/{p.relative_to(ROOT / 'entities').with_suffix('.html')}": p
        for p in sorted((ROOT / "entities").rglob("*.yaml"))
    }
    derived_pages = {
        f"derived/{p.relative_to(ROOT / 'docs' / 'derived').with_suffix('.html')}": p
        for p in sorted((ROOT / "docs" / "derived").rglob("*.yaml"))
    }

    nav_pages = [("index.html", "Home"), ("register.html", "Register")] + [
        (p, path.stem) for p, path in sorted(spec_pages.items())
    ]
    nav = ("<nav>" + "".join(
        f'<a href="NAVPREFIX{href}">{html.escape(label)}</a>' for href, label in nav_pages[:8]
    ) + "</nav>")

    written: dict[str, pathlib.Path] = {}

    def write(rel: str, content: str) -> None:
        target = out_dir / rel
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(content, encoding="utf-8")
        written[rel] = target

    def links_for(page_rel: str, source: pathlib.Path) -> dict[str, str]:
        """Map the raw link targets of this source file to site-relative hrefs."""
        source_dir = source.parent
        all_pages = {"index.html": ROOT / "README.md",
                     "register.html": ROOT / "docs" / "machine-assets-task-register.md"}
        all_pages.update({v: s for v, s in spec_pages.items()})
        all_pages.update({v: s for v, s in model_pages.items()})
        all_pages.update({v: s for v, s in catalog_pages.items()})
        all_pages.update({v: s for v, s in derived_pages.items()})
        text = source.read_text(encoding="utf-8") if source.suffix == ".md" else ""
        final: dict[str, str] = {}
        for match in list(LINK.finditer(text)) + list(IMAGE.finditer(text)):
            raw = match.group(2)
            if raw.startswith(("http://", "https://", "#", "mailto:")):
                continue
            target = raw.split("#")[0]
            anchor = "#" + raw.split("#")[1] if "#" in raw else ""
            if not target:
                continue
            resolved = (source_dir / target).resolve()
            if (resolved.is_relative_to(FIGURES.resolve())
                    and resolved.suffix.lower() in (".png", ".jpg", ".jpeg", ".webp", ".svg")):
                final[raw] = rel_href(page_rel, f"figures/{resolved.name}") + anchor
                continue
            for target_rel, target_source in all_pages.items():
                if resolved == target_source.resolve():
                    final[raw] = rel_href(page_rel, target_rel) + anchor
                    break
            else:
                if resolved.exists() and resolved.is_relative_to(ROOT):
                    relative = resolved.relative_to(ROOT).as_posix()
                    base = REPO_TREE if resolved.is_dir() else REPO_BLOB
                    final[raw] = base + relative + anchor
        return final

    def render_md_page(source: pathlib.Path, page_rel: str, title: str, depth: int) -> None:
        link_map = links_for(page_rel, source)
        body = render_markdown(source.read_text(encoding="utf-8"), link_map)
        write(page_rel, page(title, body, depth, nav))

    # Index and register
    render_md_page(ROOT / "README.md", "index.html", "Digital Employee", 0)
    render_md_page(ROOT / "docs" / "machine-assets-task-register.md",
                   "register.html", "Machine-assets task register", 0)

    # Specification
    for page_rel, source in spec_pages.items():
        render_md_page(source, page_rel, source.stem.replace("specification-", ""), 1)

    # Model: data pages showing the data.
    for page_rel, source in model_pages.items():
        body = (f"<h1>{html.escape(source.relative_to(ROOT).as_posix())}</h1>"
                f"<pre><code>{html.escape(source.read_text(encoding='utf-8'))}</code></pre>")
        write(page_rel, page(source.stem, body, page_rel.count("/"), nav))

    # Catalog: entities and derived tables.
    for page_rel, source in list(catalog_pages.items()) + list(derived_pages.items()):
        rel_source = source.relative_to(ROOT).as_posix()
        body_parts = [f"<h1>{html.escape(rel_source)}</h1>"]
        data = yaml.safe_load(source.read_text(encoding="utf-8"))
        if isinstance(data, dict) and data.get("type") == "de:DerivedTable":
            body_parts.append(f"<p>{html.escape(data.get('name', ''))}</p>")
            columns = data.get("columns") or []
            rows = data.get("rows") or []
            parts = ["<table><thead><tr>"] + [f"<th>{html.escape(c)}</th>" for c in columns]
            parts.append("</tr></thead><tbody>")
            for row in rows:
                parts.append("<tr>" + "".join(
                    f"<td>{html.escape(str(row.get(c, '')))}</td>" for c in columns) + "</tr>")
            parts.append("</tbody></table>")
            body_parts.append("".join(parts))
        else:
            body_parts.append(
                f"<pre><code>{html.escape(source.read_text(encoding='utf-8'))}</code></pre>")
        write(page_rel, page(source.stem, "\n".join(body_parts), page_rel.count("/"), nav))

    # Figures
    figures_out = out_dir / "figures"
    figures_out.mkdir(exist_ok=True)
    for image in FIGURES.glob("*.png"):
        shutil.copy2(image, figures_out / image.name)
        written[f"figures/{image.name}"] = figures_out / image.name

    return written


def check(written: dict[str, pathlib.Path], out_dir: pathlib.Path) -> list[str]:
    problems: list[str] = []
    required = ["index.html", "register.html"]
    if not any(p.startswith("specification/") for p in written):
        problems.append("docs: no specification pages were built")
    if not any(p.startswith("model/") for p in written):
        problems.append("docs: no model pages were built")
    if not any(p.startswith("entities/") or p.startswith("derived/") for p in written):
        problems.append("docs: no catalogue or derived pages were built")
    if not any(p.startswith("figures/") for p in written):
        problems.append("docs: no figures were published")
    for rel in required:
        if rel not in written:
            problems.append(f"docs: {rel} was not built")
    # Every local href and src must resolve inside the site.
    hrefs = re.compile(r'(?:href|src)="([^"#]+)(?:#[^"]*)?"')
    for rel, path in written.items():
        if path.suffix != ".html":
            continue
        text = path.read_text(encoding="utf-8")
        for target in hrefs.findall(text):
            if target.startswith(("http://", "https://", "mailto:")):
                continue
            resolved = (out_dir / rel).parent / target
            resolved = resolved.resolve()
            if not resolved.is_relative_to(out_dir.resolve()) or not resolved.exists():
                problems.append(f"docs: {rel} links to {target} which does not resolve")
    return problems


def main() -> int:
    ap = argparse.ArgumentParser(description="Documentation pipeline")
    ap.add_argument("--check", action="store_true", help="build to a temp dir and verify invariants")
    args = ap.parse_args()

    if args.check:
        with tempfile.TemporaryDirectory() as tmp:
            written = build(pathlib.Path(tmp) / "site")
            problems = check(written, pathlib.Path(tmp) / "site")
            if problems:
                print(f"FAILED: {len(problems)} docs problem(s)")
                for problem in problems[:20]:
                    print(f"  - {problem}")
                return 1
            print(f"OK: {len(written)} files published "
                  f"({sum(1 for p in written if p.endswith('.html'))} pages, "
                  f"all local links resolve)")
            return 0

    written = build(SITE)
    problems = check(written, SITE)
    if problems:
        print(f"FAILED: {len(problems)} docs problem(s)")
        for problem in problems[:20]:
            print(f"  - {problem}")
        return 1
    print(f"wrote {len(written)} files to site/ "
          f"({sum(1 for p in written if p.endswith('.html'))} pages)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())