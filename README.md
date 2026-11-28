<div align="center">

![Animated header](https://capsule-render.vercel.app/api?type=waving&color=0:111827,100:0F766E&height=180&section=header&text=SQLite%20Index%20Audit&fontSize=38&fontColor=FFFFFF&animation=fadeIn)

[![Typing SVG](https://readme-typing-svg.demolab.com?font=Fira+Code&weight=600&size=20&pause=900&color=14B8A6&center=true&vCenter=true&width=720&lines=Find+duplicate+SQLite+indexes+without+touching+your+data.)](https://git.io/typing-svg)

[![License](https://img.shields.io/github/license/CyberLoop-dev/sqlite-index-audit)](LICENSE)
[![Top language](https://img.shields.io/github/languages/top/CyberLoop-dev/sqlite-index-audit)](https://github.com/CyberLoop-dev/sqlite-index-audit)
[![Stars](https://img.shields.io/github/stars/CyberLoop-dev/sqlite-index-audit?style=social)](https://github.com/CyberLoop-dev/sqlite-index-audit/stargazers)
[![Last commit](https://img.shields.io/github/last-commit/CyberLoop-dev/sqlite-index-audit)](https://github.com/CyberLoop-dev/sqlite-index-audit/commits/main)

<img src="assets/mark.svg" width="104" alt="SQLite Index Audit mark">

</div>

## 🧭 Overview

A read-only Python CLI that inventories indexes in an existing SQLite database and groups exact duplicate explicit index definitions. It does not create, drop, or modify database objects.

## ✨ Features

- 🗃️ Lists indexes, columns, uniqueness, partial status, and SQLite origin.
- 🔎 Groups exact duplicate explicit index definitions per table.
- 🔒 Opens the database in read-only mode.
- 🧠 Separates findings from recommendations; review query workload before changing schema.

## 🖥️ Demo

Create a tiny sample database, then run the audit locally. The sample intentionally includes two identical indexes.

## ⚡ Quick Start

```bash
python -m pip install -e .
python examples/create_sample.py
sqlite-index-audit sample.db
sqlite-index-audit sample.db --json
```

## 🧰 Tech Stack

- **Python 3.10+** — sqlite3, argparse, and JSON; no third-party dependencies.
- **License** — MIT

## 🗂️ Folder Structure

```text
sqlite-index-audit/
├── assets/mark.svg
├── examples/create_sample.py
├── src/sqlite_index_audit/
│   ├── __init__.py
│   └── cli.py
├── .gitignore
├── LICENSE
├── pyproject.toml
└── README.md
```

## 🛣️ Roadmap

- [ ] Add index collation and sort-order details from index_xinfo.
- [ ] Add optional CSV and Markdown reports.
- [ ] Add tests using temporary SQLite databases.

## 🤝 Contributing

Issues and pull requests are welcome. Keep the inspector read-only and add fixtures for schema edge cases.

## 📄 License

Released under the [MIT License](LICENSE).

<div align="center">

![Animated footer](https://capsule-render.vercel.app/api?type=waving&color=0:0F766E,100:111827&height=110&section=footer&animation=fadeIn)

</div>
