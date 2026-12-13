
import os
import psycopg2
from dotenv import load_dotenv
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]
load_dotenv(BASE_DIR / ".env")

try:
    conn = psycopg2.connect(
        host=os.getenv("DB_HOST"),
        port=os.getenv("DB_PORT"),
        database=os.getenv("DB_NAME"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD")
    )

    cursor = conn.cursor()
    cursor.execute("SELECT current_database();")

    print("Database:", cursor.fetchone()[0])
    print("PostgreSQL connection successful!")

    cursor.close()
    conn.close()

except psycopg2.Error as error:
    print("Connection failed:", error)
    raise SystemExit(1)
