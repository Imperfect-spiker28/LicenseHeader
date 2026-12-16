from pathlib import Path

from licenseheader.checker import check_headers


def test_spdx_header_pass_and_mismatch(tmp_path: Path) -> None:
    ok_py = tmp_path / "ok.py"
    ok_py.write_text("# SPDX-License-Identifier: MIT\nx = 1\n", encoding="utf-8")
    assert check_headers(ok_py, expected_spdx="MIT").passed

    bad_py = tmp_path / "bad.py"
    bad_py.write_text("# SPDX-License-Identifier: GPL-3.0\nx = 1\n", encoding="utf-8")
    missing_py = tmp_path / "missing.py"
    missing_py.write_text("x = 1\n", encoding="utf-8")

    rep = check_headers(tmp_path, expected_spdx="MIT")
    rule_ids = {f.rule_id for f in rep.findings}
    assert not rep.passed
    assert "LH001" in rule_ids
    assert "LH002" in rule_ids
