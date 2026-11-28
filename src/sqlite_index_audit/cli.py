from __future__ import annotations

import argparse
import json
import sqlite3
import sys
from pathlib import Path
from typing import Any


def quote_identifier(value: str) -> str:
    return '"' + value.replace('"', '""') + '"'


def inspect_database(path: Path) -> dict[str, Any]:
    uri = path.resolve().as_uri() + "?mode=ro"
    connection = sqlite3.connect(uri, uri=True)
    connection.row_factory = sqlite3.Row
    try:
        tables = [row["name"] for row in connection.execute(
            "SELECT name FROM sqlite_master WHERE type='table' AND name NOT LIKE 'sqlite_%' ORDER BY name"
        )]
        indexes: list[dict[str, Any]] = []
        duplicates: list[dict[str, Any]] = []
        for table in tables:
            rows = connection.execute(f"PRAGMA index_list({quote_identifier(table)})").fetchall()
            by_signature: dict[tuple[Any, ...], list[str]] = {}
            for row in rows:
                name = row["name"]
                columns = connection.execute(
                    f"PRAGMA index_info({quote_identifier(name)})"
                ).fetchall()
                key_columns = [{"cid": item["cid"], "name": item["name"]} for item in columns]
                signature = (bool(row["unique"]), bool(row["partial"]),
                             tuple((item["cid"], item["name"]) for item in columns))
                item = {"table": table, "name": name, "unique": bool(row["unique"]),
                        "origin": row["origin"], "partial": bool(row["partial"]),
                        "columns": key_columns}
                indexes.append(item)
                if row["origin"] == "c":
                    by_signature.setdefault(signature, []).append(name)
            for signature, names in by_signature.items():
                if len(names) > 1:
                    duplicates.append({"table": table, "index_names": names,
                                       "unique": signature[0], "partial": signature[1],
                                       "columns": [{"cid": cid, "name": name} for cid, name in signature[2]]})
        return {"database": str(path), "table_count": len(tables), "index_count": len(indexes),
                "indexes": indexes, "duplicate_index_groups": duplicates,
                "note": "Only exact matching explicit index definitions are grouped; review schema and workload before changing indexes."}
    finally:
        connection.close()


def main() -> int:
    parser = argparse.ArgumentParser(description="Inventory SQLite indexes without modifying the database.")
    parser.add_argument("database", type=Path, help="Path to an existing SQLite database")
    parser.add_argument("--json", action="store_true", help="Print JSON output")
    args = parser.parse_args()
    if not args.database.is_file():
        print(f"error: database not found: {args.database}", file=sys.stderr)
        return 2
    try:
        result = inspect_database(args.database)
    except sqlite3.Error as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
    if args.json:
        print(json.dumps(result, indent=2))
    else:
        for index in result["indexes"]:
            cols = ", ".join(item["name"] or f"expression#{item['cid']}" for item in index["columns"])
            print(f"{index['table']}.{index['name']}: ({cols}) unique={index['unique']} partial={index['partial']} origin={index['origin']}")
        for group in result["duplicate_index_groups"]:
            print(f"duplicate candidates on {group['table']}: {', '.join(group['index_names'])}")
        print(f"Summary: {result['table_count']} tables, {result['index_count']} indexes, {len(result['duplicate_index_groups'])} duplicate group(s).")
    return 1 if result["duplicate_index_groups"] else 0


if __name__ == "__main__":
    raise SystemExit(main())
