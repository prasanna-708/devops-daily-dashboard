
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import database

def test_create_and_add_task(tmp_path, monkeypatch):
    test_db = tmp_path / "test_tasks.db"

    monkeypatch.setattr(database, "DB_NAME", str(test_db))

    database.create_table()

    database.add_task(
        "Test Jenkins Pipeline",
        "Jenkins",
        "Completed",
        2,
        "2026-12-08",
        "Testing database"
    )

    tasks = database.get_tasks()

    assert len(tasks) == 1
    assert tasks[0][1] == "Test Jenkins Pipeline"
    assert tasks[0][3] == "Completed"
