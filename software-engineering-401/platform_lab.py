"""SE 401 offline contract test. Actors are fixtures, never authentication."""
import sqlite3
import tempfile
from pathlib import Path


def provision(db, actor, project, interrupt=False):
    if not actor:
        raise PermissionError
    with db:
        db.execute("INSERT OR IGNORE INTO apps VALUES (?, ?)", (project, actor))
        authorize(db, actor, project)
        db.execute("INSERT OR IGNORE INTO resources VALUES (?, 'service')", (project,))
    if interrupt:
        raise InterruptedError
    with db:
        db.execute("INSERT OR IGNORE INTO resources VALUES (?, 'database')", (project,))


def authorize(db, actor, project):
    if not actor or not db.execute(
        "SELECT 1 FROM apps WHERE id=? AND owner=?", (project, actor)
    ).fetchone():
        raise PermissionError


def notes(db, actor, project):
    authorize(db, actor, project)
    return db.execute("SELECT note FROM notes WHERE app=?", (project,)).fetchall()


def check(condition):
    if not condition:
        raise AssertionError("Contract failed")


def run(path):
    db = sqlite3.connect(path)
    db.executescript("""
        CREATE TABLE apps(id TEXT PRIMARY KEY, owner TEXT NOT NULL);
        CREATE TABLE resources(app TEXT, kind TEXT, PRIMARY KEY(app, kind));
        CREATE TABLE notes(app TEXT, note TEXT);
    """)
    try:
        provision(db, "A", "shift", interrupt=True)
    except InterruptedError:
        db.close()
    else:
        raise AssertionError("Expected interruption")
    db = sqlite3.connect(path)
    check(db.execute("SELECT kind FROM resources").fetchall() == [("service",)])
    for _ in range(2):
        provision(db, "A", "shift")
    check(db.execute("SELECT kind FROM resources ORDER BY kind").fetchall()
          == [("database",), ("service",)])
    print("PASS restart and retry produced one simulated service and database")
    provision(db, "B", "other")
    with db:
        db.execute("INSERT INTO notes VALUES ('shift', 'Call volunteer at noon')")
    check(notes(db, "A", "shift") == [("Call volunteer at noon",)])
    check(notes(db, "B", "other") == [])
    for actor in (None, "B"):
        for action in (notes, provision):
            try:
                action(db, actor, "shift")
            except PermissionError:
                continue
            raise AssertionError("Unexpected access")
    check(len(notes(db, "A", "shift")) == 1)
    print("PASS missing identity and second owner denied read and takeover")
    db.close()


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as folder:
        run(Path(folder) / "lab.db")
