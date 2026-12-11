"""Gera, valida e empacota a biblioteca estática de guias."""

import argparse
import json
import posixpath
import re
import shutil
from datetime import date
from html import escape
from html.parser import HTMLParser
from pathlib import Path
from string import Template
from urllib.parse import unquote, urlsplit


ROOT = Path(__file__).resolve().parents[1]
GUIDES = ROOT / "guides"
INDEX_TEMPLATE = ROOT / "tools/templates/index.html"
CATEGORIES = {
    "hunts": "Hunts",
    "quests": "Quests",
    "bosses": "Bosses",
    "progression": "Progressão",
    "equipment": "Equipamentos",
}
SHARED_ASSETS = {"assets/library.css", "assets/stone-gate.jpg"}
IMAGE_EXTENSIONS = {".png", ".jpg", ".jpeg", ".webp", ".gif", ".avif"}
SLUG = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")


def read_object(path):
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as error:
        raise ValueError(f"{path.relative_to(ROOT)}: {error}") from error
    if not isinstance(data, dict):
        raise ValueError(f"{path.relative_to(ROOT)} deve conter um objeto JSON.")
    return data


def load_guides():
    entries = []
    entry_dirs = {
        path.parent
        for name in ("metadata.json", "guide.html")
        for path in GUIDES.glob(f"*/*/{name}")
    }
    for folder in sorted(entry_dirs):
        relative = folder.relative_to(GUIDES)
        category, slug = relative.parts
        if category not in CATEGORIES or not SLUG.fullmatch(slug):
            raise ValueError(f"Categoria ou slug inválido: {relative.as_posix()}")

        prefix = relative.as_posix()
        metadata_path = f"{prefix}/metadata.json"
        artifact_path = f"{prefix}/guide.html"
        metadata = read_object(source_file(metadata_path))
        source_file(artifact_path)
        for field in ("title", "summary", "updated_on", "status"):
            if not isinstance(metadata.get(field), str) or not metadata[field].strip():
                raise ValueError(f"{metadata_path}: informe o campo de texto '{field}'.")

        try:
            updated = date.fromisoformat(metadata["updated_on"])
            if updated.isoformat() != metadata["updated_on"]:
                raise ValueError
        except ValueError:
            raise ValueError(f"{metadata_path}: use uma data válida no formato YYYY-MM-DD.") from None

        if metadata["status"] not in ("draft", "published"):
            raise ValueError(f"{metadata_path}: use 'draft' ou 'published' em 'status'.")
        if metadata["status"] == "draft":
            continue

        entry = {
            "category": category,
            "slug": slug,
            "title": metadata["title"].strip(),
            "summary": metadata["summary"].strip(),
            "updated_on": updated.isoformat(),
            "artifact": artifact_path,
            "metadata": metadata_path,
        }
        calculations_path = f"{prefix}/calculations.json"
        if (GUIDES / calculations_path).exists():
            read_object(source_file(calculations_path))
            entry["calculations"] = calculations_path
        entries.append(entry)

    entries.sort(key=lambda guide: (guide["title"].casefold(), guide["artifact"]))
    return sorted(entries, key=lambda guide: guide["updated_on"], reverse=True)


def source_file(relative):
    path = GUIDES / relative
    if path.resolve() != path or not path.is_file():
        raise ValueError(f"Arquivo ausente ou inválido: {path.relative_to(ROOT)}")
    return path


def guide_row(guide):
    updated = date.fromisoformat(guide["updated_on"])
    return f"""          <li>
            <h4><a href="{guide['artifact']}">{escape(guide['title'])}</a></h4>
            <p>{escape(guide['summary'])}</p>
            <time datetime="{updated.isoformat()}">{updated:%d/%m/%Y}</time>
          </li>"""


def render_library(entries):
    if not entries:
        return '      <p class="empty-state">A biblioteca ainda não tem guias publicados.</p>'

    topics = ['      <nav class="topics" aria-label="Categorias de guias">']
    sections = []
    for category, label in CATEGORIES.items():
        rows = [guide_row(guide) for guide in entries if guide["category"] == category]
        if rows:
            topics.append(f'        <a href="#{category}">{label}</a>')
            sections.append("\n".join([
                f'      <section class="category" id="{category}">',
                f"        <h3>{label}</h3>",
                '        <ul class="guide-list">',
                *rows,
                "        </ul>",
                "      </section>",
            ]))
    topics.append("      </nav>")
    return "\n".join([*topics, *sections])


def public_files(entries):
    files = {"index.html", "catalog.json", *SHARED_ASSETS}
    for guide in entries:
        files.update(guide[field] for field in ("artifact", "metadata", "calculations") if field in guide)
        media = (GUIDES / guide["artifact"]).parent / "media"
        if media.is_dir():
            files.update(
                path.relative_to(GUIDES).as_posix()
                for path in media.iterdir()
                if path.suffix.lower() in IMAGE_EXTENSIONS and path.is_file()
            )
    return files


class PageLinks(HTMLParser):
    def __init__(self, page, files):
        super().__init__()
        self.page = page
        self.files = files

    def handle_starttag(self, tag, attrs):
        for attribute, value in attrs:
            if attribute not in ("href", "src") or not value:
                continue
            url = urlsplit(value)
            if (url.scheme or url.netloc) and attribute == "href" and tag == "a":
                continue
            target = posixpath.normpath(posixpath.join(posixpath.dirname(self.page), unquote(url.path)))
            if url.scheme or url.netloc or (url.path and target not in self.files):
                raise ValueError(f"{self.page}: recurso fora da biblioteca ou link inválido: {value}")


def validate_site(files, generated):
    for relative in sorted(files):
        if relative in generated:
            content = generated[relative]
        else:
            path = source_file(relative)
            if path.suffix != ".html":
                continue
            content = path.read_text(encoding="utf-8")
        if relative.endswith(".html"):
            PageLinks(relative, files).feed(content)


def check_generated(generated):
    for relative, content in generated.items():
        path = GUIDES / relative
        if not path.is_file() or path.read_text(encoding="utf-8") != content:
            raise ValueError(f"{path.relative_to(ROOT)} desatualizado. Rode python tools/build_library.py.")
        source_file(relative)


def package(files, output):
    output = output.resolve()
    if output.is_relative_to(GUIDES) or (output.exists() and any(output.iterdir())):
        raise ValueError("Use uma pasta de saída nova ou vazia fora de guides/.")
    for relative in sorted(files):
        destination = output / relative
        destination.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(GUIDES / relative, destination)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--check", action="store_true", help="Verifica os arquivos gerados.")
    mode.add_argument("--output", type=Path, help="Verifica e monta o pacote na pasta indicada.")
    args = parser.parse_args()

    try:
        entries = load_guides()
        generated = {
            "index.html": Template(INDEX_TEMPLATE.read_text(encoding="utf-8")).substitute(
                library=render_library(entries)),
            "catalog.json": json.dumps({"schema_version": 1, "guides": entries}, ensure_ascii=False, indent=2) + "\n",
        }
        files = public_files(entries)
        validate_site(files, generated)
        if args.check or args.output:
            check_generated(generated)
        else:
            for relative, content in generated.items():
                (GUIDES / relative).write_text(content, encoding="utf-8", newline="\n")
        if args.output:
            package(files, args.output)
    except (OSError, ValueError) as error:
        parser.exit(1, f"Erro: {error}\n")

    print(f"Biblioteca pronta. Guias publicados: {len(entries)}.")


if __name__ == "__main__":
    main()
