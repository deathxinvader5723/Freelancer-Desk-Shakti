# Freelancer Desk

<p align="center">
  <img src="LOGO.png" alt="Freelancer Desk logo" width="240">
</p>

<p align="center">
  A desktop application for managing freelance projects, clients, payments and skills.
  <br>
  Built with <strong>Python · Flet · MySQL</strong>
</p>

This is my **Class XII Computer Science project**, developed to fulfil the internal assessment requirement.

<p align="center">
  <a href="https://deathxinvader5723.github.io/Freelancer-Desk-Shakti/demo.html"><strong>▶ Watch the demo</strong></a>
  ·
  <a href="https://github.com/deathxinvader5723/Freelancer-Desk-Shakti"><strong>View source</strong></a>
</p>

---

## Preview

<p align="center">
  <img src="docs/images/Screenshot%202026-12-16%20224909.png" width="49%" alt="Freelancer Desk application screenshot">
  <img src="docs/images/Screenshot%202026-12-16%20224926.png" width="49%" alt="Freelancer Desk application screenshot">
  <img src="docs/images/Screenshot%202026-12-16%20224937.png" width="49%" alt="Freelancer Desk application screenshot">
  <img src="docs/images/Screenshot%202026-12-16%20224950.png" width="49%" alt="Freelancer Desk application screenshot">
</p>

## What it does

- **Projects** — manage project details, clients, deadlines, budgets, statuses and assigned skills.
- **Clients** — maintain client profiles and contact information.
- **Payments** — record project payments and track earnings and outstanding balances.
- **Skills** — maintain reusable skills and associate them with projects.

The application uses five related MySQL tables, including a junction table for the many-to-many relationship between projects and skills. Database changes use explicit transactions, with rollback on failed operations.

## Tech stack

Python · [Flet](https://flet.dev/) · MySQL · [MySQL Connector/Python](https://dev.mysql.com/doc/connector-python/en/) · [python-dotenv](https://pypi.org/project/python-dotenv/)

## Run locally

**Requirements:** Python and access to a MySQL database.

1. Clone this repository and open the project folder.
   ```bash
   git clone https://github.com/deathxinvader5723/Freelancer-Desk-Shakti.git
   cd Freelancer-Desk-Shakti
   ```

2. Install the dependencies.
   ```bash
   pip install -r requirements.txt
   ```

3. Create the database and tables by running `database_schema.sql` in MySQL.

4. Copy `.env.example` to `.env` and fill in your MySQL connection details. If your database provider requires SSL, set `DB_SSL_CA` to the path of its CA certificate.

5. Start the application.
   ```bash
   python main.py
   ```

> Keep your `.env` file and database certificates local. Never commit credentials or private certificates.

## Repository structure

| Path | Purpose |
|---|---|
| `main.py` | Flet user interface |
| `backend.py` | Database operations and validation |
| `db.py` | Database connection pool |
| `error_handler.py` | Error logging |
| `database_schema.sql` | Database and table definitions |
| `docs/images/` | Application screenshots |
| `docs/demo.mp4` | Demo video |

---

## Project documentation

[**Read the complete project documentation (PDF)**](docs/Freelancer%20Desk%20Documentation.pdf)

The report covers the project overview, requirements, database design, implementation, application screenshots and source-code documentation.
