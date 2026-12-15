# Installation and setup

These steps describe how to prepare the project on a computer with Python and access to a MySQL server.

## 1. Get the project files

Download or clone this repository, then open a terminal in the project folder (the folder containing `main.py`).

## 2. Install dependencies

Run:

```bash
python -m pip install -r requirements.txt
```

## 3. Prepare the MySQL database

1. Create or select a MySQL server that you are authorized to use.
2. Open `database_schema.sql` in a MySQL client connected to that server.
3. Execute the script to create the `freelancer_desk_db001` database and its tables.

The SQL file creates the database structure. It does not insert demonstration records.

## 4. Configure the connection

1. Copy `.env.example` to a new file named `.env` in the project folder.
2. Replace the placeholder values with the host, port, username, password, and database name supplied by your MySQL provider.
3. Download the CA certificate required by your provider's TLS connection settings and save it locally (for example, as `ca.pem` in the project folder).
4. Set `DB_SSL_CA` in `.env` to the path of that local certificate. For a certificate in the project folder, `DB_SSL_CA=ca.pem` can be used.

Do not commit `.env` or the certificate to GitHub. They are local configuration files and are excluded by `.gitignore`.

## 5. Run the application

From the project folder, run:

```bash
python main.py
```

The application needs a reachable MySQL server and valid connection settings to load its data.
