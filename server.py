import json
import os
import sqlite3
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlsplit


ROOT = Path(__file__).resolve().parent
DATABASE_DIR = ROOT / "data"
DATABASE_PATH = DATABASE_DIR / "maastikuburoo.sqlite3"
HOST = "0.0.0.0"
PORT = int(os.environ.get("PORT", "8000"))

INITIAL_PROJECTS = (
    (
        "emajoe-suursoo",
        "Emajõe-Suursoo keskus",
        "Kavastu · Tartumaa",
        58.382138,
        27.105761,
        "site",
        1,
    ),
    (
        "koduaed-viimsi",
        "Koduaia projekt Viimsi vallas",
        "Viimsi · Harjumaa (piirkondlik marker)",
        59.50502,
        24.84807,
        "region",
        2,
    ),
    (
        "tiidu-talu",
        "Rõuge vald · Tiidu talu",
        "Tiidu küla · Võrumaa (piirkondlik marker)",
        57.7211,
        26.9379,
        "region",
        3,
    ),
    (
        "vasalemma-ait",
        "Vasalemma ait haljastusprojekt",
        "Vasalemma · Harjumaa (piirkondlik marker)",
        59.2375,
        24.29333,
        "region",
        4,
    ),
)


def initialize_database():
    DATABASE_DIR.mkdir(exist_ok=True)
    with sqlite3.connect(DATABASE_PATH) as connection:
        connection.execute(
            """
            CREATE TABLE IF NOT EXISTS projects (
                id TEXT PRIMARY KEY,
                title TEXT NOT NULL,
                location_label TEXT NOT NULL,
                latitude REAL NOT NULL,
                longitude REAL NOT NULL,
                location_precision TEXT NOT NULL
                    CHECK (location_precision IN ('site', 'region')),
                sort_order INTEGER NOT NULL UNIQUE
            )
            """
        )
        connection.executemany(
            """
            INSERT OR IGNORE INTO projects
                (id, title, location_label, latitude, longitude,
                 location_precision, sort_order)
            VALUES (?, ?, ?, ?, ?, ?, ?)
            """,
            INITIAL_PROJECTS,
        )


def read_projects():
    with sqlite3.connect(DATABASE_PATH) as connection:
        connection.row_factory = sqlite3.Row
        rows = connection.execute(
            """
            SELECT id, title, location_label, latitude, longitude,
                   location_precision
            FROM projects
            ORDER BY sort_order, title
            """
        ).fetchall()
        return [dict(row) for row in rows]


class SiteHandler(SimpleHTTPRequestHandler):
    def do_GET(self):
        request_path = urlsplit(self.path).path
        if request_path == "/api/projects":
            payload = json.dumps(
                {"projects": read_projects()}, ensure_ascii=False
            ).encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self.send_header("Content-Length", str(len(payload)))
            self.send_header("Cache-Control", "no-store")
            self.end_headers()
            self.wfile.write(payload)
            return
        if request_path == "/data" or request_path.startswith("/data/"):
            self.send_error(404)
            return
        super().do_GET()


def main():
    initialize_database()
    handler = partial(SiteHandler, directory=str(ROOT))
    server = ThreadingHTTPServer((HOST, PORT), handler)
    print(f"Maastikubüroo leht: http://localhost:{PORT}")
    print(f"SQLite andmebaas: {DATABASE_PATH}")
    server.serve_forever()


if __name__ == "__main__":
    main()
