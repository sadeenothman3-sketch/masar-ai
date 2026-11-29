import sqlite3
import json
from datetime import datetime

DB_PATH = "masar.db"


def init_db():
    """بتعمل الجدول إذا مش موجود"""
    with sqlite3.connect(DB_PATH) as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS analyses (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                created_at TEXT,
                target_job TEXT,
                language TEXT,
                match_score INTEGER,
                strong_skills TEXT,
                missing_skills TEXT
            )
        """)


def save_analysis(target_job, language, report):
    """بتحفظ نتيجة التحليل بس، مش الـ CV"""
    with sqlite3.connect(DB_PATH) as conn:
        conn.execute(
            """INSERT INTO analyses
               (created_at, target_job, language, match_score, strong_skills, missing_skills)
               VALUES (?, ?, ?, ?, ?, ?)""",
            (
                datetime.now().isoformat(timespec="seconds"),
                target_job,
                language,
                report.match_score,
                json.dumps([s.name for s in report.strong_skills], ensure_ascii=False),
                json.dumps([m.name for m in report.missing_skills], ensure_ascii=False),
            ),
        )


def get_history(limit=20):
    """بترجع آخر التحليلات"""
    with sqlite3.connect(DB_PATH) as conn:
        return conn.execute(
            "SELECT created_at, target_job, match_score FROM analyses ORDER BY id DESC LIMIT ?",
            (limit,),
        ).fetchall()

        