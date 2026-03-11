# database.py
import pymysql
import os
from dotenv import load_dotenv

load_dotenv()

def get_db_connection():
    return pymysql.connect(
        host=os.getenv("DB_HOST", "localhost"),
        user=os.getenv("DB_USER", "root"),
        password=os.getenv("DB_PASSWORD", ""),
        database=os.getenv("DB_NAME", "smart_clinic"),
        cursorclass=pymysql.cursors.DictCursor
    )

def save_consultation_record(user_id, symptom, prediction_result):
    conn = get_db_connection()
    try:
        with conn.cursor() as cursor:
            sql = """
                INSERT INTO consultations (line_user_id, symptoms, predicted_disease) 
                VALUES (%s, %s, %s)
            """
            cursor.execute(sql, (user_id, symptom, prediction_result))
        conn.commit()  # 確認寫入資料庫
    except Exception as e:
        print(f"Database error: {e}")
    finally:
        conn.close()

def get_user_profile(user_id):
    conn = get_db_connection()
    try:
        with conn.cursor() as cursor:
            sql = "SELECT * FROM users WHERE line_user_id = %s"
            cursor.execute(sql, (user_id,))
            result = cursor.fetchone()
            return result
    finally:
        conn.close()