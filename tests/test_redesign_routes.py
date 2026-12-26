from pathlib import Path

from fastapi.testclient import TestClient

from app.main import app


def test_redesigned_pages_are_served() -> None:
    client = TestClient(app)
    pages = {
        "/chat": 'id="chat-form"',
        "/ayat": 'id="daily-verse"',
        "/riwayat": 'id="history-search"',
        "/pengaturan": 'id="theme-dark-btn"',
        "/masuk": "data-auth-signin",
    }
    for path, marker in pages.items():
        response = client.get(path)
        assert response.status_code == 200, path
        assert marker in response.text, path


def test_pages_keep_base_accessibility_and_copy_baseline() -> None:
    html_files = (
        "index.html",
        "chat.html",
        "ayat.html",
        "riwayat.html",
        "pengaturan.html",
        "masuk.html",
        "dataset.html",
        "dataset-detail.html",
    )
    for name in html_files:
        text = Path("frontend", name).read_text(encoding="utf-8")
        assert 'lang="id"' in text, name
        assert "class=\"skip-link\"" in text, name
        assert "<main" in text, name
        assert 'class="dot"' not in text, name
        assert "\u2014" not in text, name
