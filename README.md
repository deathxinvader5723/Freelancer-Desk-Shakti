# Freelancer Desk

![Freelancer Desk logo](LOGO.png)

**Freelancer Desk** is a desktop management application for organizing freelance work. It is built with **Python**, **Flet**, and **MySQL**.

The application brings four areas of freelancer administration into one interface:

- **Projects** — view and manage projects, their clients, status, dates, budgets, and required skills.
- **Clients** — store and update client information.
- **Payments** — record payments and review received and outstanding amounts.
- **Skills** — maintain the skills that can be assigned to projects.

## Project files

| File | What it contains |
|---|---|
| [`main.py`](main.py) | Flet user interface, panels, tables, forms, and dialogs. |
| [`backend.py`](backend.py) | MySQL operations used by the application. |
| [`db.py`](db.py) | MySQL connection-pool configuration loaded from environment variables. |
| [`error_handler.py`](error_handler.py) | Basic application error logging. |
| [`database_schema.sql`](database_schema.sql) | SQL statements that create the database and its tables. |
| [`requirements.txt`](requirements.txt) | Python packages required by the project. |
| [`.env.example`](.env.example) | Template for local database configuration. It contains placeholders, not working credentials. |

## Documentation

- [Installation and setup](docs/SETUP.md)
- [Database structure](docs/DATABASE.md)
- [Interface color palette](docs/DESIGN.md)
- **Screenshots:** will be added under `assets/screenshots/`.
- **Demo video:** will be linked from `assets/demo/` (or embedded as a hosted video link if the file is too large for GitHub).

## Quick start

1. Install the packages listed in `requirements.txt`.
2. Create and configure a MySQL database using the instructions in [Installation and setup](docs/SETUP.md).
3. Copy `.env.example` to `.env` and enter your own database connection details.
4. Run the application with `python main.py`.

## Technology

- Python
- Flet
- MySQL
- `mysql-connector-python`
- `python-dotenv`

## Important notes

- This repository contains the application source code and database structure; it does **not** contain a live database export or user data.
- Do not upload your `.env` file, database password, private key, or local CA certificate. The `.gitignore` file excludes these local files.
- The demo video and final screenshots will be added to the documentation section when ready.
