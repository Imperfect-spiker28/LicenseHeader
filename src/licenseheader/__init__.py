# SPDX-License-Identifier: MIT
"""Zero-dependency source-file SPDX license header linter."""

from .checker import Finding, Report, check_headers

__all__ = ["Finding", "Report", "check_headers"]
__version__ = "0.1.0"
