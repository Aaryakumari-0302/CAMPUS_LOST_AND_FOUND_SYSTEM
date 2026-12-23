# Campus Lost and Found System

A command-line Python application that connects to a MySQL database to report, view, and search lost and found campus items.

## Features

- Report a lost item
- Report a found item
- View reported lost items
- View reported found items
- Search item names across both lists

## Requirements

- Python 3
- MySQL Server
- A MySQL database named `campus_lost_found` with `lost_items` and `found_items` tables
- Python package listed in `requirements.txt`

> The program expects both tables to contain these columns: `name`, `description`, `location`, `date`, `person`, and `contact`. Create the database and tables before running the application; the source code provided does not include SQL table-creation statements.

## Setup

1. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

2. Copy `.env.example` to `.env` for your own reference, then set the database values in your terminal environment. The program reads `DB_HOST`, `DB_USER`, `DB_PASSWORD`, and `DB_NAME` from environment variables. Do not commit your real `.env` file.

   **Windows PowerShell example:**

   ```powershell
   $env:DB_HOST="localhost"
   $env:DB_USER="root"
   $env:DB_PASSWORD="your_mysql_password"
   $env:DB_NAME="campus_lost_found"
   ```

3. Run:

   ```bash
   python main.py
   ```

## Security

Never upload database passwords, personal contact details, or a real `.env` file to a public repository.
