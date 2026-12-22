"""Entry point for the Enterprise VAPT Capstone Desktop GUI Application.

Launch with:
    python main.py
"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from gui.app import EnterpriseVAPTApp  # noqa: E402


def main() -> int:
    app = EnterpriseVAPTApp()
    app.mainloop()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
