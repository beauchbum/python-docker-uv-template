"""
Example test file.

Run with: pytest tests/
"""

import sys
from pathlib import Path

# Add src to path for imports
sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from main import main


def test_main_runs():
    """Test that main function runs without errors."""
    # This is a simple smoke test
    try:
        main()
        assert True
    except Exception as e:
        assert False, f"main() raised an exception: {e}"


def test_example():
    """Example test case."""
    assert 1 + 1 == 2
    assert "hello".upper() == "HELLO"
