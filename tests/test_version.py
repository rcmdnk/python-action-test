from pathlib import Path
from python_action_test import __version__
import tomllib


def test_version():
    with open(Path(__file__).parents[1] / "pyproject.toml", "rb") as f:
        yml = tomllib.load(f)
        if "project" in yml:
            version = yml["project"]["version"]
        else:
            version = yml["tool"]["poetry"]["version"]
    assert version == __version__
