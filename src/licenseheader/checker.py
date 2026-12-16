# SPDX-License-Identifier: MIT
"""Core SPDX-License-Identifier header scanner for source trees."""

from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path
import re

SOURCE_EXTS = {".py", ".ts", ".tsx", ".js", ".jsx", ".go", ".rs"}
IGNORED_DIRS = {".git", "node_modules", "__pycache__", ".venv", "venv", "dist", "build"}
SPDX_RE = re.compile(r"SPDX-License-Identifier:\s*([A-Za-z0-9.+-]+)")


@dataclass(frozen=True)
class Finding:
    rule_id: str
    severity: str
    file: str
    message: str


@dataclass
class Report:
    root: str
    files_scanned: int
    findings: list[Finding] = field(default_factory=list)

    @property
    def passed(self) -> bool:
        return not any(f.severity == "error" for f in self.findings)


def check_headers(root: Path, expected_spdx: str = "MIT") -> Report:
    if not root.exists():
        return Report(str(root), 0, [Finding("LH000", "error", str(root), f"Path not found: {root}")])

    files = (
        [root]
        if root.is_file()
        else [
            p
            for p in sorted(root.rglob("*"))
            if p.is_file()
            and p.suffix.lower() in SOURCE_EXTS
            and not any(part in IGNORED_DIRS for part in p.relative_to(root).parts)
        ]
    )

    findings: list[Finding] = []
    for fpath in files:
        rel = fpath.name if root.is_file() else fpath.relative_to(root).as_posix()
        head = "\n".join(fpath.read_text(encoding="utf-8", errors="replace").splitlines()[:10])
        m = SPDX_RE.search(head)
        if m is None:
            findings.append(Finding("LH001", "error", rel, "Missing SPDX-License-Identifier header in top 10 lines."))
        elif m.group(1) != expected_spdx:
            findings.append(
                Finding("LH002", "error", rel, f"Expected SPDX '{expected_spdx}', found '{m.group(1)}'.")
            )

    return Report(str(root), len(files), findings)
