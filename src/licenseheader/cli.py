# SPDX-License-Identifier: MIT
"""CLI entrypoint for LicenseHeader."""

from __future__ import annotations

import argparse
from dataclasses import asdict
import json
from pathlib import Path

from .checker import check_headers


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(prog="licenseheader", description="Verify SPDX license headers in source files.")
    sub = p.add_subparsers(dest="command", required=True)
    cp = sub.add_parser("check", help="Scan source files for SPDX headers.")
    cp.add_argument("target", nargs="?", default=".", help="File or directory.")
    cp.add_argument("--spdx", default="MIT", help="Expected SPDX identifier.")
    cp.add_argument("--format", choices=("text", "json"), default="text")
    return p


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    report = check_headers(Path(args.target).resolve(), expected_spdx=args.spdx)
    if args.format == "json":
        print(json.dumps({
            "root": report.root,
            "files_scanned": report.files_scanned,
            "findings": [asdict(f) for f in report.findings],
            "passed": report.passed,
        }, indent=2))
    else:
        print(f"LicenseHeader: {report.root} ({report.files_scanned} files scanned)")
        for f in report.findings:
            print(f"[{f.severity.upper()}] {f.rule_id} ({f.file}): {f.message}")
        print(f"Result: {'PASS' if report.passed else 'FAIL'}")
    return 0 if report.passed else 1


if __name__ == "__main__":
    raise SystemExit(main())
