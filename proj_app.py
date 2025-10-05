from flask import Flask, request, jsonify
import psycopg2
import os

app = Flask(__name__)

# Connect to PostgreSQL using environment variables
conn = psycopg2.connect(
    host=os.environ.get("DB_HOST", "db"),
    database=os.environ.get("DB_NAME", "mydb"),
    user=os.environ.get("DB_USER", "myuser"),
    password=os.environ.get("DB_PASSWORD", "mypassword")
)
cursor = conn.cursor()

# Create table
cursor.execute("""
    CREATE TABLE IF NOT EXISTS users (
        id SERIAL PRIMARY KEY,
        name TEXT NOT NULL
    )
""")
conn.commit()

@app.route('/add', methods=['POST'])
def add_user():
    name = request.json.get('name')
    cursor.execute("INSERT INTO users (name) VALUES (%s)", (name,))
    conn.commit()
    return jsonify({"message": "User added"}), 201

@app.route('/users', methods=['GET'])
def get_users():
    cursor.execute("SELECT * FROM users")
    rows = cursor.fetchall()
    users = [{"id": row[0], "name": row[1]} for row in rows]
    return jsonify(users)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080)
