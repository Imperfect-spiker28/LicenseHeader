# LicenseHeader

Zero-dependency source-file `SPDX-License-Identifier` header linter for CI/CD.

## Rules
- `LH001`: Flags source files missing an `SPDX-License-Identifier` in the top 10 lines.
- `LH002`: Flags headers whose SPDX identifier differs from `--spdx`.

```bash
pip install -e . pytest
licenseheader check src --spdx MIT
```
