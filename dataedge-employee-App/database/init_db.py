"""
Run once to initialise the database:
  - Creates all tables from schema.sql
  - Seeds default admin account (ADMIN001 / admin123)

Usage:
    python database/init_db.py
"""

import os
import sys

import bcrypt

# Allow imports from project root
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from database.db_config import execute_query, execute_insert, USE_SQLITE


def run_schema():
    if USE_SQLITE:
        # SQLite version
        import sqlite3
        from database.db_config import DB_PATH
        
        schema_path = os.path.join(os.path.dirname(__file__), "schema_sqlite.sql")
        with open(schema_path, "r") as f:
            sql = f.read()
        
        conn = sqlite3.connect(DB_PATH)
        try:
            cursor = conn.cursor()
            statements = [s.strip() for s in sql.split(";") if s.strip()]
            for stmt in statements:
                cursor.execute(stmt)
            conn.commit()
            print("Schema created / verified (SQLite).")
        except Exception as exc:
            conn.rollback()
            print(f"Schema error: {exc}")
            raise
        finally:
            conn.close()
    else:
        # PostgreSQL version
        import psycopg2
        from database.db_config import get_connection
        
        schema_path = os.path.join(os.path.dirname(__file__), "schema.sql")
        with open(schema_path, "r") as f:
            sql = f.read()

        conn = get_connection()
        try:
            with conn.cursor() as cur:
                statements = [s.strip() for s in sql.split(";") if s.strip()]
                for stmt in statements:
                    cur.execute(stmt)
            conn.commit()
            print("Schema created / verified.")
        except Exception as exc:
            conn.rollback()
            print(f"Schema error: {exc}")
            raise
        finally:
            conn.close()
 
 
def seed_admin():
    existing = execute_query(
        "SELECT id FROM employees WHERE employee_id = %s", ("ADMIN001",)
    )
    if existing:
        print("ℹ️   Admin account already exists — skipping seed.")
        return
 
    password_hash = bcrypt.hashpw(b"admin123", bcrypt.gensalt()).decode("utf-8")
    execute_insert(
        """
        INSERT INTO employees
            (employee_id, name, email, password_hash, designation,
             department, join_date, vacation_balance, role)
        VALUES (%s, %s, %s, %s, %s, %s, CURRENT_DATE, %s, %s)
        RETURNING id
        """,
        (
            "ADMIN001",
            "System Admin",
            "admin@dataedge.com",
            password_hash,
            "System Administrator",
            "IT",
            30,
            "admin",
        ),
    )
    print("Default admin created — employee_id: ADMIN001 / password: admin123")
 
 
if __name__ == "__main__":
    print("Initialising Data Edge employee database...")
    run_schema()
    seed_admin()
    print("Database initialisation complete.")