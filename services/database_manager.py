import sqlite3
import os


# =========================================
# DATABASE PATH
# =========================================

DATABASE_PATH = "database/travel_ai.db"


# =========================================
# INITIALIZE DATABASE
# =========================================

def initialize_database():

    os.makedirs(
        "database",
        exist_ok=True
    )

    connection = sqlite3.connect(
        DATABASE_PATH
    )

    cursor = connection.cursor()

    cursor.execute("""

        CREATE TABLE IF NOT EXISTS frame_analysis (

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            frame_path TEXT UNIQUE,

            top_label TEXT,

            tags TEXT,

            confidence REAL,

            sharpness REAL,

            brightness REAL,

            scenic_score REAL
        )

    """)

    connection.commit()

    connection.close()

    print("\n===================================")
    print("DATABASE INITIALIZED")
    print("===================================\n")


# =========================================
# SAVE FRAME ANALYSIS
# =========================================

def save_frame_analysis(data):

    connection = sqlite3.connect(
        DATABASE_PATH
    )

    cursor = connection.cursor()

    cursor.execute("""

        INSERT OR REPLACE INTO frame_analysis (

            frame_path,
            top_label,
            tags,
            confidence,
            sharpness,
            brightness,
            scenic_score

        )

        VALUES (?, ?, ?, ?, ?, ?, ?)

    """, (

        data["frame_path"],

        data["top_label"],

        data["tags"],

        data["confidence"],

        data["sharpness"],

        data["brightness"],

        data["scenic_score"]

    ))

    connection.commit()

    connection.close()


# =========================================
# CHECK FRAME EXISTS
# =========================================

def frame_exists(frame_path):

    connection = sqlite3.connect(
        DATABASE_PATH
    )

    cursor = connection.cursor()

    cursor.execute("""

        SELECT id
        FROM frame_analysis
        WHERE frame_path = ?

    """, (frame_path,))

    result = cursor.fetchone()

    connection.close()

    return result is not None


# =========================================
# LOAD ALL RESULTS
# =========================================

def load_all_analysis():

    connection = sqlite3.connect(
        DATABASE_PATH
    )

    cursor = connection.cursor()

    cursor.execute("""

        SELECT

            frame_path,
            top_label,
            tags,
            confidence,
            sharpness,
            brightness,
            scenic_score

        FROM frame_analysis

        ORDER BY scenic_score DESC

    """)

    rows = cursor.fetchall()

    connection.close()

    results = []

    for row in rows:

        results.append({

            "frame_path": row[0],

            "top_label": row[1],

            "tags": row[2],

            "confidence": row[3],

            "sharpness": row[4],

            "brightness": row[5],

            "scenic_score": row[6]
        })

    return results