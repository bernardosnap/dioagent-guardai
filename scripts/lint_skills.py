#!/usr/bin/env python3
"""Valida a estrutura das skills do DIO Agent.

Regras:
- toda pasta em skills/ tem um SKILL.md com frontmatter válido;
- o campo `name` do frontmatter é igual ao nome da pasta;
- toda skill está registrada em AGENTS.md e em README.md;
- não há referência a skill inexistente (órfã);
- não há nomes duplicados.

Uso:
    python3 scripts/lint_skills.py
    python3 scripts/lint_skills.py --root /caminho/do/repo

Exit code 0 = ok, 1 = problemas encontrados.
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

SKILL_PATH_RE = re.compile(r"skills/[A-Za-z0-9._-]+/SKILL\.md")
FRONTMATTER_RE = re.compile(r"\A---\s*\n(.*?)\n---\s*\n", re.S)
NAME_RE = re.compile(r"^name:\s*['\"]?([^'\"#\n]+?)['\"]?\s*$", re.MULTILINE)
DESCRIPTION_RE = re.compile(r"^description:\s*(.+?)\s*$", re.MULTILINE)


def parse_frontmatter(text: str) -> dict[str, str] | None:
    """Retorna um dict simples com name/description, ou None se não houver frontmatter."""
    match = FRONTMATTER_RE.match(text)
    if not match:
        return None

    block = match.group(1)
    name = NAME_RE.search(block)
    description = DESCRIPTION_RE.search(block)
    return {
        "name": name.group(1).strip() if name else "",
        "description": description.group(1).strip() if description else "",
    }


def lint_root(root: Path) -> list[str]:
    errors: list[str] = []
    skills_dir = root / "skills"
    agents_file = root / "AGENTS.md"
    readme_file = root / "README.md"

    if not skills_dir.is_dir():
        return [f"diretório não encontrado: {skills_dir}"]
    if not agents_file.is_file():
        errors.append(f"arquivo não encontrado: {agents_file}")
    if not readme_file.is_file():
        errors.append(f"arquivo não encontrado: {readme_file}")

    skill_files = sorted(skills_dir.glob("*/SKILL.md"))
    if not skill_files:
        errors.append("nenhuma skill encontrada em skills/*/SKILL.md")
        return errors

    found: dict[str, Path] = {}
    for skill_file in skill_files:
        folder = skill_file.parent.name
        rel = skill_file.relative_to(root).as_posix()
        text = skill_file.read_text(encoding="utf-8")
        frontmatter = parse_frontmatter(text)

        if frontmatter is None:
            errors.append(f"{rel}: frontmatter YAML não encontrado (abre com '---' e fecha com '---')")
            continue

        name = frontmatter["name"]
        description = frontmatter["description"]

        if not name:
            errors.append(f"{rel}: campo 'name' vazio ou ausente")
        elif name != folder:
            errors.append(f"{rel}: 'name' ({name!r}) difere da pasta ({folder!r})")

        if not description:
            errors.append(f"{rel}: campo 'description' vazio ou ausente")

        if name in found:
            errors.append(f"{rel}: nome de skill duplicado ({name!r}); já definido em {found[name].relative_to(root).as_posix()}")
        else:
            found[name] = skill_file

    agents_text = agents_file.read_text(encoding="utf-8") if agents_file.is_file() else ""
    readme_text = readme_file.read_text(encoding="utf-8") if readme_file.is_file() else ""

    registered_agents = set(SKILL_PATH_RE.findall(agents_text))
    registered_readme = set(SKILL_PATH_RE.findall(readme_text))
    registered = registered_agents | registered_readme

    for name, skill_file in found.items():
        rel = skill_file.relative_to(root).as_posix()
        if rel not in registered_agents:
            errors.append(f"{rel}: não está registrado em AGENTS.md")
        if rel not in registered_readme:
            errors.append(f"{rel}: não está registrado em README.md")

    for rel in sorted(registered):
        if not (root / rel).is_file():
            errors.append(f"referência órfã em AGENTS.md/README.md: {rel} (arquivo não existe)")

    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description="Valida skills do DIO Agent.")
    parser.add_argument(
        "--root",
        type=Path,
        default=Path(__file__).resolve().parents[1],
        help="raiz do repositório (padrão: diretório de cima de scripts/)",
    )
    args = parser.parse_args()

    errors = lint_root(args.root)
    if errors:
        print(f"FALHOU: {len(errors)} problema(s)", file=sys.stderr)
        for error in errors:
            print(f"  - {error}", file=sys.stderr)
        return 1

    skill_count = len(list((args.root / "skills").glob("*/SKILL.md")))
    print(f"OK: {skill_count} skills, estrutura e registros consistentes.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())