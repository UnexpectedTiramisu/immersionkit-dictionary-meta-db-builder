from typing import Any, Optional

def parse_numeric(value: Any) -> Optional[float]:
    if value is None:
        return None
    try:
        return float(value)
    except (TypeError, ValueError):
        return None


def normalize_yomitan_term_meta_row(source_id: int, row: list) -> tuple:
    """
    Yomitan-like row:
      ["口", "freq", {"reading": "くち", "frequency": 403}]
      ["word", "freq", 1]
      ["word", "freq", "1"]
    """
    headword = row[0]
    meta_type = row[1]
    payload = row[2]

    if meta_type != "freq":
        raise Exception(f"Unexpected meta type: {meta_type}")

    reading = ""
    value = ""
    meta_subtype = None

    if isinstance(payload, dict):
        reading = payload.get("reading")
        value = (
            payload.get("frequency")
            if "frequency" in payload else
            payload.get("value")
            if "value" in payload else
            payload.get("rank")
            if "rank" in payload else
            payload.get("score")
        )
        meta_subtype = payload.get("type")
    else:
        print(f"source {source_id}: payload is not a dict: {payload}")
        value = payload

    if isinstance(value, dict):
        value = (
            value.get("value")
            if "value" in value else
            value.get("displayValue")
        )

    value_text = None if value is None else str(value)
    value_num = parse_numeric(value)

    return (
        source_id,
        headword,
        reading,
        value_num,
        value_text,
    )