"""
memory/database.py
SQLite-based long-term memory for AgriSathi AI.
Stores sensor snapshots, agent outputs, and final recommendations.
"""

import sqlite3
import json
from datetime import datetime
from pathlib import Path

DB_PATH = Path(__file__).parent / "agrisathi_memory.db"


def get_connection():
    """Return a new SQLite connection."""
    conn = sqlite3.connect(str(DB_PATH))
    conn.row_factory = sqlite3.Row  # Allows dict-like row access
    return conn


def init_db():
    """Create tables if they don't exist. Called once on app startup."""
    conn = get_connection()
    cursor = conn.cursor()

    # Table: sensor_readings — stores raw Raspberry Pi data snapshots
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS sensor_readings (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            node_id TEXT,
            temperature_celsius REAL,
            humidity_percent REAL,
            soil_moisture_percent REAL,
            ph REAL,
            nitrogen REAL,
            phosphorus REAL,
            potassium REAL,
            timestamp TEXT
        )
    """)

    # Table: chat_history — stores user queries and final recommendations
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS chat_history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_query TEXT NOT NULL,
            final_answer TEXT,
            reasoning_summary TEXT,
            confidence_level TEXT,
            sensor_snapshot TEXT,   -- JSON string of sensor data used
            agent_outputs TEXT,     -- JSON string of all agent outputs
            timestamp TEXT NOT NULL
        )
    """)

    conn.commit()
    conn.close()
    print("✅ Database initialized at:", DB_PATH)


def save_sensor_reading(sensor_data: dict):
    """
    Persist a Raspberry Pi sensor reading to SQLite.
    sensor_data: the validated dict from RpiSensorAgent.
    """
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO sensor_readings
        (node_id, temperature_celsius, humidity_percent, soil_moisture_percent,
         ph, nitrogen, phosphorus, potassium, timestamp)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        sensor_data.get("node_id", "unknown"),
        sensor_data.get("temperature_celsius"),
        sensor_data.get("humidity_percent"),
        sensor_data.get("soil_moisture_percent"),
        sensor_data.get("ph"),
        sensor_data.get("npk", {}).get("nitrogen_mg_kg"),
        sensor_data.get("npk", {}).get("phosphorus_mg_kg"),
        sensor_data.get("npk", {}).get("potassium_mg_kg"),
        sensor_data.get("timestamp", datetime.utcnow().isoformat())
    ))
    conn.commit()
    conn.close()


def save_chat_interaction(
    user_query: str,
    final_answer: str,
    reasoning_summary: str,
    confidence_level: str,
    sensor_data: dict,
    agent_outputs: dict
):
    """
    Persist a complete chat interaction to SQLite for future retrieval.
    """
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO chat_history
        (user_query, final_answer, reasoning_summary, confidence_level,
         sensor_snapshot, agent_outputs, timestamp)
        VALUES (?, ?, ?, ?, ?, ?, ?)
    """, (
        user_query,
        final_answer,
        reasoning_summary,
        confidence_level,
        json.dumps(sensor_data),
        json.dumps(agent_outputs),
        datetime.utcnow().isoformat()
    ))
    conn.commit()
    conn.close()


def get_recent_history(limit: int = 10) -> list:
    """
    Retrieve the most recent chat interactions for the /history endpoint.
    Returns a list of dicts.
    """
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT id, user_query, final_answer, reasoning_summary,
               confidence_level, sensor_snapshot, timestamp
        FROM chat_history
        ORDER BY id DESC
        LIMIT ?
    """, (limit,))
    rows = cursor.fetchall()
    conn.close()
    return [dict(row) for row in rows]


def get_recent_sensor_readings(limit: int = 5) -> list:
    """
    Retrieve recent sensor readings — used by FarmerAdvisorAgent
    to provide historical context to the Phi model.
    """
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT * FROM sensor_readings
        ORDER BY id DESC
        LIMIT ?
    """, (limit,))
    rows = cursor.fetchall()
    conn.close()
    return [dict(row) for row in rows]
