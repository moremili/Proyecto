from flask import Flask, render_template, url_for
import sqlite3
import os

BASE_DIR = os.path.abspath(os.path.dirname(__file__))
DB_PATH = os.path.join(BASE_DIR, 'databases.db')

app = Flask(__name__)

def get_db_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

@app.route('/')
def index():
    conn = get_db_connection()

    rows = conn.execute('''
        SELECT m.id, m.titulo, m.contenido, m.url_imagen, p.nombre AS categoria
        FROM mucho m
        INNER JOIN poco p ON m.poco_id = p.id
        ORDER BY p.id, m.id
    ''').fetchall()
    conn.close()
    return render_template('index.html', rows=rows)

if __name__ == '__main__':
    app.run(debug=True)