import itertools
import json
import sqlite3
from importlib.resources import files
from pathlib import Path
from typing import Optional, Iterable, Iterator

from utils.yomitan_row_normaliser import normalize_yomitan_term_meta_row


def connect_db(path: Path):
    path = path.expanduser().resolve()
    path.parent.mkdir(parents=True, exist_ok=True)

    conn= sqlite3.connect(path)

    # Build-time pragmas. Good for generating a DB from scratch.
    conn.execute("PRAGMA foreign_keys = ON")
    conn.execute("PRAGMA journal_mode = OFF")
    conn.execute("PRAGMA synchronous = OFF")
    conn.execute("PRAGMA temp_store = MEMORY")
    conn.execute("PRAGMA locking_mode = EXCLUSIVE")

    return conn

def run_sql_file(conn: sqlite3.Connection, name: str):
    sql_file = (files("database") / name).read_text(encoding="utf-8")
    conn.executescript(sql_file)

def insert_meta_source(
        conn: sqlite3.Connection,
        source_key: str,
        title: str,
        lower_is_better: bool = True,
        default_enabled: bool = True,
        default_slot_key: Optional[str] = None,
):
    cursor = conn.cursor()
    cursor.execute(
        """
        INSERT INTO meta_source (source_key,
                                 title,
                                 lower_is_better,
                                 default_enabled,
                                 default_slot_key)
        VALUES (?, ?, ?, ?, ?)
        ON CONFLICT(source_key) DO UPDATE SET title=excluded.title
        RETURNING id
        """,
        (
            source_key,
            title,
            int(lower_is_better),
            int(default_enabled),
            default_slot_key,
        ),
    )
    rowid =  cursor.fetchone()[0]
    conn.commit()
    return rowid

#         conn: sqlite3.Connection,
#         source_id: int,
#
#         headword: str,
#         reading: str,
#
#         value_num: int,
#         value_text: str,
def insert_term_meta_batched(conn: sqlite3.Connection, rows: Iterable[tuple]):
    conn.executemany(
        """
        INSERT OR IGNORE INTO term_meta (
            source_id,
            headword,
            reading,
            value_num,
            value_text
        )
        VALUES (?, ?, ?, ?, ?)
        """,
        rows,
    )

def finalize_db(conn: sqlite3.Connection):
    conn.commit()
    conn.close()


def iter_yomitan_meta_bank_rows(path: Path) -> Iterator[list]:
    with path.open("r", encoding="utf-8") as f:
        rows = json.load(f)

    if not isinstance(rows, list):
        raise ValueError(f"{path} does not contain a JSON array")

    for row in rows:
        yield row

def batched(iterator, size: int):
    iterator = iter(iterator)
    while True:
        batch = tuple(itertools.islice(iterator, size))
        if not batch:
            return
        yield batch


def import_term_meta_bank(conn: sqlite3.Connection, source_id: int, bank_path: Path) -> int:
    count = 0

    for batch in batched(iter_yomitan_meta_bank_rows(bank_path), 25_000):
        rows = [
            normalize_yomitan_term_meta_row(source_id, row)
            for row in batch
        ]

        with conn:
            insert_term_meta_batched(conn, rows)

        count += len(rows)

    return count