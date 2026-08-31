PRAGMA foreign_keys = ON;
PRAGMA encoding = 'UTF-8';

CREATE TABLE IF NOT EXISTS meta_source (
    id INTEGER PRIMARY KEY,
    source_key TEXT NOT NULL UNIQUE,

    title TEXT NOT NULL,

    lower_is_better INTEGER NOT NULL DEFAULT 1,

    default_enabled INTEGER NOT NULL DEFAULT 1,
    default_slot_key TEXT,

    sort_priority INTEGER NOT NULL DEFAULT 0
);

CREATE TABLE IF NOT EXISTS term_meta (
    source_id INTEGER NOT NULL REFERENCES meta_source(id) ON DELETE CASCADE,

    headword TEXT NOT NULL,
    reading TEXT,

    value_num REAL,
    value_text TEXT,

    PRIMARY KEY (
        source_id,
        headword,
        reading,
        value_num
    )
) WITHOUT ROWID;
