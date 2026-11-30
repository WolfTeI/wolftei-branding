"""
Sincronizador automático de contexto del repositorio WolfTeI Branding.

Actualiza de forma determinística e idempotente el bloque `AUTO-CONTEXT`
en `AGENTS.md` y `docs/PROJECT_CONTEXT.md` con:
1. Metadatos de marca leídos desde `brand/brand-tokens.json`.
2. Inventario actual de activos y código por directorio.
3. Últimos commits registrados en Git.

Se ejecuta automáticamente en `.githooks/pre-commit` y en GitHub Actions.
"""

from __future__ import annotations

import json
from pathlib import Path
import re
import subprocess

REPO_ROOT = Path(__file__).resolve().parent.parent
START_MARKER = "<!-- AUTO-CONTEXT:START -->"
END_MARKER = "<!-- AUTO-CONTEXT:END -->"
EXCLUDED_TOP_DIRS = {".git", ".githooks", ".github", "__pycache__", "WolfTeI"}


def collect_inventory(root_dir: Path) -> dict[str, list[str]]:
    """Lista archivos versionables agrupados por carpeta de primer nivel."""
    grouped: dict[str, list[str]] = {}
    for file_path in sorted(root_dir.rglob("*")):
        if not file_path.is_file():
            continue
        rel = file_path.relative_to(root_dir)
        top = rel.parts[0] if len(rel.parts) > 1 else "(root)"
        if top in EXCLUDED_TOP_DIRS or "__pycache__" in rel.parts or ".git" in rel.parts:
            continue
        grouped.setdefault(top, []).append(rel.as_posix())
    return grouped


def read_recent_commits(root_dir: Path, limit: int = 8) -> list[str]:
    """Obtiene los últimos commits de Git en formato compacto; tolera repos sin historial."""
    try:
        result = subprocess.run(
            ["git", "-C", str(root_dir), "log", f"-n{limit}", "--date=short", "--pretty=format:- `%h` (%ad): %s"],
            capture_output=True,
            text=True,
            encoding="utf-8",
            check=False,
        )
        if result.returncode != 0:
            return ["- *(Historial Git no disponible en este entorno)*"]
        lines = [line.strip() for line in result.stdout.splitlines() if line.strip()]
        return lines or ["- *(Sin commits previos)*"]
    except OSError:
        return ["- *(Git no disponible en PATH)*"]


def build_auto_context_block(root_dir: Path, *, include_full_file_list: bool) -> str:
    """Construye el bloque Markdown sincronizado desde tokens, archivos e historial Git."""
    tokens = json.loads((root_dir / "brand" / "brand-tokens.json").read_text(encoding="utf-8"))
    inventory = collect_inventory(root_dir)
    commits = read_recent_commits(root_dir)

    brand = tokens["brand"]
    marketing = tokens.get("marketing", {})
    total_files = sum(len(items) for items in inventory.values())

    lines: list[str] = [
        "## Estado Sincronizado del Repositorio",
        "",
        f"- **Marca / Eslogan:** `{brand['name']}` — *\"{brand['slogan']}\"*",
        f"- **Outputs configurados:** {len(tokens.get('outputs', {}))} principales · {len(marketing.get('services', []))} placas de servicio · {len(marketing.get('highlights', []))} highlights",
        f"- **Archivos inventariados:** {total_files} en {len(inventory)} áreas",
        "",
        "### Resumen por carpeta",
    ]

    for folder, files in inventory.items():
        lines.append(f"- **`{folder}`**: {len(files)} archivo(s)")
        if include_full_file_list:
            for item in files:
                lines.append(f"  - `{item}`")

    lines.extend(["", "### Últimos commits"])
    lines.extend(commits)
    return "\n".join(lines)


def replace_auto_block(target_path: Path, block_body: str) -> bool:
    """Reemplaza el contenido entre marcadores AUTO-CONTEXT; retorna True si hubo cambios."""
    original = target_path.read_text(encoding="utf-8")
    pattern = re.compile(
        re.escape(START_MARKER) + r".*?" + re.escape(END_MARKER),
        flags=re.DOTALL,
    )
    replacement = f"{START_MARKER}\n{block_body}\n{END_MARKER}"
    if pattern.search(original):
        updated = pattern.sub(lambda _match: replacement, original, count=1)
    else:
        updated = original.rstrip() + "\n\n" + replacement + "\n"

    if updated == original:
        return False
    target_path.write_text(updated, encoding="utf-8")
    return True


def sync_all_context(root_dir: Path = REPO_ROOT) -> list[Path]:
    """Sincroniza `AGENTS.md` (resumen compacto) y `docs/PROJECT_CONTEXT.md` (detalle)."""
    changed: list[Path] = []
    compact_block = build_auto_context_block(root_dir, include_full_file_list=False)
    detailed_block = build_auto_context_block(root_dir, include_full_file_list=True)

    agents_path = root_dir / "AGENTS.md"
    if agents_path.is_file() and replace_auto_block(agents_path, compact_block):
        changed.append(agents_path)

    context_path = root_dir / "docs" / "PROJECT_CONTEXT.md"
    if context_path.is_file() and replace_auto_block(context_path, detailed_block):
        changed.append(context_path)

    return changed


if __name__ == "__main__":
    updated_files = sync_all_context()
    if updated_files:
        for path in updated_files:
            print("Context updated:", path.relative_to(REPO_ROOT))
    else:
        print("Context already up to date.")
