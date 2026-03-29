import os
import psycopg2
from psycopg2.extras import RealDictCursor
from dotenv import load_dotenv

load_dotenv()

USE_SQLITE = os.getenv("USE_SQLITE", "false").lower() == "true"

if USE_SQLITE:
    import sqlite3
    
    DB_PATH = os.path.join(os.path.dirname(__file__), "employee_portal.db")
    
    def dict_factory(cursor, row):
        """Convert sqlite rows to dictionaries."""
        fields = [column[0] for column in cursor.description]
        return dict(zip(fields, row))
    
    def get_connection():
        """SQLite connection."""
        conn = sqlite3.connect(DB_PATH)
        conn.row_factory = dict_factory
        return conn
    
    def execute_query(query: str, params=None, fetch: bool = True):
        """Execute query on SQLite database."""
        query = query.replace('%s', '?')
        conn = get_connection()
        cur = conn.cursor()
        try:
            cur.execute(query, params or [])
            if fetch:
                results = cur.fetchall()
                conn.close()
                return results
            conn.commit()
            conn.close()
            return None
        except Exception as e:
            conn.rollback()
            conn.close()
            raise e
    
    def execute_insert(query: str, params=None):
        """Execute INSERT and return the inserted row."""
        results = execute_query(query, params, fetch=True)
        return results[0] if results else None

else:
    def get_connection():
        """Returns a PostgreSQL connection using Aiven-compatible SSL configuration."""
        user = os.getenv("DB_USER")
        password = os.getenv("DB_PASSWORD")
        host = os.getenv("DB_HOST")
        port = os.getenv("DB_PORT", "19551")
        dbname = os.getenv("DB_NAME", "defaultdb")
        
        # Path to SSL certificate
        ca_cert = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'ca.pem')
        
        # Try multiple SSL configurations for Windows compatibility
        ssl_configs = [
            {'sslmode': 'require', 'sslrootcert': ca_cert},
            {'sslmode': 'require'},
            {'sslmode': 'prefer'},
            {'sslmode': 'allow'},
            {'sslmode': 'disable'}
        ]
        
        last_error = None
        for ssl_config in ssl_configs:
            try:
                conn = psycopg2.connect(
                    host=host,
                    port=int(port),
                    user=user,
                    password=password,
                    database=dbname,
                    cursor_factory=RealDictCursor,
                    connect_timeout=10,
                    **ssl_config
                )
                print(f"Connected successfully with {ssl_config}")
                return conn
            except Exception as e:
                last_error = e
                continue
        
        print(f"All connection attempts failed. Last error: {last_error}")
        raise last_error

    def execute_query(query: str, params=None, fetch: bool = True):
        conn = get_connection()
        try:
            with conn.cursor() as cur:
                cur.execute(query, params)
                if fetch:
                    return cur.fetchall()
                conn.commit()
                return None
        except Exception as e:
            conn.rollback()
            raise e
        finally:
            conn.close()

    def execute_insert(query: str, params=None):
        results = execute_query(query, params, fetch=True)
        return results[0] if results else None