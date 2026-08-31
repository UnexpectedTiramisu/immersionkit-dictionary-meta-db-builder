CREATE INDEX IF NOT EXISTS term_meta_lookup
ON term_meta(headword, reading, source_id);

CREATE INDEX IF NOT EXISTS term_meta_headword
ON term_meta(headword, source_id);