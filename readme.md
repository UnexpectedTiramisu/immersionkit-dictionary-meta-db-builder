# Yomitan Frequency Dictionary Converter

This repository is part of [*ImmersionKit*](https://github.com/UnexpectedTiramisu/immersionkit), a collection of tools to aid language learning through KOReader and Anki.

This tools converts [Yomitan](https://github.com/yomidevs/yomitan) frequency dictionaries into a SQLite database for the
[KOReader Dictionary Meta Plugin (ImmersionKit)](https://github.com/UnexpectedTiramisu/immersionkit-koreader-dictionary-meta-information).

## Download
You can download the Japanese frequency database built from BCCWJ, JPDB and WaniKani level information
[from this repository's releases.](https://github.com/UnexpectedTiramisu/immersionkit-dictionary-meta-db-builder/releases/latest)

It is ready for use with the companion plugin, [KOReader Dictionary Meta Plugin](https://github.com/UnexpectedTiramisu/immersionkit-koreader-dictionary-meta-information).

## Overview

This tool transforms Yomitan frequency dictionaries into the SQL format defined
in [`database/schema.sql`](database/schema.sql).

The generated database contains:

- Frequency sources
- Headwords
- Optional readings, primarily for Japanese
- Numeric frequency values for each source, headword, and reading combination

For non-Japanese dictionaries, `reading` can either be left empty or removed
from the schema. In that case, configure the corresponding KOReader plugin to
query by headword only.

## Data Sources

This repository does not include Yomitan dictionary source files.

As an example, to build a Japanese frequency database, you must provide Yomitan-importable dictionary
files such as

- BCCWJ frequency information
- JPDB v2 frequency information

in `yomitan-frequency-sources`.

The source dictionaries used for the creation of the sample `yomitan_freq.db` can be downloaded from
[`Kuuuube/yomitan-dictionaries`](https://github.com/Kuuuube/yomitan-dictionaries).

The generated sample database is available at: 

```text
output/yomitan_freq.db
```

You can use this file as-is with the [KOReader Dictionary Meta Plugin](https://github.com/UnexpectedTiramisu/immersionkit-koreader-dictionary-meta-information).

## Usage

1. Clone this repository.
2. Place Yomitan-importable frequency dictionaries in
   `yomitan-frequency-sources/`.
3. Ensure each dictionary has this structure:

   ```text
   yomitan-frequency-sources/
   `-- dictionary_name/
       |-- index.json
       |-- term_meta_bank_1.json
       `-- term_meta_bank_2.json
   ```

4. Run the converter module.
5. Find the generated database at `output/yomitan_freq.db`.

## Database Schema

The SQLite database contains two main tables:

- `meta_source`: frequency source metadata, such as source key, title, default
  enabled state, slot key, and sort priority.
- `term_meta`: frequency entries keyed by source, headword, reading, and numeric
  value.

Lookup indexes are defined in [`database/indexes.sql`](database/indexes.sql).

## Attribution and Licenses

The generated database is derived from Yomitan dictionaries published in
[`Kuuuube/yomitan-dictionaries`](https://github.com/Kuuuube/yomitan-dictionaries).
This repository does not redistribute those dictionary source files.

Source data references:

- BCCWJ frequency data from the public
  [BCCWJ Word List](https://clrd.ninjal.ac.jp/bccwj/en/freq-list.html). The
  BCCWJ page states that the word list is available to the public and free for
  research or educational use.
- JPDB frequency data is based on data from [jpdb.io](https://jpdb.io/).
- WaniKani level data was included using the official WaniKani API. ONLY level information is included in the database, and no implementation is given in this repository to pull information for WaniKani.

## Motivation

This repository prepares a standalone frequency database for KOReader's
dictionary popup. Keeping frequency data separate from dictionary content allows

- Multiple KOReader dictionaries to share the same frequency data.
- A single dictionary to be paired with different frequency databases.
- Frequency databases to be grouped by media type, such as literature or song
  lyrics.
