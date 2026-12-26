from pathlib import Path
import runpy


def test_home(tmp_path, monkeypatch):
    monkeypatch.setenv("DATA_DIR", str(tmp_path))
    monkeypatch.setenv("GREETING", "Test greeting")

    app = runpy.run_path(
        str(Path(__file__).with_name("app.py"))
    )["app"]

    app.config["TESTING"] = True

    response = app.test_client().get("/")

    assert response.status_code == 200
    assert response.get_data(as_text=True).strip() == "Test greeting! Visits: 1"
    assert (tmp_path / "visits.txt").read_text() == "1"
