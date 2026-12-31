
import pytest
import app as app_module


@pytest.fixture(autouse=True)
def use_test_database(tmp_path, monkeypatch):
    test_database = tmp_path / "test_phishsense.db"

    monkeypatch.setattr(
        app_module,
        "DATABASE_PATH",
        test_database
    )
