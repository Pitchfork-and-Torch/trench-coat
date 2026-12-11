"""Keep package, pyproject, and CLI --version on the same stamp."""

from __future__ import annotations

import tomllib
from pathlib import Path

from click.testing import CliRunner

from trenchcoat import __codename__, __version__
from trenchcoat.cli import main

ROOT = Path(__file__).resolve().parents[1]


def test_pyproject_version_matches_package() -> None:
    data = tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf-8"))
    assert data["project"]["version"] == __version__
    assert __version__ == "1.3.4"
    assert "CIRCUIT" in __codename__.upper()


def test_receipt_json_has_no_secret_keys() -> None:
    result = CliRunner().invoke(main, ["receipt", "--json"])
    assert result.exit_code == 0
    assert "trench-hop-receipt" in result.output
    assert __version__ in result.output
    assert "password" not in result.output.lower()
    assert "secret" not in result.output.lower()


def test_cli_version_option() -> None:
    result = CliRunner().invoke(main, ["--version"])
    assert result.exit_code == 0
    assert __version__ in result.output
    assert "trench" in result.output.lower()


def test_public_copy_stamps_match_package() -> None:
    landing = (ROOT / "landing" / "index.html").read_text(encoding="utf-8")
    assert f'"softwareVersion": "{__version__}"' in landing
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    assert __version__ in readme
    nexus = (ROOT / "gui" / "web" / "index.html").read_text(encoding="utf-8")
    assert __version__ in nexus
    llms = (ROOT / "landing" / "llms.txt").read_text(encoding="utf-8")
    assert __version__ in llms
    plain = (ROOT / "landing" / "VERSION").read_text(encoding="utf-8").strip()
    assert plain == __version__
    root_stamp = (ROOT / "VERSION").read_text(encoding="utf-8").strip()
    assert root_stamp == __version__
    sitemap = (ROOT / "landing" / "sitemap.xml").read_text(encoding="utf-8")
    assert __version__ in sitemap
    assert "v=1.3.2" not in sitemap
    for name in ("render_og_card.py", "render_infographic.py"):
        script = (ROOT / "scripts" / name).read_text(encoding="utf-8")
        assert "VERSION" in script
        assert __version__ not in script
