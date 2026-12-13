"""Where the backend reads its settings from: backend/.env only, and no file in the tests."""

from pathlib import Path

import pytest

from app.config import BACKEND_DIR, Settings, settings_file, warn_about_a_root_env


def test_the_backend_reads_backend_env(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.delenv("KURSU_SETTINGS_FILE")

    assert settings_file() == BACKEND_DIR / ".env"


def test_another_settings_file_can_be_named(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("KURSU_SETTINGS_FILE", "demo.env")

    assert settings_file() == Path("demo.env")


def test_the_tests_read_no_settings_file() -> None:
    """A developer's backend/.env must not change what the tests do (CI has none)."""
    assert Settings.model_config["env_file"] is None


def test_a_root_env_without_a_backend_env_is_reported(tmp_path: Path) -> None:
    backend = tmp_path / "backend"
    backend.mkdir()
    (tmp_path / ".env").write_text("DATABASE_URL=x\n")

    with pytest.warns(UserWarning, match="move the repository root .env"):
        warn_about_a_root_env(backend)


@pytest.mark.parametrize("files", [[], ["backend/.env"], [".env", "backend/.env"]])
def test_nothing_is_reported_otherwise(tmp_path: Path, files: list[str], recwarn) -> None:
    (tmp_path / "backend").mkdir()
    for name in files:
        (tmp_path / name).write_text("X=1\n")

    warn_about_a_root_env(tmp_path / "backend")

    assert not [w for w in recwarn if "root .env" in str(w.message)]
