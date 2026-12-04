
import os
import psycopg2
from psycopg2.extras import RealDictCursor


DATABASE_URL = os.getenv("DATABASE_URL")


def get_connection():
    if not DATABASE_URL:
        raise RuntimeError("DATABASE_URL environment variable is missing")

    return psycopg2.connect(DATABASE_URL)


def initialize_database():
    connection = get_connection()

    try:
        with connection.cursor() as cursor:

            cursor.execute("""
                CREATE TABLE IF NOT EXISTS system_metrics (
                    id SERIAL PRIMARY KEY,
                    cpu_usage FLOAT NOT NULL,
                    memory_usage FLOAT NOT NULL,
                    disk_usage FLOAT NOT NULL,
                    recorded_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                );
            """)

            cursor.execute("""
                CREATE TABLE IF NOT EXISTS security_events (
                    id SERIAL PRIMARY KEY,
                    event_type VARCHAR(100) NOT NULL,
                    description TEXT NOT NULL,
                    severity VARCHAR(20) DEFAULT 'INFO',
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                );
            """)

        connection.commit()

    finally:
        connection.close()


def save_metrics(cpu, memory, disk):
    connection = get_connection()

    try:
        with connection.cursor() as cursor:
            cursor.execute("""
                INSERT INTO system_metrics
                (cpu_usage, memory_usage, disk_usage)
                VALUES (%s, %s, %s);
            """, (cpu, memory, disk))

        connection.commit()

    finally:
        connection.close()


def get_recent_metrics():
    connection = get_connection()

    try:
        with connection.cursor(cursor_factory=RealDictCursor) as cursor:
            cursor.execute("""
                SELECT cpu_usage, memory_usage, disk_usage, recorded_at
                FROM system_metrics
                ORDER BY recorded_at DESC
                LIMIT 20;
            """)

            return cursor.fetchall()

    finally:
        connection.close()


def get_security_events():
    connection = get_connection()

    try:
        with connection.cursor(cursor_factory=RealDictCursor) as cursor:
            cursor.execute("""
                SELECT id, event_type, description, severity, created_at
                FROM security_events
                ORDER BY created_at DESC
                LIMIT 20;
            """)

            return cursor.fetchall()

    finally:
        connection.close()
