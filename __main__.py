import json
from pathlib import Path

from database.db import import_term_meta_bank
from .database.db import connect_db, finalize_db, run_sql_file, insert_meta_source

def main() -> None:
    output_file = Path(__file__).resolve().parent / "output" / "yomitan_freq.db"
    print(f"Writing to {output_file}")
    conn = connect_db(output_file)
    run_sql_file(conn, "schema.sql")

    # Import all banks in yomitan-frequency-sources
    for bank_path in (Path(__file__).resolve().parent / "yomitan-frequency-sources").iterdir():
        # read the bank's index file for source information
        # get folder name
        source_key = bank_path.name
        print(f"Found meta source: {source_key}")

        index_file = bank_path / "index.json"
        with index_file.open("r", encoding="utf-8") as f:
            index = json.load(f)
            print(f"Adding meta source {source_key} as {index['title']}")
            source_id = insert_meta_source(conn, source_key, index["title"])

        # for every bank path, resolve all "term_meta_bank_x.json" files
        for bank_file in bank_path.glob("term_meta_bank_*.json"):
            print(f"Importing {bank_file}")
            import_term_meta_bank(conn, source_id, bank_file)

    run_sql_file(conn, "indexes.sql")

    finalize_db(conn)

main()