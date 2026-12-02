"""Exercise settlement entry points in a clean interpreter."""

import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
SETTLEMENT = ROOT / "experiments" / "r3" / "ledger_settlement_v1"


@pytest.mark.parametrize("script", ["compare.py", "run_matched.py"])
def test_settlement_entrypoint_can_load(script):
    result = subprocess.run(
        [sys.executable, str(SETTLEMENT / script), "--help"],
        cwd=ROOT,
        capture_output=True,
        text=True,
        timeout=30,
    )
    assert result.returncode == 0, result.stderr
    assert "usage:" in result.stdout
